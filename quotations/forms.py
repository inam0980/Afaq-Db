from django import forms
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet, inlineformset_factory
from django.utils.translation import gettext_lazy as _

from customers.models import Customer
from hr.forms import DateInput
from invoicing.forms import LineForm
from jobs.forms import ServiceChoiceMixin
from quotations.models import Quotation, QuotationLine, QuotationService
from service_contracts.periods import period_end


class QuotationForm(ServiceChoiceMixin, forms.ModelForm):
    class Meta:
        model = Quotation
        fields = ["customer", "title", "kind", "service_type", "duration_months", "issue_date", "valid_until",
                  "site_address", "notes"]
        widgets = {"issue_date": DateInput(), "valid_until": DateInput(), "notes": forms.Textarea(attrs={"rows": 3})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        customers = Customer.objects.active()
        if self.instance.pk:
            customers = customers | Customer.objects.filter(pk=self.instance.customer_id)
        self.fields["customer"].queryset = customers.distinct()

    def clean(self):
        data = super().clean()
        needed = "duration_months" if data.get("kind") == Quotation.Kind.CONTRACT else "service_type"
        if not data.get(needed) and needed not in self.errors:
            self.add_error(needed, forms.Field.default_error_messages["required"])
        return data


class QuotationLineForm(LineForm):
    class Meta(LineForm.Meta):
        model = QuotationLine


class BaseServiceFormSet(BaseInlineFormSet):
    """The services of a contract quotation: at least one, all inside the contract period."""

    months = None                                       # set by the view once the quotation's own form is valid

    def _construct_form(self, i, **kwargs):
        """Every row counts, even one left exactly as it was offered (e.g. filled in from a quotation)."""
        form = super()._construct_form(i, **kwargs)
        form.empty_permitted = False
        return form

    def clean(self):
        super().clean()
        if any(self.errors):
            return
        kept = [f for f in self.forms if f.cleaned_data and not self._should_delete_form(f)]
        if not kept:
            raise ValidationError(_("Add at least one service."))
        if not self.months:
            return
        start = min(f.cleaned_data["start_date"] for f in kept)
        end = period_end(start, self.months)
        for form in kept:
            if form.cleaned_data["start_date"] > end:
                form.add_error("start_date", _("Outside the contract period (%(start)s to %(end)s).")
                               % {"start": start, "end": end})


class QuotationServiceForm(ServiceChoiceMixin, forms.ModelForm):
    pass


QuotationServiceFormSet = inlineformset_factory(
    Quotation, QuotationService, form=QuotationServiceForm, formset=BaseServiceFormSet, fields=["service_type", "start_date", "visits"],
    extra=0, can_delete=True, widgets={"start_date": DateInput()})

QuotationLineFormSet = inlineformset_factory(
    Quotation, QuotationLine, form=QuotationLineForm, extra=0, can_delete=True, min_num=1, validate_min=True)

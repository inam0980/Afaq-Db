from decimal import Decimal

from django import forms
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet, inlineformset_factory
from django.utils.translation import gettext_lazy as _

from customers.models import Customer
from hr.forms import DateInput
from service_contracts.models import MAX_MONTHS, MAX_VISITS, ContractPayment, ServiceContract, Visit
from service_contracts.periods import period_end


class ContractForm(forms.ModelForm):
    visits_count = forms.IntegerField(
        label=_("Number of visits"), min_value=0, max_value=MAX_VISITS, initial=4,
        help_text=_("In the whole period. They are spread evenly; you can change each date afterwards."))

    field_order = ["customer", "title", "service_type", "start_date", "duration_months", "visits_count", "total"]

    class Meta:
        model = ServiceContract
        fields = ["customer", "title", "service_type", "start_date", "duration_months", "total", "site_address",
                  "notes"]
        widgets = {
            "start_date": DateInput(),
            "notes": forms.Textarea(attrs={"rows": 2}),
            "total": forms.NumberInput(attrs={"step": "0.01", "min": "0.01"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        customers = Customer.objects.active()
        contract = self.instance
        if contract.pk:
            del self.fields["visits_count"]             # from now on the visits are edited one by one
            customers = customers | Customer.objects.filter(pk=contract.customer_id)
            self.fields["customer"].disabled = (contract.visits.filter(job__isnull=False).exists()
                                                or contract.payments.filter(invoice__isnull=False).exists())
        self.fields["customer"].queryset = customers.distinct()


class _RowFormSet(BaseInlineFormSet):
    """Rows already carried out or invoiced are shown but cannot be changed or removed."""

    def add_fields(self, form, index):
        super().add_fields(form, index)
        if form.instance.pk and form.instance.is_locked:
            for name in (*form._meta.fields, "DELETE"):
                form.fields[name].disabled = True

    def kept(self):
        return [f for f in self.forms if f.cleaned_data and not self._should_delete_form(f)]


class BasePaymentFormSet(_RowFormSet):
    contract_total = None                               # set by the view once the contract's own form is valid

    def clean(self):
        super().clean()
        if any(self.errors) or self.contract_total is None:
            return
        paid = sum((f.cleaned_data["amount"] for f in self.kept()), Decimal("0.00"))
        if paid != self.contract_total:
            raise ValidationError(_("The payments add up to %(paid).2f, but the contract total is %(total).2f.")
                                  % {"paid": paid, "total": self.contract_total})


class BaseVisitFormSet(_RowFormSet):
    period = None                                       # (start date, months), set by the view

    def clean(self):
        super().clean()
        if any(self.errors) or self.period is None:
            return
        start, end = self.period[0], period_end(*self.period)
        for form in self.kept():
            if not start <= form.cleaned_data["planned_date"] <= end:
                form.add_error("planned_date", _("Outside the contract period (%(start)s to %(end)s).")
                               % {"start": start, "end": end})


_DATE = {"planned_date": DateInput(), "due_date": DateInput()}
PaymentFormSet = inlineformset_factory(
    ServiceContract, ContractPayment, formset=BasePaymentFormSet, fields=["due_date", "amount"], extra=0, min_num=1,
    can_delete=True, widgets={**_DATE, "amount": forms.NumberInput(attrs={"step": "0.01", "min": "0.01"})})
VisitFormSet = inlineformset_factory(
    ServiceContract, Visit, formset=BaseVisitFormSet, fields=["planned_date", "note"], extra=0, can_delete=True,
    widgets=_DATE)


class ExtendForm(forms.Form):
    months = forms.IntegerField(label=_("Extra months"), min_value=1, max_value=MAX_MONTHS, initial=12)
    visits = forms.IntegerField(label=_("Extra visits"), min_value=0, max_value=MAX_VISITS, initial=0)
    amount = forms.DecimalField(label=_("Extra amount (before VAT)"), min_value=0, max_digits=12, decimal_places=2,
                                initial=0, widget=forms.NumberInput(attrs={"step": "0.01", "min": "0"}))
    due_date = forms.DateField(label=_("Due date of the extra amount"), required=False, widget=DateInput())


class VisitDoneForm(forms.Form):
    date = forms.DateField(widget=DateInput(), error_messages={
        "invalid": _("Not a valid date."), "required": _("Not a valid date.")})

from django import forms
from django.forms import inlineformset_factory

from customers.models import Customer
from hr.forms import DateInput
from invoicing.forms import LineForm
from quotations.models import Quotation, QuotationLine


class QuotationForm(forms.ModelForm):
    class Meta:
        model = Quotation
        fields = ["customer", "title", "service_type", "issue_date", "valid_until", "site_address", "notes"]
        widgets = {"issue_date": DateInput(), "valid_until": DateInput(), "notes": forms.Textarea(attrs={"rows": 3})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        customers = Customer.objects.active()
        if self.instance.pk:
            customers = customers | Customer.objects.filter(pk=self.instance.customer_id)
        self.fields["customer"].queryset = customers.distinct()


class QuotationLineForm(LineForm):
    class Meta(LineForm.Meta):
        model = QuotationLine


QuotationLineFormSet = inlineformset_factory(
    Quotation, QuotationLine, form=QuotationLineForm, extra=0, can_delete=True, min_num=1, validate_min=True)

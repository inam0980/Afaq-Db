from decimal import Decimal

from django import forms
from django.forms import inlineformset_factory
from django.utils.translation import gettext_lazy as _

from customers.models import Customer
from hr.forms import DateInput
from invoicing.models import Invoice, InvoiceLine, Payment
from jobs.models import Job


ISSUE_DATE_HELP = _("When it is issued, the invoice gets that day's date (sent to ZATCA).")


class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = ["customer", "job", "issue_date", "due_date", "notes"]
        widgets = {
            "issue_date": DateInput(),
            "due_date": DateInput(),
            "notes": forms.Textarea(attrs={"rows": 2}),
        }
        help_texts = {"issue_date": ISSUE_DATE_HELP}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        customers = Customer.objects.active()
        jobs = Job.objects.exclude(status=Job.Status.CANCELLED)
        if self.instance.pk:
            customers = customers | Customer.objects.filter(pk=self.instance.customer_id)
        self.fields["customer"].queryset = customers.distinct()
        self.fields["job"].queryset = jobs.select_related("customer").order_by("-created_at")

    def clean(self):
        cleaned = super().clean()
        job, customer = cleaned.get("job"), cleaned.get("customer")
        if job and customer and job.customer_id != customer.pk:
            self.add_error("job", "This job belongs to a different customer.")
        return cleaned


class LineForm(forms.ModelForm):
    class Meta:
        model = InvoiceLine
        fields = ["description", "unit", "quantity", "unit_price", "discount", "vat_rate"]
        widgets = {
            "quantity": forms.NumberInput(attrs={"step": "0.01", "min": "0.01", "class": "num"}),
            "unit_price": forms.NumberInput(attrs={"step": "0.01", "min": "0", "class": "num"}),
            "discount": forms.NumberInput(attrs={"step": "0.01", "min": "0", "class": "num"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:            # "0.00" matches no option ("0"): a saved 0% line turned into 15%
            self.initial["vat_rate"] = int(self.instance.vat_rate)

    def clean_discount(self):
        return self.cleaned_data["discount"] or Decimal("0")


LineFormSet = inlineformset_factory(
    Invoice, InvoiceLine, form=LineForm, extra=0, can_delete=True, min_num=1, validate_min=True
)


class CreditNoteForm(forms.ModelForm):
    """A credit note's customer and job always follow the original invoice."""

    class Meta:
        model = Invoice
        fields = ["issue_date", "reason", "notes"]
        widgets = {"issue_date": DateInput(), "notes": forms.Textarea(attrs={"rows": 2})}
        help_texts = {"issue_date": ISSUE_DATE_HELP}

    def save(self, commit=True):
        self.instance.due_date = self.cleaned_data["issue_date"]
        return super().save(commit=commit)


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ["amount", "date", "method", "reference", "note"]
        widgets = {
            "date": DateInput(),
            "amount": forms.NumberInput(attrs={"step": "0.01", "min": "0.01"}),
        }

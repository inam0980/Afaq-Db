from django import forms
from django.db.models import Q
from django.utils.translation import gettext_lazy as _

from contracts.models import Contract
from hr.forms import DateInput
from hr.models import Employee


class ContractForm(forms.ModelForm):
    class Meta:
        model = Contract
        fields = [
            "employee", "name_en", "name_ar", "nationality", "date_of_birth", "has_relative", "relative_details",
            "id_number", "id_expiry", "id_issue_city", "passport_no",
            "mobile", "home_phone", "email", "address", "permanent_address",
            "position_en", "position_ar", "start_date", "end_date", "probation_days",
            "basic", "housing", "transport", "other", "extra_terms_en", "extra_terms_ar", "remarks",
        ]
        widgets = {
            **{f: DateInput() for f in ("date_of_birth", "id_expiry", "start_date", "end_date")},
            **{f: forms.TextInput(attrs={"dir": "rtl"}) for f in ("name_ar", "position_ar")},
            "extra_terms_en": forms.Textarea(attrs={"rows": 3}),
            "extra_terms_ar": forms.Textarea(attrs={"rows": 3, "dir": "rtl"}),
            "remarks": forms.Textarea(attrs={"rows": 2}),
        }

    SECTIONS = [
        (_("Person"), "users", ["employee", "name_en", "name_ar", "nationality", "date_of_birth", "has_relative",
                                "relative_details"]),
        (_("Identity documents"), "id-card", ["id_number", "id_expiry", "id_issue_city", "passport_no"]),
        (_("Contact"), "phone", ["mobile", "home_phone", "email", "address", "permanent_address"]),
        (_("Job and pay"), "briefcase", ["position_en", "position_ar", "start_date", "end_date", "probation_days",
                                         "basic", "housing", "transport", "other"]),
        (_("Additional terms"), "file-text", ["extra_terms_en", "extra_terms_ar", "remarks"]),
    ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["employee"].queryset = Employee.objects.filter(
            ~Q(status=Employee.Status.TERMINATED) | Q(pk=self.instance.employee_id)).order_by("first_name", "last_name")

    def sections(self):
        """[(title, icon, [bound fields])] for grouped rendering."""
        return [(title, icon, [self[name] for name in names]) for title, icon, names in self.SECTIONS]

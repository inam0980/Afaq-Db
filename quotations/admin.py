from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin

from quotations.models import Quotation


@admin.register(Quotation)
class QuotationAdmin(SimpleHistoryAdmin):
    """Read-only: totals and status are kept right by the quotation pages."""

    list_display = ["number", "customer", "title", "issue_date", "valid_until", "total", "status"]
    list_filter = ["status"]
    search_fields = ["number", "title", "customer__name", "customer__name_ar"]
    list_select_related = ["customer"]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    has_delete_permission = has_change_permission

from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin

from service_contracts.models import ServiceContract


@admin.register(ServiceContract)
class ServiceContractAdmin(SimpleHistoryAdmin):
    """Read-only: payments must match the total, which only the contract pages check."""

    list_display = ["number", "customer", "title", "start_date", "end_date", "total"]
    search_fields = ["number", "title", "customer__name", "customer__name_ar"]
    list_select_related = ["customer"]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    has_delete_permission = has_change_permission

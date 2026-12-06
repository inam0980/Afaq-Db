from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin

from contracts.models import Contract, ContractClause


@admin.register(ContractClause)
class ContractClauseAdmin(SimpleHistoryAdmin):
    list_display = ("section", "order", "text_en", "is_active")
    list_filter = ("section", "is_active")
    search_fields = ("text_en", "text_ar")


@admin.register(Contract)
class ContractAdmin(SimpleHistoryAdmin):
    """Read-only: contracts change only through the approval workflow."""

    list_display = ("number", "name_en", "position_en", "start_date", "end_date", "status")
    list_filter = ("status",)
    search_fields = ("number", "name_en", "name_ar", "id_number")

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

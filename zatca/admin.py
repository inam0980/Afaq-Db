from django.contrib import admin

from zatca.models import EgsUnit, ZatcaDocument, ZatcaRejection


@admin.register(EgsUnit)
class EgsUnitAdmin(admin.ModelAdmin):
    list_display = ("name", "environment", "is_active", "last_icv", "onboarded_at", "created_at")
    list_filter = ("environment", "is_active")
    readonly_fields = ("last_icv", "last_hash", "compliance_request_id", "onboarded_at", "created_at")
    exclude = ("private_key",)      # secrets and tokens are not editable (never shown in the form)


@admin.register(ZatcaDocument)
class ZatcaDocumentAdmin(admin.ModelAdmin):
    list_display = ("invoice", "icv", "status", "created_at")
    list_filter = ("status",)
    readonly_fields = [f.name for f in ZatcaDocument._meta.fields]

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ZatcaRejection)
class ZatcaRejectionAdmin(admin.ModelAdmin):
    list_display = ("document", "icv", "submitted_at")
    readonly_fields = [f.name for f in ZatcaRejection._meta.fields]

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

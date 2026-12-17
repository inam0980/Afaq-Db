from django import template

from zatca.models import EgsUnit, ZatcaDocument
from zatca.services import clearance_hold, local_check

register = template.Library()


@register.inclusion_tag("zatca/panel.html", takes_context=True)
def zatca_panel(context, invoice):
    doc = ZatcaDocument.objects.filter(invoice=invoice).select_related("egs").first()
    return {
        "invoice": invoice,
        "doc": doc,
        "problems": local_check(doc) if doc else None,
        "rejections": list(doc.rejections.all()) if doc else [],
        "egs_ready": EgsUnit.objects.exists(),
        "can_generate": context["perms"]["invoicing"]["issue_invoice"],
        "csrf_token": context.get("csrf_token"),
    }


@register.simple_tag
def zatca_clearance_hold(invoice):
    """True while a B2B invoice must not be printed or given to the buyer (not cleared by ZATCA yet)."""
    return clearance_hold(invoice)

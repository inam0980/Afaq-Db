from django import template

register = template.Library()


@register.filter
def sar(amount) -> str:
    """1234.5 -> "1,234.50" in every interface language (same digits as the printed contract)."""
    return f"{amount:,.2f}"

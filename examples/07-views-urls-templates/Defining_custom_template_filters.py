# core/templatetags/mechwash_filters.py
from django import template
from django.utils.html import format_html

register = template.Library()

@register.filter
def phone_format(value: str) -> str:
    """Format a phone number: +14165550100 -> (416) 555-0100"""
    if not value:
        return ""
    # Remove +1 prefix for North American numbers
    digits = value.lstrip("+").lstrip("1")
    if len(digits) == 10:
        return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
    return value


@register.filter
def currency(value, currency_code="USD") -> str:
    """Format a decimal as currency: 149.0 -> $149.00"""
    symbol = "$" if currency_code in ("USD", "CAD") else currency_code
    return f"{symbol}{value:,.2f}"


@register.simple_tag(takes_context=True)
def status_badge(context, status: str) -> str:
    """Render a coloured status badge."""
    colors = {
        "pending":    "bg-gray-100 text-gray-700",
        "checked_in": "bg-blue-100 text-blue-700",
        "in_progress":"bg-yellow-100 text-yellow-700",
        "ready":      "bg-green-100 text-green-700",
        "paid":       "bg-purple-100 text-purple-700",
    }
    css = colors.get(status, "bg-gray-100 text-gray-700")
    label = status.replace("_", " ").title()
    return format_html(
        '<span class="inline-flex px-2 py-0.5 rounded-full text-xs font-semibold {}">{}</span>',
        css, label
    )

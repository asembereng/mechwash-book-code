# apps/work_orders/templatetags/work_order_tags.py
from django import template

register = template.Library()

STATUS_BADGE_CLASSES = {
    "pending":     "bg-gray-100 text-gray-700",
    "checked_in":  "bg-blue-100 text-blue-700",
    "in_progress": "bg-yellow-100 text-yellow-800",
    "ready":       "bg-green-100 text-green-700",
    "paid":        "bg-green-200 text-green-800",
    "cancelled":   "bg-red-100 text-red-700",
}

STATUS_LABELS = {
    "pending":     "Pending",
    "checked_in":  "Checked In",
    "in_progress": "In Progress",
    "ready":       "Ready",
    "paid":        "Paid",
    "cancelled":   "Cancelled",
}

@register.filter
def status_badge_class(status: str) -> str:
    return STATUS_BADGE_CLASSES.get(status, "bg-gray-100 text-gray-600")

@register.filter
def status_label(status: str) -> str:
    return STATUS_LABELS.get(status, status.replace("_", " ").title())

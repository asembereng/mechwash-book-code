from django.utils.translation import gettext as _           # for use in functions
from django.utils.translation import gettext_lazy as _lazy  # for class attributes

# Use gettext_lazy in class bodies (evaluated at import time)
class WorkOrder(models.Model):
    STATUS_CHOICES = [
        ("pending",     _lazy("Pending")),
        ("checked_in",  _lazy("Checked In")),
        ("in_progress", _lazy("In Progress")),
        ("ready",       _lazy("Ready for Pickup")),
        ("paid",        _lazy("Paid")),
    ]

# Use gettext() in functions and views (evaluated at call time)
def status_change_message(new_status: str) -> str:
    if new_status == "ready":
        return _("Your vehicle is ready for pickup.")
    return _("Status updated.")

# Format strings with variables
from django.utils.translation import ngettext

def item_count_message(count: int) -> str:
    return ngettext(
        "%(count)d item",     # singular
        "%(count)d items",    # plural
        count
    ) % {"count": count}

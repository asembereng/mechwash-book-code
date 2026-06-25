import functools
import time
import logging

logger = logging.getLogger(__name__)

# A simple decorator
def require_staff(view_func):
    """Decorator that ensures the user is an active staff member."""
    @functools.wraps(view_func)   # preserves the original function's metadata
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            from django.http import HttpResponseForbidden
            return HttpResponseForbidden()
        if request.user.role not in ("owner", "manager", "front_desk"):
            from django.http import HttpResponseForbidden
            return HttpResponseForbidden()
        return view_func(request, *args, **kwargs)
    return wrapper

# Usage — the @ syntax is just syntactic sugar
@require_staff
def work_order_list(request):
    ...

# The above is exactly equivalent to:
# work_order_list = require_staff(work_order_list)

# apps/core/decorators.py
from functools import wraps
from django.http import HttpResponse
from django.shortcuts import redirect

def requires_plan(*tiers: str):
    """
    Decorator that enforces a minimum subscription tier.
    Usage: @requires_plan("pro", "business")
    """
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            shop = getattr(request, "shop", None)
            if shop is None:
                return redirect("home")

            sub = shop.subscription
            if sub.tier not in tiers:
                if request.htmx:
                    return HttpResponse(
                        '<div class="upgrade-prompt">Upgrade to Pro to use this feature.</div>'
                    )
                return redirect("billing:upgrade")

            return view_func(request, *args, **kwargs)
        return _wrapped
    return decorator

# Usage:
@login_required
@requires_plan("pro", "business")
def customer_export(request):
    """CSV export is a Pro+ feature."""
    ...

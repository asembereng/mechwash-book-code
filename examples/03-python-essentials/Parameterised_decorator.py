def require_role(*roles):
    """Decorator that restricts access to specific roles."""
    def decorator(view_func):
        @functools.wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if request.user.role not in roles:
                from django.http import HttpResponseForbidden
                return HttpResponseForbidden()
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator

@require_role("owner", "manager")
def analytics_dashboard(request):
    ...

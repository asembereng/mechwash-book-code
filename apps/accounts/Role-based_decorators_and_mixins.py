# apps/accounts/permissions.py
from functools import wraps
from django.core.exceptions import PermissionDenied

def role_required(*roles: str):
    """Decorator that restricts access to users with specific roles."""
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            if not request.user.is_authenticated:
                from django.contrib.auth.views import redirect_to_login
                return redirect_to_login(request.get_full_path())
            if request.user.role not in roles:
                raise PermissionDenied   # returns HTTP 403
            return view_func(request, *args, **kwargs)
        return _wrapped
    return decorator


# Usage:
from apps.accounts.permissions import role_required

@role_required("owner", "manager")
def delete_customer(request, pk):
    """Only owners and managers can delete customers."""
    ...

@role_required("owner")
def billing_settings(request):
    """Only owners can access billing."""
    ...


# Mixin for CBVs:
from django.contrib.auth.mixins import AccessMixin

class RoleRequiredMixin(AccessMixin):
    required_roles: tuple[str, ...] = ()

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if request.user.role not in self.required_roles:
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)

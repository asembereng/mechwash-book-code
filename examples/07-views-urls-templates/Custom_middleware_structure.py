# core/middleware.py
from django.http import HttpRequest, HttpResponse
from typing import Callable

class TenantMiddleware:
    """
    Resolves the current shop (tenant) from the request.
    Sets request.shop so all views can access it.
    """

    def __init__(self, get_response: Callable):
        self.get_response = get_response   # the next middleware or view

    def __call__(self, request: HttpRequest) -> HttpResponse:
        # Code here runs BEFORE the view
        self._resolve_tenant(request)

        response = self.get_response(request)

        # Code here runs AFTER the view
        return response

    def _resolve_tenant(self, request: HttpRequest) -> None:
        """Find the shop from the subdomain or session."""
        from tenants.models import Shop

        host = request.get_host().split(":")[0]   # remove port
        slug = host.split(".")[0]                 # e.g. "joes-auto" from "joes-auto.mechwash.app"

        try:
            shop = Shop.objects.get(slug=slug, is_active=True)
            request.shop = shop
        except Shop.DoesNotExist:
            request.shop = None

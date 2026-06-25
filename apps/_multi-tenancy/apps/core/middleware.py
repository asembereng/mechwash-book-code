from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect
from typing import Callable

EXEMPT_PATHS = ["/admin/", "/health/", "/stripe/webhook/"]

class TenantMiddleware:
    def __init__(self, get_response: Callable):
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        self._attach_shop(request)
        return self.get_response(request)

    def _attach_shop(self, request: HttpRequest) -> None:
        from tenants.models import Shop

        host = request.get_host().split(":")[0].lower()
        parts = host.split(".")

        # Expect: slug.mechwash.app (3 parts)
        # Or localhost/127.0.0.1 for development (use session fallback)
        if len(parts) >= 3 and parts[-2] == "mechwash":
            slug = parts[0]
            try:
                shop = Shop.objects.select_related(
                    "settings", "subscription"
                ).get(slug=slug, is_active=True)
                request.shop = shop
                return
            except Shop.DoesNotExist:
                pass

        # Development fallback: use session-stored shop slug
        if slug := request.session.get("active_shop_slug"):
            try:
                request.shop = Shop.objects.select_related(
                    "settings", "subscription"
                ).get(slug=slug, is_active=True)
                return
            except Shop.DoesNotExist:
                pass

        request.shop = None

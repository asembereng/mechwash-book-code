# apps/core/middleware.py (extended)
# After resolving request.shop, set the PostgreSQL session variable
# so RLS policies can use it.

from django.db import connection

class TenantMiddleware:
    def __call__(self, request: HttpRequest) -> HttpResponse:
        self._attach_shop(request)
        if request.shop:
            self._set_rls_variable(request.shop.id)
        return self.get_response(request)

    def _set_rls_variable(self, tenant_id: str) -> None:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT set_config('app.current_tenant', %s, false)",
                [str(tenant_id)]
            )

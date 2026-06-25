"""Tenant middleware stub — full implementation in Chapter 10."""
class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

# config/settings/base.py
INSTALLED_APPS = [..., "django_htmx"]
MIDDLEWARE = [..., "django_htmx.middleware.HtmxMiddleware", ...]

# In any view:
def work_order_detail(request, pk):
    order = get_object_or_404(WorkOrder, pk=pk, tenant_id=request.user.tenant_id)

    if request.htmx:
        # HTMX request: return only the fragment that changed
        return render(request, "work_orders/partials/status_card.html",
                      {"order": order})
    # Full page request: render complete page
    return render(request, "work_orders/detail.html", {"order": order})

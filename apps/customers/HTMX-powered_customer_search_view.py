# apps/customers/htmx_views.py

def customer_search(request):
    """
    Called on every keystroke via hx-trigger="keyup changed delay:300ms".
    Returns a table body fragment of matching customers.
    """
    query = request.GET.get("q", "").strip()
    shop_id = request.user.tenant_id

    if len(query) < 2:
        return HttpResponse("")   # empty response clears the results

    from django.db.models import Q
    customers = Customer.objects.for_tenant(shop_id).filter(
        Q(first_name__icontains=query) |
        Q(last_name__icontains=query) |
        Q(phone_normalized__contains=query.replace(" ", "").replace("-", ""))
    ).prefetch_related("vehicles")[:10]

    return render(request, "customers/partials/search_results.html",
                  {"customers": customers})

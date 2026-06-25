# apps/bookings/views.py

def public_booking(request):
    """
    The customer-facing online booking page.
    No authentication required -- this is a public URL.
    """
    shop = request.shop   # resolved by TenantMiddleware
    if not shop or not shop.accepts_online_booking:
        return render(request, "bookings/booking_closed.html")

    services = Service.objects.for_tenant(shop.id).filter(
        is_active=True, is_online_bookable=True
    ).select_related("category").order_by("category__sort_order", "sort_order")

    return render(request, "bookings/public.html", {
        "shop": shop,
        "services": services,
    })


def available_slots(request):
    """
    HTMX endpoint: return available time slots for a date.
    Called: hx-get="/book/slots/?date=2026-06-24&service_id=uuid"
    """
    from datetime import date
    shop = request.shop
    service_id = request.GET.get("service_id")
    date_str   = request.GET.get("date")

    try:
        selected_date = date.fromisoformat(date_str)
        service = Service.objects.get(pk=service_id, tenant_id=shop.id)
    except (ValueError, Service.DoesNotExist):
        return HttpResponse("<p>Invalid request.</p>", status=400)

    engine = AvailabilityEngine(shop)
    slots  = engine.get_available_slots(selected_date, service.duration_minutes)

    return render(request, "bookings/partials/slots.html", {
        "slots": slots,
        "selected_date": selected_date,
        "service": service,
    })

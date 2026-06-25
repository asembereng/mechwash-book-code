# apps/services/htmx_views.py
from django.http import HttpResponse

def service_price(request, pk):
    """
    Return the price for a service based on the selected vehicle type.
    Called via: hx-get="/services/{pk}/price/?vehicle_type=suv"
    """
    from .models import Service
    service = get_object_or_404(Service, pk=pk, tenant_id=request.shop.id)
    vehicle_type = request.GET.get("vehicle_type")

    price = service.price_for_vehicle(vehicle_type)

    return HttpResponse(
        f'<span id="service-price" class="text-2xl font-bold text-gray-900">'
        f'${price:,.2f}</span>'
    )

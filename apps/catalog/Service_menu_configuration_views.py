# apps/services/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from apps.accounts.permissions import role_required
from .models import ServiceCategory, Service, ServiceVehiclePrice
from .forms import ServiceForm, ServiceVehiclePriceFormSet

@login_required
@role_required("owner", "manager")
def service_menu(request):
    """View and manage the service menu (owner/manager only)."""
    categories = ServiceCategory.objects.for_tenant(
        request.user.tenant_id
    ).prefetch_related("services__vehicle_prices")

    return render(request, "services/menu.html", {
        "categories": categories,
    })


@login_required
@role_required("owner", "manager")
def service_edit(request, pk):
    """Edit a service and its vehicle-specific prices."""
    service = get_object_or_404(Service, pk=pk, tenant_id=request.user.tenant_id)

    if request.method == "POST":
        form = ServiceForm(request.POST, instance=service)
        price_formset = ServiceVehiclePriceFormSet(request.POST, instance=service)

        if form.is_valid() and price_formset.is_valid():
            form.save()
            price_formset.save()

            if request.htmx:
                return render(request, "services/partials/service_row.html",
                              {"service": service})
            return redirect("services:menu")
    else:
        form = ServiceForm(instance=service)
        price_formset = ServiceVehiclePriceFormSet(instance=service)

    return render(request, "services/edit.html", {
        "service": service,
        "form": form,
        "price_formset": price_formset,
    })

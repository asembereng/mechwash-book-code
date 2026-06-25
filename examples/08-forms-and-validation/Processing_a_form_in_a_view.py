# bookings/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import WalkInBookingForm
from .services import BookingService

def create_walk_in(request):
    if request.method == "POST":
        form = WalkInBookingForm(request.POST)
        if form.is_valid():
            # form.cleaned_data contains validated, normalised data
            try:
                booking = BookingService.create_walk_in(
                    tenant_id=request.user.tenant_id,
                    phone=form.cleaned_data["customer_phone"],
                    first_name=form.cleaned_data.get("first_name", ""),
                    service_id=form.cleaned_data["service_id"],
                    created_by=request.user,
                )
                messages.success(request, f"Walk-in created: {booking.number}")
                return redirect("work_orders:detail", pk=booking.work_order.pk)
            except Exception as e:
                messages.error(request, str(e))
    else:
        form = WalkInBookingForm()   # unbound form (no data)

    return render(request, "bookings/walk_in.html", {"form": form})

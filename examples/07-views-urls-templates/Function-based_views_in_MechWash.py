# work_orders/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.utils import timezone

from .models import WorkOrder
from .services import WorkOrderService

@login_required
def work_order_list(request):
    """Show all active work orders for the current shop."""
    # request.user is set by Django's AuthenticationMiddleware
    shop_id = request.user.tenant_id

    orders = WorkOrder.objects.for_tenant(shop_id).select_related(
        "customer", "vehicle", "assigned_to"
    ).order_by("status", "created_at")

    # Django's render() shortcut: finds template, renders it with context
    return render(request, "work_orders/list.html", {
        "orders": orders,
        "page_title": "Work Orders",
    })


@login_required
def work_order_detail(request, pk):
    """Show and manage a single work order."""
    # get_object_or_404: if not found, return 404 response instead of crashing
    order = get_object_or_404(
        WorkOrder.objects.select_related("customer", "vehicle"),
        pk=pk,
        tenant_id=request.user.tenant_id,  # always filter by tenant!
    )
    return render(request, "work_orders/detail.html", {"order": order})


@login_required
@require_POST    # returns 405 Method Not Allowed for non-POST requests
def update_status(request, pk):
    """Update a work order's status."""
    order = get_object_or_404(WorkOrder, pk=pk, tenant_id=request.user.tenant_id)
    new_status = request.POST.get("status")

    try:
        WorkOrderService.update_status(order, new_status, request.user)
    except ValueError as e:
        from django.contrib import messages
        messages.error(request, str(e))

    return redirect("work_orders:detail", pk=order.pk)

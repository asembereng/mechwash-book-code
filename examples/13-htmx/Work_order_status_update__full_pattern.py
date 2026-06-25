# apps/work_orders/views.py
from django.views.decorators.http import require_POST
from django.http import HttpResponse

@login_required
@require_POST
def update_status(request, pk):
    order = get_object_or_404(WorkOrder, pk=pk, tenant_id=request.user.tenant_id)
    new_status = request.POST.get("status")

    # Validate the transition
    valid_transitions = {
        "pending":     ["checked_in"],
        "checked_in":  ["in_progress"],
        "in_progress": ["ready"],
        "ready":       ["paid"],
    }
    if new_status not in valid_transitions.get(order.status, []):
        return HttpResponse(
            f"<p class='text-red-600'>Cannot move to {new_status}</p>",
            status=422
        )

    order.status = new_status
    order.save(update_fields=["status", "updated_at"])

    # HTMX: return updated status badge + action buttons fragment
    if request.htmx:
        return render(request, "work_orders/partials/status_section.html",
                      {"order": order})

    # Full page: redirect back
    return redirect("work_orders:detail", pk=order.pk)

# apps/work_orders/views.py

@login_required
def kanban(request):
    """
    The main staff dashboard: work orders in Kanban columns by status.
    """
    shop_id = request.user.tenant_id
    statuses = [
        WorkOrder.STATUS_PENDING,
        WorkOrder.STATUS_CHECKED_IN,
        WorkOrder.STATUS_IN_PROGRESS,
        WorkOrder.STATUS_READY,
    ]

    columns = {}
    base_qs = WorkOrder.objects.filter(
        tenant_id=shop_id,
        created_at__date=timezone.now().date(),
    ).select_related("customer", "vehicle", "assigned_to")

    for status in statuses:
        columns[status] = list(base_qs.filter(status=status).order_by("priority", "created_at"))

    return render(request, "work_orders/kanban.html", {
        "columns": columns,
        "statuses": statuses,
    })

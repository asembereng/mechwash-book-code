# In WorkOrderService.update_status(), add after saving:
if new_status in (WorkOrder.STATUS_READY, WorkOrder.STATUS_IN_PROGRESS):
    from .tasks import broadcast_work_order_status
    broadcast_work_order_status.delay(str(work_order.id), new_status)

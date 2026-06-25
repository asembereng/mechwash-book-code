# work_orders/tasks.py
from celery import shared_task
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

@shared_task
def broadcast_work_order_status(work_order_id: str, status: str) -> None:
    """
    Broadcast a status change to all connected WebSocket clients.
    Called by WorkOrderService.update_status().
    """
    channel_layer = get_channel_layer()
    group_name    = f"work_order_{work_order_id}"

    async_to_sync(channel_layer.group_send)(
        group_name,
        {
            "type":    "status_update",  # matches consumer method name
            "status":  status,
            "message": f"Status changed to {status}",
        }
    )

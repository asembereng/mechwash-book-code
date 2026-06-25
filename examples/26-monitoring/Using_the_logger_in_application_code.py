import logging

logger = logging.getLogger(__name__)  # e.g., "apps.work_orders.services"

class WorkOrderService:
    @staticmethod
    def update_status(work_order, new_status, changed_by):
        # ...
        logger.info(
            "Work order status updated",
            extra={
                "work_order_id": str(work_order.id),
                "from_status":   work_order.status,
                "to_status":     new_status,
                "changed_by_id": str(changed_by.id) if changed_by else None,
            }
        )

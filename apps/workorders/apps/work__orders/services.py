from django.db import transaction
from django.utils import timezone
from django.core.exceptions import ValidationError

class WorkOrderService:

    @staticmethod
    def create(tenant_id, customer, vehicle, created_by, booking=None,
               service_ids=None) -> "WorkOrder":
        """Create a new work order, optionally from a booking."""
        from .models import WorkOrder, WorkOrderLineItem
        from core.utils import generate_wo_number

        with transaction.atomic():
            number = generate_wo_number(tenant_id)   # e.g., WO-0043
            wo = WorkOrder.objects.create(
                tenant_id=tenant_id,
                customer=customer,
                vehicle=vehicle,
                booking=booking,
                number=number,
                created_by=created_by,
            )
            # Add initial line items from booking's service
            if booking and booking.service:
                WorkOrderLineItem.objects.create(
                    work_order=wo,
                    service=booking.service,
                    description=booking.service.name,
                    unit_price=booking.service.price_for_vehicle(
                        getattr(vehicle, "vehicle_type", None)
                    ),
                    quantity=1,
                )
                WorkOrderService.recalculate_total(wo)

        return wo

    @staticmethod
    def update_status(work_order, new_status: str, changed_by) -> None:
        """Advance the work order to a new status, logging the change."""
        from .models import WorkOrder, WorkOrderStatusLog

        valid = WorkOrder.VALID_TRANSITIONS.get(work_order.status, [])
        if new_status not in valid:
            raise ValidationError(
                f"Cannot move from '{work_order.status}' to '{new_status}'."
            )

        old_status = work_order.status
        now = timezone.now()

        # Set timestamp fields based on transition
        if new_status == WorkOrder.STATUS_CHECKED_IN:
            work_order.checked_in_at = now
        elif new_status == WorkOrder.STATUS_PAID:
            work_order.paid_at = now
        elif new_status in (WorkOrder.STATUS_READY, WorkOrder.STATUS_IN_PROGRESS):
            if new_status == WorkOrder.STATUS_IN_PROGRESS:
                pass  # could set started_at
            elif new_status == WorkOrder.STATUS_READY:
                work_order.completed_at = now

        work_order.status = new_status

        with transaction.atomic():
            work_order.save(update_fields=[
                "status", "checked_in_at", "completed_at", "paid_at", "updated_at"
            ])
            WorkOrderStatusLog.objects.create(
                work_order=work_order,
                from_status=old_status,
                to_status=new_status,
                changed_by=changed_by,
            )

        # Notify customer via SMS when vehicle is ready
        if new_status == WorkOrder.STATUS_READY:
            from notifications.tasks import send_vehicle_ready_sms
            send_vehicle_ready_sms.delay(str(work_order.id))

    @staticmethod
    def recalculate_total(work_order) -> None:
        """Recompute subtotal, tax, and total from line items."""
        from django.db.models import Sum
        from .models import WorkOrderLineItem

        subtotal = WorkOrderLineItem.objects.filter(
            work_order=work_order
        ).aggregate(s=Sum("total"))["s"] or 0

        tax_rate = work_order.customer.tenant.tax_rate  # from Shop
        tax      = subtotal * tax_rate

        work_order.subtotal   = subtotal
        work_order.tax_amount = tax
        work_order.total      = subtotal - work_order.discount + tax + work_order.tip_amount
        work_order.save(update_fields=["subtotal", "tax_amount", "total", "updated_at"])

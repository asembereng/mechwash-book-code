# apps/payments/tasks.py
from celery import shared_task

@shared_task(bind=True, max_retries=3)
def process_payment_success(self, stripe_pi_id: str):
    """Mark payment as succeeded and advance work order to Paid."""
    try:
        payment = Payment.objects.select_related("work_order").get(
            stripe_pi_id=stripe_pi_id
        )
    except Payment.DoesNotExist:
        # Idempotent: if we already processed it, that's fine
        return

    if payment.status == Payment.STATUS_SUCCEEDED:
        return   # already processed

    payment.status = Payment.STATUS_SUCCEEDED
    payment.save(update_fields=["status", "updated_at"])

    # Advance work order
    from work_orders.services import WorkOrderService
    from accounts.models import User
    system_user = None  # system-initiated, no human user
    try:
        WorkOrderService.update_status(payment.work_order, "paid", system_user)
    except Exception as exc:
        raise self.retry(exc=exc, countdown=60)

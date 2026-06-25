from celery import shared_task
from celery.utils.log import get_task_logger

logger = get_task_logger(__name__)

# ── Simple task ───────────────────────────────────────────────────────────────
@shared_task
def send_welcome_email(user_id: str) -> None:
    from accounts.models import User
    from django.core.mail import send_mail

    user = User.objects.get(pk=user_id)
    send_mail(
        subject="Welcome to MechWash!",
        message=f"Hi {user.first_name}, your account is ready.",
        from_email=None,    # uses DEFAULT_FROM_EMAIL
        recipient_list=[user.email],
    )


# ── Task with retries (for unreliable external services) ─────────────────────
@shared_task(bind=True, max_retries=3, default_retry_delay=60)
def generate_invoice_pdf(self, work_order_id: str) -> None:
    """Generate a PDF invoice using WeasyPrint."""
    from work_orders.models import WorkOrder

    try:
        order = WorkOrder.objects.select_related(
            "customer", "vehicle", "line_items"
        ).get(pk=work_order_id)
    except WorkOrder.DoesNotExist:
        logger.warning(f"WorkOrder {work_order_id} not found; skipping PDF generation")
        return

    try:
        from weasyprint import HTML
        from django.template.loader import render_to_string

        html = render_to_string("work_orders/invoice.html", {"order": order})
        pdf  = HTML(string=html).write_pdf()

        # Save PDF (to S3 or local media)
        filename = f"invoices/WO-{order.number}.pdf"
        _save_pdf(filename, pdf)

        logger.info(f"PDF generated for {order.number}")

    except Exception as exc:
        logger.error(f"PDF generation failed for {order.number}: {exc}")
        raise self.retry(exc=exc)


# ── Idempotent task (safe to run multiple times) ──────────────────────────────
@shared_task
def sync_work_order_totals(tenant_id: str) -> None:
    """Recalculate all work order totals for a tenant. Safe to run repeatedly."""
    from work_orders.models import WorkOrder
    from work_orders.services import WorkOrderService

    orders = WorkOrder.objects.filter(
        tenant_id=tenant_id,
        status__in=["pending", "checked_in", "in_progress"]
    )
    for order in orders:
        WorkOrderService.recalculate_total(order)

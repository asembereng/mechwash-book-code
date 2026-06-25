from celery import shared_task
from celery.utils.log import get_task_logger
from .sms import send_sms

logger = get_task_logger(__name__)

@shared_task(bind=True, max_retries=3, default_retry_delay=60)
def send_vehicle_ready_sms(self, work_order_id: str):
    """Notify the customer their vehicle is ready for pickup."""
    from work_orders.models import WorkOrder
    from tenants.models import Shop

    try:
        order = WorkOrder.objects.select_related(
            "customer", "vehicle"
        ).get(pk=work_order_id)
    except WorkOrder.DoesNotExist:
        logger.error(f"WorkOrder {work_order_id} not found")
        return

    customer = order.customer
    if customer.sms_opt_out:
        return

    shop = Shop.objects.get(pk=order.tenant_id)

    # Get the template for this shop
    try:
        template = shop.notification_templates.get(type="vehicle_ready")
        body = template.render(
            language=customer.preferred_language,
            customer_name=customer.first_name,
            shop_name=shop.name,
            vehicle=f"{order.vehicle.year} {order.vehicle.make} {order.vehicle.model}",
            shop_phone=shop.phone,
        )
    except Exception:
        # Fallback English message
        body = (
            f"Hi {customer.first_name}! Your {order.vehicle.year} {order.vehicle.make} "
            f"is ready for pickup at {shop.name}. See you soon!"
        )

    try:
        sid = send_sms(to_phone=customer.phone_normalized, body=body)
        # Log the outbound message
        from .models import SmsMessage, SmsConversation
        conv, _ = SmsConversation.objects.get_or_create(
            tenant_id=order.tenant_id,
            customer=customer,
            defaults={"shop_phone": settings.TWILIO_PHONE_NUMBER,
                      "customer_phone": customer.phone_normalized}
        )
        SmsMessage.objects.create(
            conversation=conv,
            direction="outbound",
            body=body,
            twilio_sid=sid or "",
        )
    except Exception as exc:
        raise self.retry(exc=exc)


@shared_task(bind=True, max_retries=2, default_retry_delay=300)
def send_appointment_reminder(self, booking_id: str, hours_before: int = 24):
    """Send a booking reminder SMS."""
    from bookings.models import Booking

    try:
        booking = Booking.objects.select_related("customer", "service", "vehicle").get(
            pk=booking_id
        )
    except Booking.DoesNotExist:
        return

    if booking.status != Booking.STATUS_CONFIRMED:
        return   # Cancelled -- don't send reminder

    customer = booking.customer
    if customer.sms_opt_out:
        return

    service_name = booking.service.name if booking.service else "your appointment"
    scheduled_str = booking.scheduled_at.strftime("%A, %B %-d at %-I:%M %p")

    body = (
        f"Reminder: {service_name} is scheduled for {scheduled_str}. "
        f"Reply STOP to opt out."
    )
    try:
        send_sms(customer.phone_normalized, body)
    except Exception as exc:
        raise self.retry(exc=exc)

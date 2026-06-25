# apps/notifications/tasks.py

@shared_task
def detect_no_shows() -> None:
    """
    Mark bookings as no-show if the customer hasn't checked in
    and the appointment was over 30 minutes ago.
    """
    from datetime import timedelta
    from django.utils import timezone
    from bookings.models import Booking
    from customers.models import Customer

    cutoff = timezone.now() - timedelta(minutes=30)

    no_shows = Booking.objects.filter(
        status=Booking.STATUS_CONFIRMED,
        scheduled_at__lt=cutoff,
    )

    for booking in no_shows:
        booking.status = Booking.STATUS_NO_SHOW
        booking.save(update_fields=["status"])

        # Increment no-show counter on the customer
        Customer.objects.filter(pk=booking.customer_id).update(
            no_show_count=models.F("no_show_count") + 1
        )
        logger.info(f"Marked booking {booking.confirmation_number} as no-show")

    return f"Processed {no_shows.count()} no-shows"

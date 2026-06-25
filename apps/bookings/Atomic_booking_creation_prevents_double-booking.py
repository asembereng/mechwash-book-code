# apps/bookings/services.py
from django.db import transaction
from .availability import AvailabilityEngine
from .models import Booking

class SlotNotAvailableError(Exception):
    pass

class BookingService:
    @staticmethod
    def create(tenant_id, customer, vehicle, service, scheduled_at,
               created_by, source="staff") -> Booking:
        """
        Create a booking atomically, preventing double-booking.
        Raises SlotNotAvailableError if the slot is taken.
        """
        from tenants.models import Shop
        shop = Shop.objects.select_related("settings").get(pk=tenant_id)
        engine = AvailabilityEngine(shop)

        # All operations inside atomic() see the same snapshot
        with transaction.atomic():
            # SELECT FOR UPDATE locks the bookings table for this tenant+time range
            # during the check, so no other request can sneak in
            if not engine.is_slot_available(scheduled_at, service.duration_minutes):
                raise SlotNotAvailableError(
                    "That time slot is no longer available. Please choose another."
                )

            # Create the booking inside the same transaction
            from services.utils import total_duration_minutes
            duration = total_duration_minutes([service.id])
            ends_at  = scheduled_at + timedelta(minutes=duration)

            booking = Booking.objects.create(
                tenant_id=tenant_id,
                customer=customer,
                vehicle=vehicle,
                service=service,
                scheduled_at=scheduled_at,
                ends_at=ends_at,
                duration_minutes=duration,
                status=Booking.STATUS_CONFIRMED,
                source=source,
                confirmation_number=BookingService._generate_confirmation(),
                created_by_id=created_by.id if created_by else None,
            )

        return booking

    @staticmethod
    def _generate_confirmation() -> str:
        """Generate a short, human-readable confirmation code."""
        import random, string
        return "".join(random.choices(string.ascii_uppercase + string.digits, k=6))

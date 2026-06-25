from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
from django.utils import timezone
from typing import List

class TimeSlot:
    def __init__(self, start: datetime, end: datetime, available: bool = True):
        self.start = start
        self.end   = end
        self.available = available

    def __repr__(self) -> str:
        return f"TimeSlot({self.start.strftime('%H:%M')}--{self.end.strftime('%H:%M')}, available={self.available})"


class AvailabilityEngine:
    """Calculates available time slots for a shop."""

    def __init__(self, shop):
        self.shop = shop
        self.tz   = ZoneInfo(shop.timezone)
        self.settings = shop.settings

    def get_available_slots(
        self, requested_date: date, duration_minutes: int
    ) -> List[TimeSlot]:
        """
        Return a list of available time slots for a given date and duration.

        Algorithm:
        1. Get shop's business hours for this weekday.
        2. Generate all possible slots (slot_duration_minutes increments).
        3. For each slot, check if it conflicts with existing bookings.
        4. Return only non-conflicting slots.
        """
        # Step 1: Get business hours
        day_name = requested_date.strftime("%a").lower()  # "mon", "tue", etc.
        hours = self.settings.business_hours.get(day_name)
        if not hours:
            return []   # shop is closed this day

        open_time  = datetime.strptime(hours["open"],  "%H:%M").time()
        close_time = datetime.strptime(hours["close"], "%H:%M").time()

        open_dt  = datetime.combine(requested_date, open_time,  tzinfo=self.tz)
        close_dt = datetime.combine(requested_date, close_time, tzinfo=self.tz)

        # Step 2: Generate candidate slots
        slot_interval = timedelta(minutes=self.settings.get_slot_duration())
        buffer        = timedelta(minutes=self.settings.get_buffer_minutes())
        service_block = timedelta(minutes=duration_minutes)

        slots = []
        current = open_dt
        while current + service_block + buffer <= close_dt:
            slots.append(TimeSlot(
                start=current,
                end=current + service_block + buffer,
            ))
            current += slot_interval

        # Step 3: Mark conflicting slots
        existing = self._get_existing_bookings(requested_date)
        for slot in slots:
            for booking in existing:
                if self._overlaps(slot.start, slot.end, booking.scheduled_at, booking.ends_at):
                    slot.available = False
                    break

        return slots

    def is_slot_available(self, start: datetime, duration_minutes: int) -> bool:
        """Quick check: is a specific time slot available?"""
        from django.db import transaction
        buffer  = self.settings.get_buffer_minutes()
        end     = start + timedelta(minutes=duration_minutes + buffer)

        # Use SELECT FOR UPDATE to lock during check (prevents race conditions)
        with transaction.atomic():
            conflict = Booking.objects.select_for_update().filter(
                tenant_id=self.shop.id,
                status__in=[Booking.STATUS_CONFIRMED, Booking.STATUS_PENDING],
                scheduled_at__lt=end,
                ends_at__gt=start,
            ).exists()
        return not conflict

    def _get_existing_bookings(self, target_date: date) -> list:
        from .models import Booking
        start_of_day = datetime.combine(target_date, datetime.min.time(), tzinfo=self.tz)
        end_of_day   = start_of_day + timedelta(days=1)

        return list(Booking.objects.filter(
            tenant_id=self.shop.id,
            scheduled_at__gte=start_of_day,
            scheduled_at__lt=end_of_day,
            status__in=[Booking.STATUS_CONFIRMED, Booking.STATUS_PENDING],
        ))

    @staticmethod
    def _overlaps(a_start, a_end, b_start, b_end) -> bool:
        """Check if two time ranges overlap."""
        return a_start < b_end and a_end > b_start

import uuid
from django.db import models
from apps.core.models import BaseModel

class Booking(BaseModel):
    """An appointment for one or more services at a specific time."""

    SOURCE_ONLINE   = "online"
    SOURCE_WALK_IN  = "walk_in"
    SOURCE_STAFF    = "staff"
    SOURCE_CHOICES  = [
        (SOURCE_ONLINE,  "Online Booking"),
        (SOURCE_WALK_IN, "Walk-In"),
        (SOURCE_STAFF,   "Staff Created"),
    ]

    STATUS_PENDING   = "pending"
    STATUS_CONFIRMED = "confirmed"
    STATUS_CANCELLED = "cancelled"
    STATUS_NO_SHOW   = "no_show"
    STATUS_COMPLETED = "completed"
    STATUS_CHOICES = [
        (STATUS_PENDING,   "Pending"),
        (STATUS_CONFIRMED, "Confirmed"),
        (STATUS_CANCELLED, "Cancelled"),
        (STATUS_NO_SHOW,   "No-Show"),
        (STATUS_COMPLETED, "Completed"),
    ]

    customer   = models.ForeignKey("customers.Customer", on_delete=models.PROTECT,
                                    related_name="bookings")
    vehicle    = models.ForeignKey("customers.Vehicle", on_delete=models.PROTECT,
                                    related_name="bookings")
    service    = models.ForeignKey("services.Service", on_delete=models.PROTECT,
                                    null=True, blank=True)
    package    = models.ForeignKey("services.Package", on_delete=models.PROTECT,
                                    null=True, blank=True)

    # Scheduling
    scheduled_at    = models.DateTimeField()     # start time (shop's timezone)
    ends_at         = models.DateTimeField()     # calculated from service duration
    duration_minutes = models.PositiveSmallIntegerField()

    # Status
    source  = models.CharField(max_length=20, choices=SOURCE_CHOICES,
                                default=SOURCE_STAFF)
    status  = models.CharField(max_length=20, choices=STATUS_CHOICES,
                                default=STATUS_PENDING)

    # Deposit
    deposit_amount = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    deposit_paid   = models.BooleanField(default=False)

    # Confirmation
    confirmation_number = models.CharField(max_length=20, unique=True)
    notes = models.TextField(blank=True)

    # Reminders
    reminder_24h_sent = models.BooleanField(default=False)
    reminder_2h_sent  = models.BooleanField(default=False)

    class Meta:
        db_table = "bookings"
        indexes  = [
            models.Index(fields=["tenant_id", "scheduled_at"]),
            models.Index(fields=["tenant_id", "status"]),
        ]

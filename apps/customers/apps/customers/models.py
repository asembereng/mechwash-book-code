import uuid
from django.db import models
from apps.core.models import BaseModel

class Customer(BaseModel):
    """A vehicle owner who does business with the shop."""

    first_name  = models.CharField(max_length=100)
    last_name   = models.CharField(max_length=100, blank=True, default="")

    # Phone is the primary identifier. Two fields:
    # - phone: as entered by staff (display)
    # - phone_normalized: E.164 (used for lookup, SMS, and deduplication)
    phone            = models.CharField(max_length=20)
    phone_normalized = models.CharField(max_length=20)

    email = models.EmailField(blank=True, null=True)

    # Preferences
    preferred_language = models.CharField(
        max_length=5, choices=[("en", "English"), ("es", "Spanish")], default="en"
    )
    marketing_opt_in = models.BooleanField(default=True)
    sms_opt_out      = models.BooleanField(default=False)

    # Lifetime metrics (updated by Celery tasks, not on every save)
    total_visits   = models.PositiveIntegerField(default=0)
    total_spent    = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    no_show_count  = models.PositiveSmallIntegerField(default=0)
    is_vip         = models.BooleanField(default=False)

    # Source tracking
    SOURCE_WALK_IN    = "walk_in"
    SOURCE_ONLINE     = "online"
    SOURCE_REFERRAL   = "referral"
    SOURCE_CHOICES = [
        (SOURCE_WALK_IN,  "Walk-In"),
        (SOURCE_ONLINE,   "Online Booking"),
        (SOURCE_REFERRAL, "Referral"),
    ]
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES,
                               default=SOURCE_WALK_IN)

    notes = models.TextField(blank=True)

    class Meta:
        db_table = "customers"
        constraints = [
            models.UniqueConstraint(
                fields=["tenant_id", "phone_normalized"],
                condition=models.Q(deleted_at__isnull=True),  # soft-delete aware
                name="uq_customers_tenant_phone_active",
            )
        ]
        indexes = [
            models.Index(fields=["tenant_id", "phone_normalized"]),
            models.Index(fields=["tenant_id", "last_name", "first_name"]),
        ]

    def __str__(self) -> str:
        name = f"{self.first_name} {self.last_name}".strip()
        return name or self.phone_normalized

    @property
    def display_phone(self) -> str:
        """Return phone in (NXX) NXX-XXXX format."""
        digits = self.phone_normalized.lstrip("+1")
        if len(digits) == 10:
            return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
        return self.phone_normalized

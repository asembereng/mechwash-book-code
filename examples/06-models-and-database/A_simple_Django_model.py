# customers/models.py
import uuid
from django.db import models

class Customer(models.Model):
    """A vehicle owner who does business with a shop."""

    # UUIDField as primary key (not auto-increment integer)
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    # Multi-tenancy: every row belongs to a shop
    tenant_id = models.UUIDField(db_index=True)   # FK without ORM enforcement

    # Contact information
    first_name = models.CharField(max_length=100)
    last_name  = models.CharField(max_length=100, blank=True, default="")
    phone      = models.CharField(max_length=20)
    phone_normalized = models.CharField(max_length=20)  # E.164 format
    email      = models.EmailField(blank=True, null=True)

    # Preferences
    preferred_language = models.CharField(
        max_length=5,
        choices=[("en", "English"), ("es", "Spanish")],
        default="en",
    )

    # Flags
    is_vip      = models.BooleanField(default=False)
    no_show_count = models.PositiveIntegerField(default=0)

    # Audit timestamps — auto-managed
    created_at  = models.DateTimeField(auto_now_add=True)   # set on creation only
    updated_at  = models.DateTimeField(auto_now=True)       # updated on every save
    deleted_at  = models.DateTimeField(null=True, blank=True)  # soft delete

    class Meta:
        db_table = "customers"     # explicit table name
        ordering = ["first_name", "last_name"]
        constraints = [
            models.UniqueConstraint(
                fields=["tenant_id", "phone"],
                name="uq_customers_tenant_phone",
            )
        ]

    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}".strip() or self.phone

    @property
    def display_name(self) -> str:
        name = f"{self.first_name} {self.last_name}".strip()
        return name or self.phone

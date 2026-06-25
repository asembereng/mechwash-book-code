import uuid
from django.db import models
from apps.core.models import BaseModel

class WorkOrder(BaseModel):
    """
    The central record for a job. Lifecycle:
    pending -> checked_in -> in_progress -> ready -> paid
    """

    STATUS_PENDING     = "pending"
    STATUS_CHECKED_IN  = "checked_in"
    STATUS_IN_PROGRESS = "in_progress"
    STATUS_READY       = "ready"
    STATUS_PAID        = "paid"
    STATUS_CANCELLED   = "cancelled"
    STATUS_CHOICES = [
        (STATUS_PENDING,     "Pending"),
        (STATUS_CHECKED_IN,  "Checked In"),
        (STATUS_IN_PROGRESS, "In Progress"),
        (STATUS_READY,       "Ready for Pickup"),
        (STATUS_PAID,        "Paid"),
        (STATUS_CANCELLED,   "Cancelled"),
    ]

    # Status machine: valid transitions
    VALID_TRANSITIONS = {
        STATUS_PENDING:     [STATUS_CHECKED_IN, STATUS_CANCELLED],
        STATUS_CHECKED_IN:  [STATUS_IN_PROGRESS, STATUS_CANCELLED],
        STATUS_IN_PROGRESS: [STATUS_READY],
        STATUS_READY:       [STATUS_PAID],
        STATUS_PAID:        [],     # terminal state
        STATUS_CANCELLED:   [],     # terminal state
    }

    # Relationships
    customer    = models.ForeignKey("customers.Customer", on_delete=models.PROTECT,
                                     related_name="work_orders")
    vehicle     = models.ForeignKey("customers.Vehicle", on_delete=models.PROTECT,
                                     related_name="work_orders")
    booking     = models.OneToOneField("bookings.Booking", on_delete=models.SET_NULL,
                                        null=True, blank=True, related_name="work_order")
    assigned_to = models.ForeignKey("accounts.User", on_delete=models.SET_NULL,
                                     null=True, blank=True,
                                     related_name="assigned_work_orders")
    created_by  = models.ForeignKey("accounts.User", on_delete=models.SET_NULL,
                                     null=True, related_name="created_work_orders")

    # Identification
    number = models.CharField(max_length=20)   # e.g., WO-0042

    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES,
                               default=STATUS_PENDING)
    priority = models.PositiveSmallIntegerField(default=0)

    # Scheduling
    promised_at    = models.DateTimeField(null=True, blank=True)  # when customer was told
    checked_in_at  = models.DateTimeField(null=True, blank=True)
    completed_at   = models.DateTimeField(null=True, blank=True)
    paid_at        = models.DateTimeField(null=True, blank=True)

    # Financials (recomputed from line items)
    subtotal    = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    discount    = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tax_amount  = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tip_amount  = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total       = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    notes         = models.TextField(blank=True)
    internal_notes = models.TextField(blank=True)   # staff only, not shown to customer

    class Meta:
        db_table = "work_orders"
        ordering = ["priority", "created_at"]
        indexes  = [
            models.Index(fields=["tenant_id", "status"]),
            models.Index(fields=["tenant_id", "created_at"]),
        ]


class WorkOrderLineItem(models.Model):
    """A single service charge within a work order."""
    id          = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    work_order  = models.ForeignKey(WorkOrder, on_delete=models.CASCADE,
                                     related_name="line_items")
    service     = models.ForeignKey("services.Service", on_delete=models.PROTECT,
                                     null=True, blank=True)
    description = models.CharField(max_length=300)
    quantity    = models.DecimalField(max_digits=8, decimal_places=2, default=1)
    unit_price  = models.DecimalField(max_digits=8, decimal_places=2)
    total       = models.DecimalField(max_digits=10, decimal_places=2)

    sort_order  = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = "work_order_line_items"
        ordering = ["sort_order"]

    def save(self, *args, **kwargs):
        self.total = self.quantity * self.unit_price
        super().save(*args, **kwargs)


class WorkOrderStatusLog(models.Model):
    """Immutable audit trail of every status change."""
    id          = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    work_order  = models.ForeignKey(WorkOrder, on_delete=models.CASCADE,
                                     related_name="status_logs")
    from_status = models.CharField(max_length=20, blank=True)
    to_status   = models.CharField(max_length=20)
    changed_by  = models.ForeignKey("accounts.User", on_delete=models.SET_NULL, null=True)
    changed_at  = models.DateTimeField(auto_now_add=True)
    note        = models.TextField(blank=True)

    class Meta:
        db_table = "work_order_status_logs"
        ordering = ["changed_at"]

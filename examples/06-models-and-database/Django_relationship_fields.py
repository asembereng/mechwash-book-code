# vehicles/models.py
class Vehicle(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant_id = models.UUIDField(db_index=True)

    # ForeignKey = Many vehicles can belong to one customer
    # on_delete=CASCADE: if the customer is deleted, delete their vehicles too
    # related_name="vehicles": lets you do customer.vehicles.all()
    customer = models.ForeignKey(
        "customers.Customer",
        on_delete=models.CASCADE,
        related_name="vehicles",
    )

    # Vehicle data
    vin   = models.CharField(max_length=17, blank=True)
    year  = models.PositiveSmallIntegerField()
    make  = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    color = models.CharField(max_length=50, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.year} {self.make} {self.model}"


# work_orders/models.py
class WorkOrder(models.Model):
    STATUS_PENDING    = "pending"
    STATUS_CHECKED_IN = "checked_in"
    STATUS_IN_PROGRESS = "in_progress"
    STATUS_READY      = "ready"
    STATUS_PAID       = "paid"
    STATUS_CHOICES = [
        (STATUS_PENDING,    "Pending"),
        (STATUS_CHECKED_IN, "Checked In"),
        (STATUS_IN_PROGRESS,"In Progress"),
        (STATUS_READY,      "Ready for Pickup"),
        (STATUS_PAID,       "Paid"),
    ]

    id        = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant_id = models.UUIDField(db_index=True)

    # ForeignKey relationships
    customer  = models.ForeignKey("customers.Customer", on_delete=models.PROTECT,
                                  related_name="work_orders")
    vehicle   = models.ForeignKey("vehicles.Vehicle", on_delete=models.PROTECT,
                                  related_name="work_orders")
    booking   = models.OneToOneField("bookings.Booking", on_delete=models.SET_NULL,
                                     null=True, blank=True, related_name="work_order")
    assigned_to = models.ForeignKey("accounts.User", on_delete=models.SET_NULL,
                                    null=True, blank=True, related_name="assigned_work_orders")

    number    = models.CharField(max_length=20)     # e.g. WO-0042
    status    = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)

    subtotal  = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tip_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total     = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    notes     = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

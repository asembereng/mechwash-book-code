import uuid
from django.db import models

class Shop(models.Model):
    """A single business (tenant) using MechWash."""

    BUSINESS_TYPE_CAR_WASH    = "car_wash"
    BUSINESS_TYPE_DETAILING   = "detailing"
    BUSINESS_TYPE_MECHANIC    = "mechanic"
    BUSINESS_TYPE_MIXED       = "mixed"

    BUSINESS_TYPE_CHOICES = [
        (BUSINESS_TYPE_CAR_WASH,  "Car Wash"),
        (BUSINESS_TYPE_DETAILING, "Auto Detailing"),
        (BUSINESS_TYPE_MECHANIC,  "Auto Repair / Mechanic"),
        (BUSINESS_TYPE_MIXED,     "Mixed Services"),
    ]

    id   = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    slug = models.SlugField(unique=True, max_length=63)  # subdomain: slug.mechwash.app

    # Business info
    name            = models.CharField(max_length=200)
    business_type   = models.CharField(max_length=20, choices=BUSINESS_TYPE_CHOICES)
    phone           = models.CharField(max_length=20)
    email           = models.EmailField()
    website         = models.URLField(blank=True)
    logo_url        = models.URLField(blank=True)

    # Location
    address_line1   = models.CharField(max_length=200)
    address_line2   = models.CharField(max_length=200, blank=True)
    city            = models.CharField(max_length=100)
    state_province  = models.CharField(max_length=100)
    postal_code     = models.CharField(max_length=20)
    country         = models.CharField(max_length=2, default="CA")  # ISO 3166-1 alpha-2
    timezone        = models.CharField(max_length=50, default="America/Toronto")

    # Branding
    primary_color   = models.CharField(max_length=7, default="#1e40af")  # hex

    # Financial
    currency        = models.CharField(max_length=3, default="CAD")
    tax_name        = models.CharField(max_length=50, blank=True)  # e.g. "HST"
    tax_rate        = models.DecimalField(max_digits=5, decimal_places=4, default=0)
    tax_number      = models.CharField(max_length=50, blank=True)

    # Operations
    default_language = models.CharField(max_length=5, default="en")
    max_concurrent_bays = models.PositiveSmallIntegerField(default=1)
    accepts_online_booking = models.BooleanField(default=True)
    requires_deposit = models.BooleanField(default=False)
    deposit_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)

    # Status
    is_active      = models.BooleanField(default=True)
    onboarded_at   = models.DateTimeField(null=True, blank=True)

    # Audit
    created_at     = models.DateTimeField(auto_now_add=True)
    updated_at     = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "shops"

    def __str__(self) -> str:
        return self.name

    @property
    def subdomain_url(self) -> str:
        return f"https://{self.slug}.mechwash.app"

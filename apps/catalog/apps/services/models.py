import uuid
from django.db import models
from apps.core.models import BaseModel

class ServiceCategory(BaseModel):
    """Groups services into menu sections (e.g., Exterior, Interior, Engine)."""

    name    = models.CharField(max_length=100)
    name_es = models.CharField(max_length=100, blank=True)  # Spanish translation
    icon    = models.CharField(max_length=50, blank=True)   # icon name / emoji
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_active  = models.BooleanField(default=True)

    class Meta:
        db_table  = "service_categories"
        ordering  = ["sort_order", "name"]

    def __str__(self) -> str:
        return self.name


class Service(BaseModel):
    """A single service offered by a shop (e.g., Full Detail, Oil Change)."""

    category = models.ForeignKey(ServiceCategory, on_delete=models.PROTECT,
                                  related_name="services")

    name          = models.CharField(max_length=200)
    name_es       = models.CharField(max_length=200, blank=True)
    description   = models.TextField(blank=True)
    description_es = models.TextField(blank=True)

    # Pricing
    base_price = models.DecimalField(max_digits=8, decimal_places=2)
    # Vehicle-specific pricing can override base_price (see ServiceVehiclePrice)

    # Scheduling
    duration_minutes = models.PositiveSmallIntegerField(default=60)
    # How much time to block after this service (cleaning bay, etc.)
    buffer_minutes   = models.PositiveSmallIntegerField(default=10)

    # Flags
    is_active        = models.BooleanField(default=True)
    is_online_bookable = models.BooleanField(default=True)  # show on public booking page
    requires_deposit   = models.BooleanField(default=False)

    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = "services"
        ordering = ["category__sort_order", "sort_order", "name"]

    def __str__(self) -> str:
        return f"{self.name} ({self.category.name})"

    def price_for_vehicle(self, vehicle_type: str | None = None) -> "Decimal":
        """Return the price for a given vehicle type, falling back to base_price."""
        if vehicle_type:
            override = self.vehicle_prices.filter(
                vehicle_type=vehicle_type
            ).first()
            if override:
                return override.price
        return self.base_price


class ServiceVehiclePrice(BaseModel):
    """
    Vehicle-type-specific price overrides.
    Example: Full Detail costs $149 for a sedan, $199 for a SUV, $249 for a truck.
    """
    VEHICLE_TYPE_SEDAN  = "sedan"
    VEHICLE_TYPE_SUV    = "suv"
    VEHICLE_TYPE_TRUCK  = "truck"
    VEHICLE_TYPE_VAN    = "van"
    VEHICLE_TYPE_COUPE  = "coupe"
    VEHICLE_TYPE_CHOICES = [
        (VEHICLE_TYPE_SEDAN,  "Sedan"),
        (VEHICLE_TYPE_SUV,    "SUV / Crossover"),
        (VEHICLE_TYPE_TRUCK,  "Truck / Pickup"),
        (VEHICLE_TYPE_VAN,    "Van / Minivan"),
        (VEHICLE_TYPE_COUPE,  "Coupe / Sports Car"),
    ]

    service      = models.ForeignKey(Service, on_delete=models.CASCADE,
                                      related_name="vehicle_prices")
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPE_CHOICES)
    price        = models.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        db_table = "service_vehicle_prices"
        unique_together = [("service", "vehicle_type")]

    def __str__(self) -> str:
        return f"{self.service.name} | {self.vehicle_type}: ${self.price}"


class Package(BaseModel):
    """
    A bundle of services sold together at a combined price.
    Example: 'Spring Special' = Full Detail + Wax + Interior Clean for $249.
    """
    name          = models.CharField(max_length=200)
    name_es       = models.CharField(max_length=200, blank=True)
    description   = models.TextField(blank=True)
    price         = models.DecimalField(max_digits=8, decimal_places=2)
    duration_minutes = models.PositiveSmallIntegerField()
    is_active     = models.BooleanField(default=True)
    is_online_bookable = models.BooleanField(default=True)
    sort_order    = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = "packages"


class PackageItem(models.Model):
    """A service included in a package."""
    package = models.ForeignKey(Package, on_delete=models.CASCADE, related_name="items")
    service = models.ForeignKey(Service, on_delete=models.PROTECT)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = "package_items"
        ordering = ["sort_order"]

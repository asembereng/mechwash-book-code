class Vehicle:
    """Represents a vehicle owned by a customer."""

    # Class variable (shared by all instances)
    max_photos_per_job = 20

    def __init__(self, vin: str, make: str, model: str, year: int):
        # Instance variables (unique to each instance)
        self.vin = vin
        self.make = make
        self.model = model
        self.year = year
        self._photos: list[str] = []   # underscore = "private by convention"

    def __str__(self) -> str:
        """Human-readable representation."""
        return f"{self.year} {self.make} {self.model}"

    def __repr__(self) -> str:
        """Developer-facing representation (for debugging)."""
        return f"Vehicle(vin={self.vin!r}, year={self.year})"

    @property
    def display_name(self) -> str:
        """Computed property — no parentheses needed when accessing."""
        return f"{self.year} {self.make} {self.model}"

    @classmethod
    def from_vin(cls, vin: str) -> "Vehicle":
        """Alternative constructor — creates a Vehicle by decoding the VIN."""
        # cls is the class itself (not an instance)
        data = decode_vin(vin)  # hypothetical API call
        return cls(vin=vin, make=data["make"], model=data["model"],
                   year=data["year"])

    @staticmethod
    def is_valid_vin(vin: str) -> bool:
        """Utility method — no access to self or cls."""
        return len(vin) == 17 and vin.isalnum()


# Inheritance
class ElectricVehicle(Vehicle):
    def __init__(self, vin: str, make: str, model: str, year: int,
                 range_km: int):
        super().__init__(vin, make, model, year)   # call parent __init__
        self.range_km = range_km

    def __str__(self) -> str:
        return f"{super().__str__()} (EV, {self.range_km}km range)"

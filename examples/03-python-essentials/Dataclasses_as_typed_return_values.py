from dataclasses import dataclass, field
from decimal import Decimal
from datetime import datetime

@dataclass
class BookingAvailabilityResult:
    """Return type from the availability checking service."""
    is_available: bool
    available_slots: list[datetime] = field(default_factory=list)
    reason: str = ""

    def __post_init__(self):
        """Validate after initialisation."""
        if not self.is_available and not self.reason:
            raise ValueError("Must provide a reason when not available")


@dataclass(frozen=True)   # frozen = immutable; good for values that shouldn't change
class Money:
    amount: Decimal
    currency: str = "USD"

    def __add__(self, other: "Money") -> "Money":
        if self.currency != other.currency:
            raise ValueError("Cannot add different currencies")
        return Money(self.amount + other.amount, self.currency)

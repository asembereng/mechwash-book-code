from uuid import UUID
from decimal import Decimal
from datetime import datetime, date
from typing import Optional

# Basic type hints
def calculate_invoice_total(
    subtotal: Decimal,
    tax_rate: Decimal,
    tip: Decimal = Decimal("0"),
) -> Decimal:
    tax = subtotal * tax_rate
    return subtotal + tax + tip

# Optional fields (can be None)
def find_customer(phone: str) -> Optional["Customer"]:
    try:
        return Customer.objects.get(phone_normalized=phone)
    except Customer.DoesNotExist:
        return None

# Lists and dicts
def get_available_slots(
    shop_id: UUID,
    date: date,
    service_ids: list[UUID],
) -> list[dict[str, str]]:
    ...

# Django model typing pattern
from django.db import models

class WorkOrder(models.Model):
    tenant_id: UUID    # type annotation helps IDE autocomplete
    status: str
    ...

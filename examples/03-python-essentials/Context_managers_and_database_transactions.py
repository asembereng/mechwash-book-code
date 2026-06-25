from django.db import transaction

# Database operations inside this block are atomic:
# either ALL succeed, or ALL are rolled back on exception.
with transaction.atomic():
    booking = Booking.objects.create(
        tenant_id=shop.id,
        customer=customer,
        vehicle=vehicle,
    )
    work_order = WorkOrder.objects.create(
        tenant_id=shop.id,
        booking=booking,
    )
    # If WorkOrder.create() fails, the Booking is also rolled back.
    # No orphaned records.

# You can also write your own context managers:
from contextlib import contextmanager

@contextmanager
def tenant_context(shop_id: str):
    """Temporarily sets the active tenant for database queries."""
    from core.middleware import _current_tenant
    token = _current_tenant.set(shop_id)
    try:
        yield
    finally:
        _current_tenant.reset(token)

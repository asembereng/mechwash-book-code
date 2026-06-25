from django.db import models
from apps.core.models import BaseModel

class StripeAccount(BaseModel):
    """Tracks the Stripe Connect account for each shop."""

    ONBOARD_STATUS_PENDING    = "pending"
    ONBOARD_STATUS_RESTRICTED = "restricted"
    ONBOARD_STATUS_COMPLETE   = "complete"

    shop = models.OneToOneField("tenants.Shop", on_delete=models.CASCADE,
                                 related_name="stripe_account")

    stripe_account_id     = models.CharField(max_length=100, unique=True)
    onboarding_status     = models.CharField(max_length=20,
                                              default=ONBOARD_STATUS_PENDING)
    charges_enabled       = models.BooleanField(default=False)
    payouts_enabled       = models.BooleanField(default=False)
    details_submitted     = models.BooleanField(default=False)

    class Meta:
        db_table = "stripe_accounts"

    def is_ready(self) -> bool:
        return self.charges_enabled and self.details_submitted


class Payment(BaseModel):
    """A payment record for a work order."""

    STATUS_PENDING   = "pending"
    STATUS_SUCCEEDED = "succeeded"
    STATUS_FAILED    = "failed"
    STATUS_REFUNDED  = "refunded"

    work_order     = models.ForeignKey("work_orders.WorkOrder", on_delete=models.PROTECT,
                                        related_name="payments")
    stripe_pi_id   = models.CharField(max_length=100, unique=True)  # PaymentIntent ID
    amount_cents   = models.PositiveIntegerField()    # e.g., 14900 = $149.00
    fee_cents      = models.PositiveIntegerField(default=0)  # platform fee
    currency       = models.CharField(max_length=3, default="cad")
    status         = models.CharField(max_length=20, default=STATUS_PENDING)

    method         = models.CharField(max_length=50, blank=True)  # card, cash, etc.
    tip_cents      = models.PositiveIntegerField(default=0)
    receipt_url    = models.URLField(blank=True)

    class Meta:
        db_table = "payments"

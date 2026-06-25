class Subscription(models.Model):
    TIER_FREE     = "free"
    TIER_PRO      = "pro"
    TIER_BUSINESS = "business"
    TIER_CHOICES  = [
        (TIER_FREE,     "Free"),
        (TIER_PRO,      "Pro ($49/mo)"),
        (TIER_BUSINESS, "Business ($99/mo)"),
    ]

    STATUS_ACTIVE   = "active"
    STATUS_PAST_DUE = "past_due"
    STATUS_CANCELED = "canceled"

    shop            = models.OneToOneField(Shop, on_delete=models.CASCADE,
                                          related_name="subscription")
    tier            = models.CharField(max_length=20, choices=TIER_CHOICES,
                                       default=TIER_FREE)
    status          = models.CharField(max_length=20, default=STATUS_ACTIVE)

    monthly_job_limit = models.PositiveIntegerField(default=30)  # 30 on Free

    # Stripe billing
    stripe_customer_id      = models.CharField(max_length=100, blank=True)
    stripe_subscription_id  = models.CharField(max_length=100, blank=True)

    trial_ends_at   = models.DateTimeField(null=True, blank=True)
    current_period_ends_at = models.DateTimeField(null=True, blank=True)
    canceled_at     = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "subscriptions"

    @property
    def is_active(self) -> bool:
        return self.status in (self.STATUS_ACTIVE,)

    @property
    def can_create_job(self) -> bool:
        """Check if the shop is under its monthly job limit."""
        if self.tier != self.TIER_FREE:
            return True   # Pro and Business have no limit
        from django.utils import timezone
        now = timezone.now()
        # Count jobs this calendar month
        from work_orders.models import WorkOrder
        job_count = WorkOrder.objects.filter(
            tenant_id=self.shop_id,
            created_at__year=now.year,
            created_at__month=now.month,
        ).count()
        return job_count < self.monthly_job_limit

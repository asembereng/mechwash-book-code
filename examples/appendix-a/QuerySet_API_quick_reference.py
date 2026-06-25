from apps.work_orders.models import WorkOrder

# ── Retrieving objects ────────────────────────────────────────────────────────
WorkOrder.objects.all()                          # All records
WorkOrder.objects.filter(status="pending")       # Filter by field
WorkOrder.objects.exclude(status="cancelled")    # Exclude matching
WorkOrder.objects.get(id=some_uuid)              # Single record (raises if not found)
WorkOrder.objects.get_or_create(number="WO-001", defaults={"status": "pending"})
WorkOrder.objects.first()                        # First (or None)
WorkOrder.objects.last()                         # Last (or None)
WorkOrder.objects.count()                        # COUNT(*)

# ── Ordering ──────────────────────────────────────────────────────────────────
WorkOrder.objects.order_by("created_at")         # Ascending
WorkOrder.objects.order_by("-created_at")        # Descending
WorkOrder.objects.order_by("status", "-priority")

# ── Slicing (LIMIT / OFFSET) ──────────────────────────────────────────────────
WorkOrder.objects.all()[:10]                     # LIMIT 10
WorkOrder.objects.all()[10:20]                   # OFFSET 10 LIMIT 10

# ── Field lookups ─────────────────────────────────────────────────────────────
WorkOrder.objects.filter(number__startswith="WO-")
WorkOrder.objects.filter(created_at__date=today)
WorkOrder.objects.filter(total__gte=100)         # >= 100
WorkOrder.objects.filter(total__lt=50)           # < 50
WorkOrder.objects.filter(notes__icontains="oil") # case-insensitive contains
WorkOrder.objects.filter(vehicle__make="Honda")  # Span relationship

# ── Q objects (complex conditions) ────────────────────────────────────────────
from django.db.models import Q
WorkOrder.objects.filter(
    Q(status="pending") | Q(status="checked_in")
)
WorkOrder.objects.filter(
    Q(status="ready") & ~Q(customer__sms_opt_out=True)
)

# ── Aggregations ──────────────────────────────────────────────────────────────
from django.db.models import Sum, Avg, Count, Max, Min
WorkOrder.objects.aggregate(total=Sum("total"), count=Count("id"))
WorkOrder.objects.values("status").annotate(count=Count("id")).order_by("status")

# ── Related data (avoids N+1 queries) ─────────────────────────────────────────
WorkOrder.objects.select_related("customer", "vehicle", "assigned_to")
WorkOrder.objects.prefetch_related("line_items", "status_logs")

# ── Updating ──────────────────────────────────────────────────────────────────
WorkOrder.objects.filter(status="pending").update(priority=1)

# ── F expressions (atomic update without round-trip) ─────────────────────────
from django.db.models import F
Customer.objects.filter(pk=pk).update(total_visits=F("total_visits") + 1)

# ── Deleting ──────────────────────────────────────────────────────────────────
WorkOrder.objects.filter(status="cancelled", created_at__year=2020).delete()

# ── Existence check ───────────────────────────────────────────────────────────
WorkOrder.objects.filter(customer=customer).exists()

from customers.models import Customer
from work_orders.models import WorkOrder
from datetime import date

# SELECT * FROM customers WHERE tenant_id = 'uuid' AND deleted_at IS NULL
customers = Customer.objects.filter(tenant_id=shop_id, deleted_at__isnull=True)

# Get a single object (raises DoesNotExist if not found, MultipleObjectsReturned if >1)
customer = Customer.objects.get(pk=customer_id, tenant_id=shop_id)

# get_or_create returns (object, created_boolean)
customer, created = Customer.objects.get_or_create(
    tenant_id=shop_id,
    phone=phone,
    defaults={"first_name": first_name}
)

# Update a single field efficiently (doesn't load the model into Python)
WorkOrder.objects.filter(pk=wo_id).update(status="ready", updated_at=now())

# Ordering and slicing (LIMIT/OFFSET in SQL)
recent_orders = WorkOrder.objects.filter(
    tenant_id=shop_id
).order_by("-created_at")[:10]   # latest 10

# Filtering with field lookups
# __ (double underscore) separates field name from lookup type
Customer.objects.filter(phone__startswith="+1")   # phone LIKE '+1%'
Customer.objects.filter(first_name__icontains="john")   # case-insensitive LIKE
Customer.objects.filter(created_at__date=date.today())  # date part only
Customer.objects.filter(no_show_count__gte=2)    # >= 2

# Exclude (NOT)
active_customers = Customer.objects.exclude(deleted_at__isnull=False)

# Q objects for complex OR/AND queries
from django.db.models import Q

# Find customers named "John" OR whose phone starts with "+1416"
Customer.objects.filter(
    Q(first_name="John") | Q(phone__startswith="+1416")
)

# Aggregations (GROUP BY equivalents)
from django.db.models import Count, Sum, Avg

WorkOrder.objects.filter(tenant_id=shop_id, status="paid").aggregate(
    total_revenue=Sum("total"),
    job_count=Count("id"),
    avg_order_value=Avg("total"),
)
# Returns: {"total_revenue": Decimal("12450.00"), "job_count": 45, ...}

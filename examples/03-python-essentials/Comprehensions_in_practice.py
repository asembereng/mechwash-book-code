# List comprehension — transform each item
work_orders = WorkOrder.objects.filter(tenant_id=shop_id, status="pending")
order_numbers = [wo.number for wo in work_orders]

# Dict comprehension — build a lookup map
# (useful for batch-resolving related objects without N+1 queries)
customer_map = {c.id: c for c in customers}

# Conditional comprehension
completed_orders = [wo for wo in work_orders if wo.status == "paid"]

# Generator expression — like list comprehension but lazy (good for large datasets)
total_revenue = sum(wo.actual_total for wo in work_orders)

# Nested comprehension (use sparingly; can hurt readability)
all_line_items = [item for wo in work_orders for item in wo.line_items.all()]

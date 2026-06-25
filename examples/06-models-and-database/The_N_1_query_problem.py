# BAD: N+1 queries (1 for the list + 1 per booking to load customer)
bookings = Booking.objects.filter(tenant_id=shop_id)   # 1 query
for booking in bookings:
    print(booking.customer.display_name)  # 1 query PER BOOKING (N queries!)
# If you have 50 bookings: 51 database queries!

# GOOD: select_related for ForeignKey (SQL JOIN)
bookings = Booking.objects.filter(tenant_id=shop_id).select_related("customer", "vehicle")
for booking in bookings:
    print(booking.customer.display_name)   # No extra query — already fetched!
# Result: 1 database query

# GOOD: prefetch_related for ManyToMany or reverse FK
work_orders = WorkOrder.objects.filter(
    tenant_id=shop_id
).prefetch_related("line_items", "photos")
# Result: 3 queries total (1 for orders, 1 for all line_items, 1 for all photos)

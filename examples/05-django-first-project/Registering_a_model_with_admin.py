# bookings/admin.py
from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ["id", "customer", "service", "scheduled_at", "status"]
    list_filter  = ["status", "scheduled_at"]
    search_fields = ["customer__phone", "customer__first_name"]
    date_hierarchy = "scheduled_at"
    ordering = ["-scheduled_at"]

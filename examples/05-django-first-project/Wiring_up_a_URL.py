# bookings/urls.py (create this file)
from django.urls import path
from . import views

app_name = "bookings"   # namespace — lets you use {% url 'bookings:list' %} in templates

urlpatterns = [
    path("", views.booking_list, name="list"),
    path("<uuid:pk>/", views.booking_detail, name="detail"),
]

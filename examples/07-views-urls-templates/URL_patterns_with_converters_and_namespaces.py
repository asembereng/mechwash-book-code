# work_orders/urls.py
from django.urls import path, re_path
from . import views, htmx_views

app_name = "work_orders"

urlpatterns = [
    # Simple path
    path("", views.work_order_list, name="list"),

    # UUID path converter (<uuid:pk>)
    path("<uuid:pk>/", views.work_order_detail, name="detail"),

    # Nested resource
    path("<uuid:pk>/update-status/", views.update_status, name="update-status"),
    path("<uuid:pk>/assign/", views.assign_technician, name="assign"),

    # HTMX partial endpoints
    path("<uuid:pk>/status-badge/", htmx_views.status_badge, name="status-badge"),
    path("<uuid:pk>/line-items/", htmx_views.line_items, name="line-items"),

    # Regex for unusual patterns (use sparingly)
    # re_path(r"^legacy/(?P<id>\d+)/$", views.legacy_detail, name="legacy"),
]

from django.urls import path
from . import consumers

websocket_urlpatterns = [
    # Customer-facing tracker: no auth required
    path("ws/tracker/<str:confirmation_number>/", consumers.VehicleTrackerConsumer.as_asgi()),
    # Staff Kanban real-time updates
    path("ws/kanban/", consumers.KanbanConsumer.as_asgi()),
]

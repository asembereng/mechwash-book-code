# work_orders/consumers.py
from channels.generic.websocket import AsyncJsonWebsocketConsumer
from channels.db import database_sync_to_async

class VehicleTrackerConsumer(AsyncJsonWebsocketConsumer):
    """
    WebSocket consumer for the public vehicle tracker page.
    Customers connect with their confirmation number.
    """

    async def connect(self):
        self.confirmation_number = self.scope["url_route"]["kwargs"]["confirmation_number"]

        # Validate the booking exists
        booking = await self._get_booking(self.confirmation_number)
        if not booking:
            await self.close(code=4004)
            return

        # Join the channel group for this work order
        work_order_id = booking.get("work_order_id")
        self.group_name = f"work_order_{work_order_id}"

        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

        # Send current status immediately on connect
        status = booking.get("status", "pending")
        await self.send_json({"type": "status", "status": status})

    async def disconnect(self, close_code):
        if hasattr(self, "group_name"):
            await self.channel_layer.group_discard(self.group_name, self.channel_name)

    # Handle messages sent TO the channel group (from other parts of the app)
    async def status_update(self, event):
        """Called when a status change is broadcast to the channel group."""
        await self.send_json({
            "type":   "status",
            "status": event["status"],
            "message": event.get("message", ""),
        })

    @database_sync_to_async
    def _get_booking(self, confirmation_number: str) -> dict | None:
        from bookings.models import Booking
        try:
            booking = Booking.objects.select_related("work_order").get(
                confirmation_number=confirmation_number
            )
            return {
                "work_order_id": str(booking.work_order_id),
                "status": booking.work_order.status if booking.work_order_id else None,
            }
        except Booking.DoesNotExist:
            return None

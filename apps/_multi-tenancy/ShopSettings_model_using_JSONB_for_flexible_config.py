class ShopSettings(models.Model):
    """
    Flexible settings stored in JSONB. Avoids dozens of extra columns
    on the shops table for settings that are rarely queried.
    """

    shop = models.OneToOneField(Shop, on_delete=models.CASCADE,
                                related_name="settings", primary_key=True)

    # Business hours: {"mon": {"open": "08:00", "close": "18:00"}, "sun": null, ...}
    business_hours = models.JSONField(default=dict)

    # Booking settings
    booking_settings = models.JSONField(default=dict)
    # {
    #   "slot_duration_minutes": 30,
    #   "buffer_minutes": 10,
    #   "advance_booking_days": 30,
    #   "cancellation_hours": 24
    # }

    # Notification settings
    notification_settings = models.JSONField(default=dict)
    # {
    #   "sms_reminders": true,
    #   "reminder_hours_before": 24,
    #   "send_receipt_sms": true
    # }

    class Meta:
        db_table = "shop_settings"

    def get_slot_duration(self) -> int:
        return self.booking_settings.get("slot_duration_minutes", 30)

    def get_buffer_minutes(self) -> int:
        return self.booking_settings.get("buffer_minutes", 10)

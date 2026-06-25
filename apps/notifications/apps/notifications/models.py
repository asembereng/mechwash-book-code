from django.db import models
from apps.core.models import BaseModel

class NotificationTemplate(BaseModel):
    """Bilingual SMS/notification templates."""

    TYPE_APPOINTMENT_REMINDER = "appointment_reminder"
    TYPE_VEHICLE_READY        = "vehicle_ready"
    TYPE_PAYMENT_LINK         = "payment_link"
    TYPE_MAGIC_LINK           = "magic_link"
    TYPE_CHOICES = [
        (TYPE_APPOINTMENT_REMINDER, "Appointment Reminder"),
        (TYPE_VEHICLE_READY,        "Vehicle Ready"),
        (TYPE_PAYMENT_LINK,         "Payment Link"),
        (TYPE_MAGIC_LINK,           "Magic Link"),
    ]

    type     = models.CharField(max_length=50, choices=TYPE_CHOICES)
    body_en  = models.TextField()   # English template (uses {variable} syntax)
    body_es  = models.TextField()   # Spanish template

    class Meta:
        db_table = "notification_templates"
        unique_together = [("tenant_id", "type")]

    def render(self, language: str, **context) -> str:
        """Render the template for the given language."""
        body = self.body_es if language == "es" else self.body_en
        return body.format(**context)


class SmsConversation(BaseModel):
    """A two-way SMS conversation thread between shop and customer."""

    customer  = models.ForeignKey("customers.Customer", on_delete=models.CASCADE,
                                   related_name="sms_conversations")
    shop_phone = models.CharField(max_length=20)    # Twilio number
    customer_phone = models.CharField(max_length=20)  # E.164
    last_message_at = models.DateTimeField(auto_now=True)
    is_resolved = models.BooleanField(default=False)

    class Meta:
        db_table = "sms_conversations"


class SmsMessage(models.Model):
    """A single SMS message within a conversation."""

    id           = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    conversation = models.ForeignKey(SmsConversation, on_delete=models.CASCADE,
                                      related_name="messages")
    direction    = models.CharField(max_length=10,
                                    choices=[("inbound", "Inbound"), ("outbound", "Outbound")])
    body         = models.TextField()
    twilio_sid   = models.CharField(max_length=50, blank=True)  # Twilio message SID
    sent_at      = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table  = "sms_messages"
        ordering  = ["sent_at"]

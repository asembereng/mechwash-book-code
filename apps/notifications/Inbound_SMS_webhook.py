# apps/notifications/views.py
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from twilio.twiml.messaging_response import MessagingResponse
import logging

logger = logging.getLogger(__name__)

@csrf_exempt
@require_POST
def sms_inbound_webhook(request):
    """
    Twilio sends inbound SMS messages to this endpoint.
    Configured in the Twilio Console: Phone Number -> Messaging -> Webhook URL.
    """
    from_phone = request.POST.get("From", "")
    to_phone   = request.POST.get("To", "")
    body       = request.POST.get("Body", "").strip()

    logger.info(f"Inbound SMS from {from_phone}: {body[:50]}")

    # Handle opt-out keywords (legally required)
    if body.upper() in ("STOP", "UNSUBSCRIBE", "CANCEL", "END", "QUIT"):
        from customers.models import Customer
        Customer.objects.filter(phone_normalized=from_phone).update(sms_opt_out=True)
        resp = MessagingResponse()
        resp.message("You have been unsubscribed. Reply START to re-subscribe.")
        return HttpResponse(str(resp), content_type="text/xml")

    # Log the message and notify staff via WebSocket (Chapter 20)
    from .tasks import process_inbound_sms
    process_inbound_sms.delay(from_phone, to_phone, body)

    # Twilio expects TwiML response; empty response = no auto-reply
    return HttpResponse("<Response></Response>", content_type="text/xml")

# apps/payments/views.py
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import json

@csrf_exempt   # Stripe cannot send a Django CSRF token
@require_POST
def stripe_webhook(request):
    """Receive and process Stripe webhook events."""
    payload   = request.body
    sig_header = request.META.get("HTTP_STRIPE_SIGNATURE", "")

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError:
        return HttpResponse("Invalid payload", status=400)
    except stripe.error.SignatureVerificationError:
        return HttpResponse("Invalid signature", status=400)

    # Route to the appropriate handler
    handlers = {
        "payment_intent.succeeded": handle_payment_succeeded,
        "payment_intent.payment_failed": handle_payment_failed,
        "account.updated": handle_account_updated,
    }

    handler = handlers.get(event["type"])
    if handler:
        handler(event["data"]["object"])

    return HttpResponse(status=200)


def handle_payment_succeeded(payment_intent: dict) -> None:
    """Mark the work order as paid."""
    from .tasks import process_payment_success
    process_payment_success.delay(payment_intent["id"])

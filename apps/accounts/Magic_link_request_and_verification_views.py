# apps/accounts/views.py

def request_magic_link(request):
    """Customer enters their phone; we send them an SMS link."""
    if request.method == "POST":
        phone = request.POST.get("phone", "")
        from core.utils import normalize_phone
        from customers.models import Customer
        from notifications.tasks import send_magic_link_sms

        try:
            phone_normalized = normalize_phone(phone)
        except ValueError:
            return render(request, "accounts/magic_link.html",
                {"error": "Invalid phone number."})

        shop = request.shop
        # Check this customer exists (don't reveal if they don't)
        customer = Customer.objects.filter(
            tenant_id=shop.id, phone_normalized=phone_normalized
        ).first()

        if customer:
            token = MagicLinkToken.create_for_phone(phone_normalized, shop.id)
            magic_url = request.build_absolute_uri(
                f"/auth/magic/{token.token}/"
            )
            send_magic_link_sms.delay(phone_normalized, magic_url, shop.id)

        # Always show success (don't leak whether the phone exists)
        return render(request, "accounts/magic_link_sent.html")

    return render(request, "accounts/magic_link.html")


def verify_magic_link(request, token: str):
    """Process the magic link; log the customer in."""
    try:
        link = MagicLinkToken.objects.get(token=token, tenant_id=request.shop.id)
    except MagicLinkToken.DoesNotExist:
        return render(request, "accounts/magic_link_invalid.html")

    if not link.is_valid:
        return render(request, "accounts/magic_link_expired.html")

    # Find the customer
    from customers.models import Customer
    customer = Customer.objects.filter(
        tenant_id=request.shop.id, phone_normalized=link.phone
    ).first()

    if not customer:
        return render(request, "accounts/magic_link_invalid.html")

    link.consume()

    # Log the customer into a minimal session (not a full User)
    # We use Django's session directly for customer portal access
    request.session["customer_id"] = str(customer.id)
    request.session["customer_tenant_id"] = str(customer.tenant_id)

    return redirect("customer_portal:dashboard")

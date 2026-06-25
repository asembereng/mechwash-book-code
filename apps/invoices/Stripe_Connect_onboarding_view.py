import stripe
from django.conf import settings
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from apps.accounts.permissions import role_required

stripe.api_key = settings.STRIPE_SECRET_KEY

@login_required
@role_required("owner")
def stripe_connect_onboard(request):
    """Redirect the shop owner to Stripe's onboarding flow."""
    shop = request.shop

    # Create or retrieve the Stripe account
    try:
        stripe_account = shop.stripe_account
        account_id = stripe_account.stripe_account_id
    except shop.__class__.stripe_account.RelatedObjectDoesNotExist:
        # First time: create the account
        account = stripe.Account.create(
            type="express",
            country=shop.country,
            email=shop.email,
            capabilities={
                "card_payments": {"requested": True},
                "transfers": {"requested": True},
            },
            business_type="individual",
        )
        stripe_account = StripeAccount.objects.create(
            tenant_id=shop.id,
            shop=shop,
            stripe_account_id=account.id,
        )
        account_id = account.id

    # Generate the onboarding link (expires in 1 hour)
    link = stripe.AccountLink.create(
        account=account_id,
        refresh_url=request.build_absolute_uri("/billing/stripe/refresh/"),
        return_url=request.build_absolute_uri("/billing/stripe/complete/"),
        type="account_onboarding",
    )
    return redirect(link.url)

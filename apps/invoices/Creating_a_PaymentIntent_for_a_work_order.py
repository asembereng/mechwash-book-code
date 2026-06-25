# apps/payments/services.py

class PaymentService:
    @staticmethod
    def create_payment_intent(work_order) -> dict:
        """
        Create a Stripe PaymentIntent for a work order.
        Returns the client_secret for the Stripe.js frontend.
        """
        shop = work_order.customer.shop
        try:
            connected_account = shop.stripe_account
        except Exception:
            raise ValueError("This shop has not completed Stripe setup.")

        if not connected_account.is_ready():
            raise ValueError("Stripe account is not ready to accept payments.")

        amount_cents = int(work_order.total * 100)
        fee_pct      = settings.STRIPE_PLATFORM_FEE_PCT
        fee_cents    = int(amount_cents * fee_pct / 100)

        intent = stripe.PaymentIntent.create(
            amount=amount_cents,
            currency=shop.currency.lower(),
            application_fee_amount=fee_cents,    # MechWash takes this
            stripe_account=connected_account.stripe_account_id,
            metadata={
                "work_order_id": str(work_order.id),
                "tenant_id":     str(work_order.tenant_id),
            },
        )

        # Store the PaymentIntent ID
        Payment.objects.get_or_create(
            work_order=work_order,
            stripe_pi_id=intent.id,
            defaults={
                "tenant_id":   work_order.tenant_id,
                "amount_cents": amount_cents,
                "fee_cents":    fee_cents,
                "currency":     shop.currency.lower(),
            },
        )

        return {"client_secret": intent.client_secret}

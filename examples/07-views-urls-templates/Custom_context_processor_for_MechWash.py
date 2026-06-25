# core/context_processors.py

def shop_context(request):
    """
    Add shop-related data to every template context.
    Only runs when the user is authenticated.
    """
    if not request.user.is_authenticated:
        return {}

    shop = getattr(request, "shop", None)
    if shop is None:
        return {}

    return {
        "shop": shop,
        "subscription": shop.subscription,
        "is_pro": shop.subscription.tier in ("pro", "business"),
        "is_business": shop.subscription.tier == "business",
    }

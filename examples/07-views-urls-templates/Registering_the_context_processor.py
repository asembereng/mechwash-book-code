# config/settings/base.py
TEMPLATES = [
    {
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                # Our custom processor:
                "core.context_processors.shop_context",
            ],
        },
    }
]

# Now in any template you can use {{ shop.name }}, {{ is_pro }}, etc.
# without passing them explicitly in every view.

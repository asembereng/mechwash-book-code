# config/settings/development.py
from .base import *   # noqa: F401,F403

DEBUG = True

INSTALLED_APPS += ["debug_toolbar"]

MIDDLEWARE = ["debug_toolbar.middleware.DebugToolbarMiddleware"] + MIDDLEWARE

INTERNAL_IPS = ["127.0.0.1"]

# Use console email backend in development (print emails to terminal)
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# Synchronous Celery in tests (no broker needed)
CELERY_TASK_ALWAYS_EAGER = False   # Set True in tests

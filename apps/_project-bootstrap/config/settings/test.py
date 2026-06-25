# config/settings/test.py
from .development import *   # noqa: F401,F403

# Use faster password hasher in tests
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]

# Run Celery tasks synchronously (no Redis needed in tests)
CELERY_TASK_ALWAYS_EAGER = True

# In-memory cache for tests
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
    }
}

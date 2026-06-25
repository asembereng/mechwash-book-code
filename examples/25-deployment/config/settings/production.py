from .base import *
from decouple import config

DEBUG = False

SECRET_KEY = config("SECRET_KEY")   # Long, random, from environment only

ALLOWED_HOSTS = config("ALLOWED_HOSTS", cast=lambda v: [s.strip() for s in v.split(",")])

# Security headers
SECURE_SSL_REDIRECT          = True
SECURE_HSTS_SECONDS          = 31536000   # 1 year
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD          = True
CSRF_COOKIE_SECURE           = True
SESSION_COOKIE_SECURE        = True
SESSION_COOKIE_HTTPONLY      = True
SECURE_CONTENT_TYPE_NOSNIFF  = True
SECURE_BROWSER_XSS_FILTER    = True
X_FRAME_OPTIONS              = "DENY"

# Static and media files
STATIC_ROOT = BASE_DIR / "staticfiles"
MEDIA_ROOT  = BASE_DIR / "mediafiles"

# Use persistent database connections
DATABASES["default"]["CONN_MAX_AGE"] = 60

# Logging to stdout (collected by Docker/system)
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "json": {
            "()":    "pythonjsonlogger.jsonlogger.JsonFormatter",
            "format": "%(asctime)s %(name)s %(levelname)s %(message)s",
        },
    },
    "handlers": {
        "console": {
            "class":     "logging.StreamHandler",
            "formatter": "json",
        },
    },
    "root": {
        "handlers": ["console"],
        "level":    "INFO",
    },
    "loggers": {
        "django.security": {"level": "WARNING"},
        "django.request":  {"level": "WARNING"},
    },
}

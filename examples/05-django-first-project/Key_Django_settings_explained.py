# config/settings.py

from pathlib import Path

# Base directory — useful for constructing absolute paths
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key secret in production!
# Django uses this for cryptographic signing (session cookies, CSRF tokens, etc.)
SECRET_KEY = "django-insecure-CHANGE-THIS-IN-PRODUCTION"

# SECURITY WARNING: never run DEBUG=True in production
# When DEBUG=True: detailed error pages, static file serving, no cache
# When DEBUG=False: generic 500 page, proper caching
DEBUG = True

# Which hosts are allowed to serve this application
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

# List of Django apps active in this project
# Order matters: earlier apps can override templates from later apps
INSTALLED_APPS = [
    "django.contrib.admin",        # admin interface
    "django.contrib.auth",         # authentication system
    "django.contrib.contenttypes", # content type framework
    "django.contrib.sessions",     # session framework
    "django.contrib.messages",     # flash messages
    "django.contrib.staticfiles",  # static file management
]

# List of middleware classes applied to every request/response
# Order matters: each middleware wraps the next
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",    # CSRF protection
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# Root URL configuration module
ROOT_URLCONF = "config.urls"

# Database configuration
# Django supports PostgreSQL, MySQL, SQLite, Oracle
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",     # for now; we'll switch to PostgreSQL
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Where to find templates
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],   # project-level templates directory
        "APP_DIRS": True,   # also look in each app's templates/ directory
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# Static files (CSS, JavaScript, images)
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"   # where collectstatic copies files

# Media files (user uploads)
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

# Default primary key type for models
# We'll override this with UUIDField per model
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

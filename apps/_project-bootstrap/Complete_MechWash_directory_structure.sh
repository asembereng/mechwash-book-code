mechwash/
  .env                         # local secrets (never commit)
  .env.example                 # template for env variables
  .pre-commit-config.yaml      # pre-commit hooks
  pyproject.toml               # Python dependencies and tool config
  Makefile                     # convenience commands
  Dockerfile                   # production image
  docker-compose.yml           # development services
  docker-compose.prod.yml      # production overrides

  config/                      # Django project configuration
    __init__.py
    asgi.py                    # ASGI entry point (Channels)
    wsgi.py                    # WSGI entry point (Gunicorn)
    urls.py                    # root URL configuration
    settings/
      __init__.py
      base.py                  # shared settings
      development.py           # local dev overrides
      production.py            # production overrides
      test.py                  # testing overrides

  apps/                        # all Django applications live here
    core/                      # shared utilities (BaseModel, middleware, etc.)
    accounts/                  # User model, auth, roles
    tenants/                   # Shop, ShopSettings, Subscription
    customers/                 # Customer, Vehicle
    services/                  # ServiceCategory, Service, Package
    bookings/                  # Booking, Bay, availability engine
    work_orders/               # WorkOrder, LineItem, StatusLog
    payments/                  # StripeAccount, PaymentIntent, Invoice
    notifications/             # SMS, push notifications, templates
    reports/                   # analytics, weekly summaries

  templates/                   # Django HTML templates
    base.html
    components/                # reusable template fragments
    accounts/
    bookings/
    customers/
    work_orders/
    ...

  static/                      # static files (CSS, JS, images)
    css/
    js/
    images/

  locale/                      # translations (i18n)
    en/LC_MESSAGES/django.po
    es/LC_MESSAGES/django.po

  media/                       # user-uploaded files (not in git)

  tests/                       # project-level test configuration
    conftest.py
    factories/                 # factory_boy factories

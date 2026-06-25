# config/settings/production.py
import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration
from sentry_sdk.integrations.celery import CeleryIntegration
from sentry_sdk.integrations.redis import RedisIntegration

SENTRY_DSN = config("SENTRY_DSN", default="")

if SENTRY_DSN:
    sentry_sdk.init(
        dsn=SENTRY_DSN,
        integrations=[
            DjangoIntegration(transaction_style="url"),
            CeleryIntegration(),
            RedisIntegration(),
        ],
        traces_sample_rate=0.1,     # 10% of requests for performance tracing
        profiles_sample_rate=0.01,  # 1% profiling (higher cost)
        send_default_pii=False,     # Don't send personally identifiable info
        environment=config("ENVIRONMENT", default="production"),
        release=config("GIT_SHA", default="unknown"),
    )

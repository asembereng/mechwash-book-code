# config/settings/base.py
CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels_redis.core.RedisChannelLayer",
        "CONFIG": {
            "hosts": [config("REDIS_URL", default="redis://localhost:6379")],
            "capacity": 1500,
            "expiry": 10,   # messages expire after 10 seconds
        },
    }
}

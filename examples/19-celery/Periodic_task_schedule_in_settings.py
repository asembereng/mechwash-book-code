# config/settings/base.py
from celery.schedules import crontab

CELERY_BEAT_SCHEDULE = {
    # Check for no-shows: run at 11 PM every day
    "detect-no-shows": {
        "task": "notifications.tasks.detect_no_shows",
        "schedule": crontab(hour=23, minute=0),
    },

    # Send 24-hour reminders: run every hour
    "send-24h-reminders": {
        "task": "notifications.tasks.send_reminder_batch",
        "schedule": crontab(minute=0),   # top of every hour
        "kwargs": {"hours_before": 24},
    },

    # Send 2-hour reminders: run every 15 minutes
    "send-2h-reminders": {
        "task": "notifications.tasks.send_reminder_batch",
        "schedule": 900,   # every 900 seconds = 15 minutes
        "kwargs": {"hours_before": 2},
    },

    # Send weekly revenue report to owners: Mondays at 8 AM UTC
    "weekly-report": {
        "task": "reports.tasks.send_weekly_report",
        "schedule": crontab(hour=8, minute=0, day_of_week=1),
    },
}

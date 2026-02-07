from celery import Celery
from app.config import settings

celery_app = Celery(
    "bulk_email",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

celery_app.conf.task_routes = {
    "app.api.bulk_email.tasks.*": {"queue": "email_send"}
}

# 👇 THIS IS CRITICAL
celery_app.autodiscover_tasks([
    "app.api.bulk_email",
])

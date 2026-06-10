"""Celery application factory."""
from celery import Celery
from app.core.config import settings

celery_app = Celery("ai_recruiter", broker=settings.REDIS_URL, backend=settings.REDIS_URL)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_routes={
        "app.workers.tasks.embed_resume": {"queue": "embeddings"},
        "app.workers.tasks.embed_job": {"queue": "embeddings"},
        "app.workers.tasks.send_outreach": {"queue": "outreach"},
    },
)

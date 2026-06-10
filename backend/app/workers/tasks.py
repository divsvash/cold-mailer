"""Async background tasks. Implement task bodies as services evolve."""
from app.workers.celery_app import celery_app


@celery_app.task(name="app.workers.tasks.embed_resume")
def embed_resume(resume_id: str) -> None:
    """Generate and store embedding for a resume."""
    raise NotImplementedError


@celery_app.task(name="app.workers.tasks.embed_job")
def embed_job(job_id: str) -> None:
    """Generate and store embedding for a job listing."""
    raise NotImplementedError


@celery_app.task(name="app.workers.tasks.send_outreach")
def send_outreach(message_id: str) -> None:
    """Send outreach message via configured channel."""
    raise NotImplementedError

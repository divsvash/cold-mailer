"""Import all ORM models so Alembic autogenerate picks them up."""
from app.models.user import User
from app.models.resume import Resume
from app.models.job import Job
from app.models.application import Application
from app.models.outreach import OutreachMessage

__all__ = ["User", "Resume", "Job", "Application", "OutreachMessage"]

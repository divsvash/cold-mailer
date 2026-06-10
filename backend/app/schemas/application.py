"""Application request/response schemas."""
import uuid
from app.models.application import ApplicationStatus
from app.schemas.common import BaseSchema, TimestampSchema, UUIDSchema


class ApplicationCreate(BaseSchema):
    job_id: uuid.UUID
    resume_id: uuid.UUID | None = None
    cover_letter: str | None = None


class ApplicationUpdate(BaseSchema):
    status: ApplicationStatus | None = None
    cover_letter: str | None = None
    notes: str | None = None


class ApplicationResponse(UUIDSchema, TimestampSchema):
    user_id: uuid.UUID
    job_id: uuid.UUID
    resume_id: uuid.UUID | None
    status: ApplicationStatus
    cover_letter: str | None
    match_score: float | None
    notes: str | None

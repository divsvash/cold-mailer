"""Outreach message request/response schemas."""
import uuid
from app.models.outreach import OutreachChannel, OutreachStatus
from app.schemas.common import BaseSchema, TimestampSchema, UUIDSchema


class OutreachCreate(BaseSchema):
    application_id: uuid.UUID
    channel: OutreachChannel
    subject: str | None = None
    body: str
    recipient_email: str | None = None


class OutreachUpdate(BaseSchema):
    status: OutreachStatus | None = None
    body: str | None = None


class OutreachResponse(UUIDSchema, TimestampSchema):
    application_id: uuid.UUID
    channel: OutreachChannel
    subject: str | None
    body: str
    status: OutreachStatus
    recipient_email: str | None

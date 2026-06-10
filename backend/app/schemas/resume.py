"""Resume request/response schemas."""
import uuid
from pydantic import Field

from app.schemas.common import BaseSchema, TimestampSchema, UUIDSchema


class ResumeCreate(BaseSchema):
    title: str
    raw_text: str


class ResumeUpdate(BaseSchema):
    title: str | None = None
    is_primary: bool | None = None


class ResumeResponse(UUIDSchema, TimestampSchema):
    user_id: uuid.UUID
    title: str
    is_primary: bool
    parsed_data: dict = Field(default_factory=dict)

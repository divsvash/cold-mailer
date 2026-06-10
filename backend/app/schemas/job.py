"""Job request/response schemas."""
from pydantic import HttpUrl

from app.schemas.common import BaseSchema, TimestampSchema, UUIDSchema


class JobCreate(BaseSchema):
    title: str
    company: str
    location: str | None = None
    description: str
    requirements: dict = {}
    salary_min: float | None = None
    salary_max: float | None = None
    source_url: str | None = None


class JobResponse(UUIDSchema, TimestampSchema):
    title: str
    company: str
    location: str | None
    description: str
    requirements: dict
    salary_min: float | None
    salary_max: float | None
    source_url: str | None


class JobMatchResponse(JobResponse):
    match_score: float

"""User request/response schemas."""
import uuid
from pydantic import EmailStr

from app.schemas.common import BaseSchema, TimestampSchema, UUIDSchema


class UserCreate(BaseSchema):
    email: EmailStr
    password: str
    full_name: str


class UserUpdate(BaseSchema):
    full_name: str | None = None


class UserResponse(UUIDSchema, TimestampSchema):
    email: str
    full_name: str
    is_active: bool
    is_verified: bool


class TokenResponse(BaseSchema):
    access_token: str
    token_type: str = "bearer"

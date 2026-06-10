"""Outreach message ORM model."""
import uuid
from enum import StrEnum

from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID

from app.db.base import Base, TimestampMixin, UUIDMixin


class OutreachChannel(StrEnum):
    EMAIL = "email"
    LINKEDIN = "linkedin"


class OutreachStatus(StrEnum):
    DRAFT = "draft"
    SENT = "sent"
    OPENED = "opened"
    REPLIED = "replied"


class OutreachMessage(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "outreach_messages"

    application_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("applications.id", ondelete="CASCADE"), nullable=False, index=True)
    channel: Mapped[OutreachChannel] = mapped_column(String(50), nullable=False)
    subject: Mapped[str | None] = mapped_column(String(255), nullable=True)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[OutreachStatus] = mapped_column(String(50), default=OutreachStatus.DRAFT, nullable=False)
    recipient_email: Mapped[str | None] = mapped_column(String(255), nullable=True)

    application: Mapped["Application"] = relationship(back_populates="outreach_messages")  # type: ignore[name-defined]

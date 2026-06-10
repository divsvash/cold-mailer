"""Outreach repository."""
import uuid
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.outreach import OutreachMessage
from app.repositories.base import BaseRepository


class OutreachRepository(BaseRepository[OutreachMessage]):
    model = OutreachMessage

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)

    async def list_by_application(self, application_id: uuid.UUID) -> list[OutreachMessage]:
        stmt = select(OutreachMessage).where(OutreachMessage.application_id == application_id)
        result = await self._session.execute(stmt)
        return list(result.scalars().all())

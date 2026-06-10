"""Application repository."""
import uuid
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.application import Application, ApplicationStatus
from app.repositories.base import BaseRepository


class ApplicationRepository(BaseRepository[Application]):
    model = Application

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)

    async def get_by_user_and_job(self, user_id: uuid.UUID, job_id: uuid.UUID) -> Application | None:
        stmt = select(Application).where(Application.user_id == user_id, Application.job_id == job_id)
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def list_by_status(self, user_id: uuid.UUID, status: ApplicationStatus) -> list[Application]:
        stmt = select(Application).where(Application.user_id == user_id, Application.status == status)
        result = await self._session.execute(stmt)
        return list(result.scalars().all())

"""Job repository."""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.job import Job
from app.repositories.base import BaseRepository


class JobRepository(BaseRepository[Job]):
    model = Job

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)

    async def find_similar(self, embedding: list[float], limit: int = 20) -> list[Job]:
        stmt = (
            select(Job)
            .order_by(Job.embedding.cosine_distance(embedding))
            .limit(limit)
        )
        result = await self._session.execute(stmt)
        return list(result.scalars().all())

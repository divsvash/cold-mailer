"""Resume repository."""
import uuid
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.resume import Resume
from app.repositories.base import BaseRepository


class ResumeRepository(BaseRepository[Resume]):
    model = Resume

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)

    async def get_primary(self, user_id: uuid.UUID) -> Resume | None:
        stmt = select(Resume).where(Resume.user_id == user_id, Resume.is_primary.is_(True))
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def find_similar(self, embedding: list[float], limit: int = 10) -> list[Resume]:
        """Vector similarity search using pgvector."""
        stmt = (
            select(Resume)
            .order_by(Resume.embedding.cosine_distance(embedding))
            .limit(limit)
        )
        result = await self._session.execute(stmt)
        return list(result.scalars().all())

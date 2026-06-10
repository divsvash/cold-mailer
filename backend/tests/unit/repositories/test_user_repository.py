"""User repository unit tests."""
import pytest
from sqlalchemy.ext.asyncio import AsyncSession


@pytest.mark.asyncio
async def test_get_by_email_returns_none_when_missing(db_session: AsyncSession) -> None:
    pass

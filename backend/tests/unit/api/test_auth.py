"""Auth endpoint unit tests."""
import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_register_returns_201(client: AsyncClient) -> None:
    # TODO: implement when auth service is ready
    pass


@pytest.mark.asyncio
async def test_login_returns_token(client: AsyncClient) -> None:
    pass

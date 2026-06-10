"""End-to-end integration test: register → upload resume → match jobs → apply."""
import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_full_application_flow(client: AsyncClient) -> None:
    # TODO: implement
    pass

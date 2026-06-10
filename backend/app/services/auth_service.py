"""Authentication service interface."""
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.user_repository import UserRepository
from app.schemas.user import TokenResponse, UserCreate


class AuthService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._users = UserRepository(session)

    async def register(self, payload: UserCreate) -> TokenResponse:
        """Create user and return token. Raises ConflictError if email exists."""
        raise NotImplementedError

    async def login(self, email: str, password: str) -> TokenResponse:
        """Verify credentials and return token. Raises UnauthorizedError on failure."""
        raise NotImplementedError

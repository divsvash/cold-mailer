"""Auth endpoints: register & login."""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_db
from app.schemas.user import TokenResponse, UserCreate

router = APIRouter()


@router.post("/register", response_model=TokenResponse, status_code=201)
async def register(payload: UserCreate, db: AsyncSession = Depends(get_db)) -> TokenResponse:
    raise NotImplementedError


@router.post("/login", response_model=TokenResponse)
async def login(db: AsyncSession = Depends(get_db)) -> TokenResponse:
    raise NotImplementedError

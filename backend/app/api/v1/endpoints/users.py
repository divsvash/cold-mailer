"""User profile endpoints."""
from fastapi import APIRouter, Depends
from app.core.dependencies import get_current_user_id
from app.schemas.user import UserResponse, UserUpdate

router = APIRouter()


@router.get("/me", response_model=UserResponse)
async def get_me(user_id: str = Depends(get_current_user_id)) -> UserResponse:
    raise NotImplementedError


@router.patch("/me", response_model=UserResponse)
async def update_me(payload: UserUpdate, user_id: str = Depends(get_current_user_id)) -> UserResponse:
    raise NotImplementedError

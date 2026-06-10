"""Application tracking endpoints."""
import uuid
from fastapi import APIRouter, Depends
from app.core.dependencies import get_current_user_id
from app.schemas.common import PaginatedResponse
from app.schemas.application import ApplicationCreate, ApplicationResponse, ApplicationUpdate

router = APIRouter()


@router.get("/", response_model=PaginatedResponse[ApplicationResponse])
async def list_applications(user_id: str = Depends(get_current_user_id)) -> PaginatedResponse[ApplicationResponse]:
    raise NotImplementedError


@router.post("/", response_model=ApplicationResponse, status_code=201)
async def create_application(payload: ApplicationCreate, user_id: str = Depends(get_current_user_id)) -> ApplicationResponse:
    raise NotImplementedError


@router.get("/{application_id}", response_model=ApplicationResponse)
async def get_application(application_id: uuid.UUID, user_id: str = Depends(get_current_user_id)) -> ApplicationResponse:
    raise NotImplementedError


@router.patch("/{application_id}", response_model=ApplicationResponse)
async def update_application(application_id: uuid.UUID, payload: ApplicationUpdate, user_id: str = Depends(get_current_user_id)) -> ApplicationResponse:
    raise NotImplementedError

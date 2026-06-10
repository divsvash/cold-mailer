"""Resume endpoints."""
import uuid
from fastapi import APIRouter, Depends
from app.core.dependencies import get_current_user_id
from app.schemas.common import PaginatedResponse
from app.schemas.resume import ResumeCreate, ResumeResponse, ResumeUpdate

router = APIRouter()


@router.get("/", response_model=PaginatedResponse[ResumeResponse])
async def list_resumes(user_id: str = Depends(get_current_user_id)) -> PaginatedResponse[ResumeResponse]:
    raise NotImplementedError


@router.post("/", response_model=ResumeResponse, status_code=201)
async def create_resume(payload: ResumeCreate, user_id: str = Depends(get_current_user_id)) -> ResumeResponse:
    raise NotImplementedError


@router.get("/{resume_id}", response_model=ResumeResponse)
async def get_resume(resume_id: uuid.UUID, user_id: str = Depends(get_current_user_id)) -> ResumeResponse:
    raise NotImplementedError


@router.patch("/{resume_id}", response_model=ResumeResponse)
async def update_resume(resume_id: uuid.UUID, payload: ResumeUpdate, user_id: str = Depends(get_current_user_id)) -> ResumeResponse:
    raise NotImplementedError


@router.delete("/{resume_id}", status_code=204)
async def delete_resume(resume_id: uuid.UUID, user_id: str = Depends(get_current_user_id)) -> None:
    raise NotImplementedError

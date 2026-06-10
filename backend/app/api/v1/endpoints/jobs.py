"""Job listing endpoints."""
import uuid
from fastapi import APIRouter, Depends
from app.core.dependencies import get_current_user_id
from app.schemas.common import PaginatedResponse
from app.schemas.job import JobCreate, JobMatchResponse, JobResponse

router = APIRouter()


@router.get("/", response_model=PaginatedResponse[JobResponse])
async def list_jobs(user_id: str = Depends(get_current_user_id)) -> PaginatedResponse[JobResponse]:
    raise NotImplementedError


@router.post("/", response_model=JobResponse, status_code=201)
async def create_job(payload: JobCreate, user_id: str = Depends(get_current_user_id)) -> JobResponse:
    raise NotImplementedError


@router.get("/match", response_model=list[JobMatchResponse])
async def match_jobs(user_id: str = Depends(get_current_user_id)) -> list[JobMatchResponse]:
    """Return jobs ranked by semantic match against user's primary resume."""
    raise NotImplementedError


@router.get("/{job_id}", response_model=JobResponse)
async def get_job(job_id: uuid.UUID) -> JobResponse:
    raise NotImplementedError

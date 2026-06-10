"""Outreach message endpoints."""
import uuid
from fastapi import APIRouter, Depends
from app.core.dependencies import get_current_user_id
from app.schemas.outreach import OutreachCreate, OutreachResponse, OutreachUpdate

router = APIRouter()


@router.post("/", response_model=OutreachResponse, status_code=201)
async def create_message(payload: OutreachCreate, user_id: str = Depends(get_current_user_id)) -> OutreachResponse:
    raise NotImplementedError


@router.post("/{message_id}/send", response_model=OutreachResponse)
async def send_message(message_id: uuid.UUID, user_id: str = Depends(get_current_user_id)) -> OutreachResponse:
    raise NotImplementedError


@router.patch("/{message_id}", response_model=OutreachResponse)
async def update_message(message_id: uuid.UUID, payload: OutreachUpdate, user_id: str = Depends(get_current_user_id)) -> OutreachResponse:
    raise NotImplementedError

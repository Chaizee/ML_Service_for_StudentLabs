from fastapi import APIRouter, Depends

from api.dependencies import get_service, get_settings
from common.schemas import HealthResponse, ReadyResponse
from config import Settings
from domain.service import GigaChatStructuredClient

router = APIRouter(tags=["health"])

@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok")


@router.get("/ready", response_model=ReadyResponse)
def ready(
    service: GigaChatStructuredClient = Depends(get_service),
    settings: Settings = Depends(get_settings),
) -> ReadyResponse:
    return ReadyResponse(
        ready=service.check_ready(),
        provider=settings.ml_provider,
    )
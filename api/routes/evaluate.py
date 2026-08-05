from fastapi import APIRouter, Depends

from api.dependencies import get_service
from common.schemas import EvaluateRequest, EvaluateResponse
from domain.service import GigaChatStructuredClient

router = APIRouter(tags=["evaluation"])

@router.post("evaluate", response_model=EvaluateResponse)
def evaluate(
    request: EvaluateRequest,
    service: GigaChatStructuredClient = Depends(get_service),
) -> EvaluateResponse:
    return service.evaluate(request.criteria, request.transcript)
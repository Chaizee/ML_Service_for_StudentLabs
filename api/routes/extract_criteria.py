from fastapi import APIRouter, Depends

from api.dependencies import get_service
from common.schemas import ExtractCriteriaRequest, ExtractCriteriaResponse
from domain.service import GigaChatStructuredClient

router = APIRouter(tags=["criteria"])

@router.post("/extract-criteria", response_model=ExtractCriteriaResponse)
def extract_criteria(
    request: ExtractCriteriaRequest,
    service: GigaChatStructuredClient = Depends(get_service),
) -> ExtractCriteriaResponse:
    return service.extract_criteria(request.markdown)
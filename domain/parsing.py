from collections.abc import Iterator
import json

from common.schemas import CriteriaBlock, CriterionScore, ExtractCriteriaResponse, EvaluateResponse
from errors import ModelResponseError

def iter_json_values(text: str) -> Iterator[object]:
    decoder = json.JSONDecoder()
    for index, character in enumerate(text):
        if character not in "[{":
            continue
        try:
            value, _ = decoder.raw_decode(text[index:])
        except json.JSONDecodeError:
            continue
        yield value


def _extract_first_json_object(text: str) -> object:
    for value in iter_json_values(text):
        if isinstance(value, dict):
            return value
    raise ModelResponseError("Model response does not contain a valid JSON object")


def parse_extracted_criteria(text: str) -> ExtractCriteriaResponse:
    raw = _extract_first_json_object(text)
    try:
        return ExtractCriteriaResponse.model_validate(raw)
    except Exception as exc:
        raise ModelResponseError(f"Invalid criteria payload: {exc}") from exc

def parse_evaluation(text: str, criteria: CriteriaBlock) -> EvaluateResponse:
    raw = _extract_first_json_object(text)
    try:
        payload = EvaluateResponse.model_validate(
            {
                "scores": raw["scores"],
                "total_score": sum(item["score"] for item in raw["scores"]),
            }
        )
    except Exception as exc:
        raise ModelResponseError(f"Invalid evaluation payload: {exc}") from exc
    
    criteria_by_id = {criterion.id: criterion for criterion in criteria.criterias}
    scored_ids = set()

    for score in payload.scores:
        criterion = criteria_by_id.get(score.id)
        if criterion is None:
            raise ModelResponseError(f"Unknown criterion id in model response: {score.id}")
        
        if score.score > criterion.max_score:
            raise ModelResponseError(
                f"Score {score.score} exceeds max_score={criterion.max_score} for criterion {score.id}"
            )
        
        allowed_scores = criterion.allowed_scores()
        if allowed_scores is not None and score.score not in allowed_scores:
            raise ModelResponseError(
                f"Score {score.score} is not allowed for criterion {score.id}; allowed={sorted(allowed_scores)}"
            )
        
        scored_ids.add(score.id)
    
    missing_ids = set(criteria_by_id) - scored_ids
    if missing_ids:
        raise ModelResponseError(f"Missing scores for criteria: {sorted(missing_ids)}")
    
    return payload
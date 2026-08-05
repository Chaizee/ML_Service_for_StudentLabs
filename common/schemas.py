from __future__ import annotations

from pydantic import BaseModel, Field, model_validator

class Scoring(BaseModel):
    subcriteria: str
    score: int = Field(ge=0)

class Criterion(BaseModel):
    id: int
    name: str
    max_score: int = Field(gt=0)
    scorings: list[Scoring] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_scorings(self) -> Criterion:
        if not self.scorings:
            return self

        for scoring in self.scorings:
            if scoring.score > self.max_score:
                raise ValueError(f"Criterion {self.id}: scoring score  {scoring.score} "
                                 f"exceeds max_score {self.max_score}")
        return self

    def allowed_scores(self) -> set[int] | None:
        if not self.scorings:
            return None
        return {s.score for s in self.scorings}

class CriteriaBlock(BaseModel):
    criterias: list[Criterion] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_unique_ids(self) -> CriteriaBlock:
        ids = [c.id for c in self.criterias]
        if len(ids) != len(set(ids)):
            raise ValueError("Crriterion ids must be unique")
        return self


class ExtractCriteriaRequest(BaseModel):
    markdown: str = Field(min_length=1)

class ExtractCriteriaResponse(BaseModel):
    criteria: CriteriaBlock


class EvaluateRequest(BaseModel):
    criteria: CriteriaBlock
    transcript: str = Field(min_length=1)

class CriterionScore(BaseModel):
    id: int
    score: int = Field(ge=0)

class EvaluateResponse(BaseModel):
    scores: list[CriterionScore]
    total_score: int


class HealthResponse(BaseModel):
    status: str

class ReadyResponse(BaseModel):
    ready: bool
    provider: str

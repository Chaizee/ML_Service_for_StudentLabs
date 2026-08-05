from __future__ import annotations

from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from common.schemas import CriteriaBlock, EvaluateResponse, ExtractCriteriaResponse
from config import PROMPTS_DIR, Settings
from domain.errors import InputTooLongError, ProviderNotReadyError
from domain.parsing import parse_evaluation, parse_extracted_criteria
from providers.base import ModelProvider

class GigaChatStructuredClient:
    def __init__(
            self,
            settings: Settings,
            provider: ModelProvider,
            prompts_dir: Path = PROMPTS_DIR,
    ) -> None:
        self._settings = settings
        self._provider = provider
        self._env = Environment(
            loader=FileSystemLoader(str(prompts_dir)),
            undefined=StrictUndefined,
            autoescape=False,
            trim_blocks=True,
            lstrip_blocks=True,
        )

    def check_ready(self) -> bool:
        return self._provider.is_ready()
    
    def extract_criteria(self, markdown: str) -> ExtractCriteriaResponse:
        self._validate_input(markdown)

        if not self._provider.is_ready():
            raise ProviderNotReadyError("Provider is not ready")
        
        prompt = self._env.get_template("extract_criteria.jinja2").render(markdown=markdown)
        raw = self._provider.generate(
            prompt,
            max_tokens=self._settings.max_extraction_tokens,
            json_mode=True,
        )
        return parse_extracted_criteria(raw)
    
    def evaluate(self, criteria: CriteriaBlock, transcript: str) -> EvaluateResponse:
        self._validate_input(transcript)

        if not self._provider.is_ready():
            raise ProviderNotReadyError("Provider is not ready")
        
        prompt = self._env.get_template("evaluate.jinja2").render(
            criteria=criteria.model_dump(mode="json", exclude_none=True),
            transcript=transcript,
        )
        return parse_evaluation(
            self._provider.generate(
                prompt,
                max_tokens=self._settings.max_evaluation_tokens,
                json_mode=True,
            ),
            criteria,
        )
    
    def _validate_input(self, text: str) -> None:
        if len(text) > self._settings.max_input_chars:
            raise InputTooLongError(
                f"Input too long: {len(text)} chars, limit is {self._settings.max_input_chars}"
            )

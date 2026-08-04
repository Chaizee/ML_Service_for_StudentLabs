import os
from dataclasses import dataclass
from typing import Literal
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

PACKAGE_DIR = Path(__file__).resolve().parent
PROMPTS_DIR = PACKAGE_DIR / "prompts"

@dataclass(frozen=True, slots=True)
class Settings:
    ml_provider: Literal["gigachat", "mock"]

    ml_api_key: str
    ml_host: str
    ml_port: int
    max_input_chars: int
    max_extraction_tokens: int
    max_evaluation_tokens: int
    inference_timeout_sec: int
    
    gigachat_credentials: str
    gigachat_scope: str
    gigachat_model: str
    gigachat_timeout: float
    gigachat_verify_ssl: bool
    gigachat_ca_bundle: Path | None


def load_settings() -> Settings:
    provider = os.getenv("ML_PROVIDER", "gigachat")
    if provider not in ("gigachat", "mock"):
        raise ValueError(f"Unknown ML_PROVIDER: {provider!r}")

    ca_bundle = os.getenv("GIGACHAT_CA_BUNDLE")
    return Settings(
        ml_provider=provider,
        ml_api_key=os.environ["ML_API_KEY"],
        ml_host=os.getenv("ML_HOST", "0.0.0.0"),
        ml_port=int(os.getenv("ML_PORT", "8081")),
        max_input_chars=int(os.getenv("ML_MAX_INPUT_CHARS", "12000")),
        max_extraction_tokens=int(os.getenv("ML_MAX_EXTRACTION_TOKENS", "1024")),
        max_evaluation_tokens=int(os.getenv("ML_MAX_EVALUATION_TOKENS", "512")),
        inference_timeout_sec=int(os.getenv("ML_INFERENCE_TIMEOUT_SEC", "120")),
        gigachat_credentials=os.getenv("GIGACHAT_CREDENTIALS", ""),
        gigachat_scope=os.getenv("GIGACHAT_SCOPE", "GIGACHAT_API_PERS"),
        gigachat_model=os.getenv("GIGACHAT_MODEL", "GigaChat-2"), 
        gigachat_timeout=float(os.getenv("GIGACHAT_TIMEOUT", "120")),
        gigachat_verify_ssl=os.getenv("GIGACHAT_VERIFY_SSL", "true").lower() == "true",
        gigachat_ca_bundle=Path(ca_bundle) if ca_bundle else None,
    )

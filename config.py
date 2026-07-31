import os
from dataclasses import dataclass
from typing import Literal, Optional
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    ML_PROVIDER: Literal["gigachat", "mock"] = os.getenv(
        "ML_PROVIDER", "gigachat"
    )
    ML_API_KEY: str = os.getenv("ML_API_KEY", "secret-key")
    ML_HOST: str = os.getenv("ML_HOST", "0.0.0.0")
    ML_PORT: str = int(os.getenv("ML_PORT", "8081"))

    ML_MAX_INPUT_CHARS: int = int(os.getenv("ML_MAX_INPUT_CHARS", "12000"))
    ML_MAX_EXTRACTION_TOKEN: int = int(
        os.getenv("ML_MAX_EXTRACTION_TOKEN", "512")
    )
    ML_MAX_EVALUATION_TOKENS: int = int(
        os.getenv("ML_MAX_EVALUATION_TOKENS", "256")
    )
    ML_INFERENCE_TIMEOUT_SEC: int = int(
        os.getenv("ML_INFERENCE_TIMEOUT_SEC", "120")
    )

    GIGACHAT_CREDENTIALS: str = os.getenv("GIGACHAT_CREDENTIALS", "")
    GIGACHAT_SCOPE: str = os.getenv("GIGACHAT_SCOPE", "GIGACHAT_API_PERS")
    GIGACHAT_MODEL: str = os.getenv("GIGACHAT_MODEL", "GigaChat-2")
    GIGACHAT_TIMEOUT: int = int(os.getenv("GIGACHAT_TIMEOUT", "120"))
    GIGACHAT_VERIFY_SSL: bool = (
        os.getenv("GIGACHAT_VERIFY_SSL", "true").lower() == "true"
    )
    GIGACHAT_CA_BUNDLE: Optional[str] = os.getenv(
        "GIGACHAT_CA_BUNDLE", "certs/root.crt"
    )

settings = Settings()
from config import Settings
from providers.base import ModelProvider
from providers.gigachat import GigaChatProvider
from providers.mock import MockProvider

def create_provider(settings: Settings) -> ModelProvider:
    match settings.ml_provider:
        case "gigachat":
            if not settings.gigachat_credentials:
                raise ValueError("GIGACHAT_CREDENTIALS required for gigacaht provider")
            return GigaChatProvider(settings)
        case "mock":
            return MockProvider()
        case _:
            raise ValueError(f"Unknown ML_PROVIDER: {settings.ml_provider}")
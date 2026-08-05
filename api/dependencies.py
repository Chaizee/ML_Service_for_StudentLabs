from functools import lru_cache

from config import Settings, load_settings
from domain.service import GigaChatStructuredClient
from providers.base import ModelProvider
from providers.factory import create_provider


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return load_settings()


@lru_cache(maxsize=1)
def get_provider() -> ModelProvider:
    return create_provider(get_settings())


@lru_cache(maxsize=1)
def get_service() -> GigaChatStructuredClient:
    return GigaChatStructuredClient(get_settings(), get_provider())

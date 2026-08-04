import logging
from gigachat import GigaChat
from gigachat.models import ChatCompletionRequest, ChatMessage

from config import Settings

logger = logging.getLogger(__name__)

class GigaChatProvider:
    def __init__(self, settings: Settings) -> None:
        kwargs = {
            "credentials": settings.gigachat_credentials,
            "scope": settings.gigachat_scope,
            "model": settings.gigachat_model,
            "timeout": settings.gigachat_timeout,
            "verify_ssl_certs": settings.gigachat_verify_ssl,
            "max_retries": 2,
        }

        if settings.gigachat_ca_bundle:
            kwargs["ca_bundle_file"] = str(settings.gigachat_ca_bundle)

        self._client = GigaChat(**kwargs)
        self._model = settings.gigachat_model
        logger.info("GigaChat provider initialized, model=%s", self._model)

    def generate(self, prompt: str, *, max_tokens: int,
                  json_mode: bool = True, grammar: str | None = None) -> str:
        request = ChatCompletionRequest(
            model=self._model,
            messages=[ChatMessage(role="user", content=prompt)],
            temperature=0,
            max_tokens=max_tokens,
        )
        response = self._client.chat.create(request)
        message = response.messages[0]

        if message.content:
            return message.content[0].text or ""

        return ""

    def is_ready(self) -> bool:
        return True

    def close(self) -> None:
        self._client.close()
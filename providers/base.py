from typing import Protocol

class ModelProvider(Protocol):
    def generate(
            self,
            prompt: str,
            *,
            max_tokens: int,
            json_mode: bool = True,
            grammar: str | None = None,
    ) -> str:
        ...

    def is_ready(self) -> bool:
        ...
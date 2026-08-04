class MockProvider:
    def generate(self, prompts: str, *, max_tokens: int,
                  json_mode: bool = True, grammar: str | None = None) -> str:
        return '{"scores": [{"id": 1, "score": 3}, {"id": 2, "score": 4}]}'

    def is_ready(self) -> bool:
        return True
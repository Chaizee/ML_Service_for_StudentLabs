from collections.abc import Iterator
import json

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

def parse_evaluation(text: str, criteria: CriteriaInput) ->
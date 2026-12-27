import json
from unittest.mock import patch

import pytest

from providers.nemotron import (
    NemotronAdapter,
    NemotronConfigurationError,
    TARGET_SKILL_PATH,
)


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return json.dumps(self.payload).encode("utf-8")


def test_requires_api_key():
    adapter = NemotronAdapter(api_key="", model="test-model")
    with pytest.raises(NemotronConfigurationError):
        adapter.generate_skill_candidate({"capability": "roman_to_int"})


@patch("providers.nemotron.urlopen")
def test_sends_scoped_prompt_and_returns_candidate_only(mocked_urlopen):
    mocked_urlopen.return_value = FakeResponse({
        "choices": [{"message": {"content": "def run(data):\\n    return data"}}]
    })
    adapter = NemotronAdapter(
        api_key="test-secret",
        model="test-model",
        base_url="https://example.invalid/v1",
    )
    candidate = adapter.generate_skill_candidate({"capability": "roman_to_int"})
    assert "def run" in candidate
    request = mocked_urlopen.call_args.args[0]
    body = json.loads(request.data.decode("utf-8"))
    prompt = body["messages"][1]["content"]
    assert TARGET_SKILL_PATH in prompt
    assert "1..3999" in prompt
    assert "test-secret" not in prompt
    assert request.full_url == "https://example.invalid/v1/chat/completions"

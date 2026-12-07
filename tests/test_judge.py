"""Unit tests for the judge's request handling: retries, output cap, and temperature."""

from contextlib import contextmanager
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import anthropic
import httpx
import openai
import pytest

from lab_core.evaluation.judge import _JUDGE_API_MAX_ATTEMPTS, Judge

_VERDICT_JSON = '{"reasoning": "meets the criterion", "verdict": "pass"}'


def _status_error(error_class: type[anthropic.APIStatusError], *, status_code: int, message: str):
    request = httpx.Request("POST", "https://api.anthropic.com/v1/messages")
    response = httpx.Response(status_code=status_code, request=request)
    return error_class(message=message, response=response, body=None)


def _final_message(text: str = _VERDICT_JSON) -> SimpleNamespace:
    return SimpleNamespace(
        stop_reason="end_turn",
        usage=SimpleNamespace(input_tokens=10),
        content=[SimpleNamespace(type="text", text=text)],
    )


def _anthropic_judge(
    monkeypatch: pytest.MonkeyPatch, outcomes: list, model: str = "claude-sonnet-4-6"
) -> tuple[Judge, list[dict]]:
    """Return a Claude judge whose streamed requests yield `outcomes` in order, and the request log."""
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    judge = Judge(model=model)
    requests: list[dict] = []

    @contextmanager
    def fake_stream(**kwargs):
        requests.append(kwargs)
        outcome = outcomes.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        yield MagicMock(get_final_message=MagicMock(return_value=outcome))

    judge.client = MagicMock()
    judge.client.messages.stream = fake_stream
    return judge, requests


def _google_judge(
    monkeypatch: pytest.MonkeyPatch, model: str = "gemini-3.1-pro-preview"
) -> tuple[Judge, list]:
    """Return a Gemini judge that records the config of each request, and that log."""
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    with patch("lab_core.evaluation.judge.genai.Client"):
        judge = Judge(model=model)
    configs: list = []

    def fake_generate_content(model, contents, config):
        configs.append(config)
        return SimpleNamespace(text=_VERDICT_JSON)

    judge.client = MagicMock()
    judge.client.models.generate_content = fake_generate_content
    return judge, configs


class TestAnthropicJudge:
    def test_evaluate_streams_with_output_cap_and_schema(self, monkeypatch):
        judge, requests = _anthropic_judge(monkeypatch, [_final_message()])

        result = judge.evaluate("Grade this", {})

        assert result == {"reasoning": "meets the criterion", "verdict": "pass"}
        assert requests[0]["max_tokens"] == 64000
        assert "output_config" in requests[0]

    @pytest.mark.parametrize(
        ("model", "sends_temperature"),
        [
            ("claude-sonnet-4-6", True),
            ("claude-opus-4-8", False),
            ("claude-opus-5-5", False),
            ("claude-sonnet-5-5", False),
        ],
    )
    def test_sends_temperature_only_to_models_that_accept_it(self, monkeypatch, model: str, sends_temperature: bool):
        judge, requests = _anthropic_judge(monkeypatch, [_final_message()], model=model)

        judge.evaluate("Grade this", {}, temperature=0.0)

        assert "temperature" not in requests[0]
        assert ("temperature" in requests[0].get("extra_body", {})) == sends_temperature

    def test_retries_grammar_compilation_timeout(self, monkeypatch):
        # A grammar compilation timeout is a 400, but the identical request succeeds on retry.
        error = _status_error(anthropic.BadRequestError, status_code=400, message="Grammar compilation timed out.")
        judge, requests = _anthropic_judge(monkeypatch, [error, _final_message()])

        with patch("lab_core.evaluation.judge.time.sleep"):
            result = judge.evaluate("Grade this", {})

        assert result["verdict"] == "pass"
        assert len(requests) == 2

    def test_retries_overloaded_status(self, monkeypatch):
        error = _status_error(anthropic.APIStatusError, status_code=529, message="Overloaded")
        judge, requests = _anthropic_judge(monkeypatch, [error, _final_message()])

        with patch("lab_core.evaluation.judge.time.sleep"):
            result = judge.evaluate("Grade this", {})

        assert result["verdict"] == "pass"
        assert len(requests) == 2

    def test_does_not_retry_other_400s(self, monkeypatch):
        error = _status_error(anthropic.BadRequestError, status_code=400, message="max_tokens exceeds model limit")
        judge, requests = _anthropic_judge(monkeypatch, [error, _final_message()])

        with patch("lab_core.evaluation.judge.time.sleep"), pytest.raises(anthropic.BadRequestError):
            judge.evaluate("Grade this", {})

        assert len(requests) == 1

    def test_persistent_500s_fall_back_to_a_request_without_output_config(self, monkeypatch):
        errors = [
            _status_error(anthropic.InternalServerError, status_code=500, message="Internal server error")
            for _ in range(_JUDGE_API_MAX_ATTEMPTS)
        ]
        judge, requests = _anthropic_judge(monkeypatch, [*errors, _final_message()])

        with patch("lab_core.evaluation.judge.time.sleep"):
            result = judge.evaluate("Grade this", {})

        assert result["verdict"] == "pass"
        assert len(requests) == _JUDGE_API_MAX_ATTEMPTS + 1
        assert "output_config" in requests[0]
        assert "output_config" not in requests[-1]


class TestOpenAIJudge:
    def _judge(self, monkeypatch: pytest.MonkeyPatch, model: str) -> Judge:
        monkeypatch.setenv("OPENAI_API_KEY", "test-key")
        judge = Judge(model=model)
        judge.client = MagicMock()
        judge.client.responses.create.return_value = MagicMock(output_text=_VERDICT_JSON)
        return judge

    @pytest.mark.parametrize("model", ["gpt-5.5", "gpt-5.6-sol", "gpt-6-sol", "gpt-6.1-sol", "gpt-6-astra", "gpt-6-luna"])
    def test_models_that_reject_temperature_omit_it(self, monkeypatch, model: str):
        judge = self._judge(monkeypatch, model)

        judge.evaluate("Grade this", {}, temperature=0.0)

        kwargs = judge.client.responses.create.call_args.kwargs
        assert "temperature" not in kwargs
        assert kwargs["max_output_tokens"] == 64000

    @pytest.mark.parametrize("model", ["gpt-4.1", "gpt-5.4"])
    def test_models_that_accept_temperature_keep_it(self, monkeypatch, model: str):
        judge = self._judge(monkeypatch, model)

        judge.evaluate("Grade this", {}, temperature=0.0)

        assert judge.client.responses.create.call_args.kwargs["temperature"] == 0.0


class TestGoogleJudge:
    def test_uses_json_schema_for_additional_properties(self, monkeypatch):
        judge, configs = _google_judge(monkeypatch, model="gemini-4-hydrogen")
        judge.evaluate("Grade this", {})
        assert configs[0].response_schema is None
        assert configs[0].response_json_schema["additionalProperties"] is False
        assert configs[0].response_json_schema["required"] == ["reasoning", "verdict"]

    @pytest.mark.parametrize(
        ("model", "expected"),
        [
            ("gemini-4-argon", None),
            ("gemini-3.1-pro-preview", 1.0),
            ("gemini-3.5-flash", 1.0),
            ("gemini-2.5-flash", 0.0),
        ],
    )
    def test_gemini_judge_resolves_temperature_per_model_family(self, monkeypatch, model, expected):
        """Gemini 4 omits temperature, Gemini 3.x pins to 1.0, and Gemini 2.x uses requested."""
        judge, configs = _google_judge(monkeypatch, model=model)

        result = judge.evaluate("Grade this", {}, temperature=0.0)

        assert result == {"reasoning": "meets the criterion", "verdict": "pass"}
        assert configs[0].temperature == expected
        assert ("temperature" in configs[0].model_dump(exclude_none=True)) == (expected is not None)


def test_mistral_retries_an_empty_message():
    with patch("lab_core.evaluation.judge.make_mistral_client") as make_client:
        judge = Judge("mistral-medium-3.5")
        make_client.return_value.chat.complete.side_effect = [
            SimpleNamespace(choices=[SimpleNamespace(message=None)]),
            SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=_VERDICT_JSON))]),
        ]
        assert judge.evaluate("Grade", {})["verdict"] == "pass"
        assert make_client.return_value.chat.complete.call_count == 2


class TestBasetenJudge:
    def _judge(self, monkeypatch):
        monkeypatch.setenv("BASETEN_API_KEY", "test-key")
        monkeypatch.setenv("BASETEN_BASE_URL", "https://gateway.example/v1/")
        with patch("lab_core.evaluation.judge.openai.OpenAI") as client:
            judge = Judge("baseten/anthropic/claude-sonnet-4.6")
        client.assert_called_once_with(api_key="test-key", base_url="https://gateway.example/v1")
        judge.client.chat.completions.create.return_value = SimpleNamespace(
            choices=[SimpleNamespace(
                finish_reason="stop", message=SimpleNamespace(content=_VERDICT_JSON),
            )],
        )
        return judge

    def test_gateway_routing_and_artifact_identity(self, monkeypatch):
        judge = self._judge(monkeypatch)
        assert judge.evaluate("Grade {output}", {"output": "memo"})["verdict"] == "pass"
        request = judge.client.chat.completions.create.call_args.kwargs
        assert request["model"] == "anthropic/claude-sonnet-4.6"
        assert request["messages"] == [{"role": "user", "content": "Grade memo"}]
        assert request["temperature"] == 0.0
        assert request["max_tokens"] == 8192
        assert request["response_format"]["json_schema"]["strict"] is True
        assert judge.model == "baseten/anthropic/claude-sonnet-4.6"

    def test_unsupported_json_mode_falls_back(self, monkeypatch):
        judge = self._judge(monkeypatch)
        success = judge.client.chat.completions.create.return_value
        error = openai.BadRequestError(
            "unsupported response_format", body=None,
            response=httpx.Response(400, request=httpx.Request("POST", "https://gateway.example/v1")),
        )
        judge.client.chat.completions.create.side_effect = [error, success]
        assert judge.evaluate("Grade", {})["verdict"] == "pass"
        requests = judge.client.chat.completions.create.call_args_list
        assert "response_format" in requests[0].kwargs
        assert "response_format" not in requests[1].kwargs

    @pytest.mark.parametrize("content,finish", [
        (_VERDICT_JSON, "length"),
        ('{"verdict":"maybe","reasoning":"uncertain"}', "stop"),
        ('{"verdict":"pass"}', "stop"),
        ("not JSON", "stop"),
    ])
    def test_invalid_or_truncated_verdicts_are_errors(self, monkeypatch, content, finish):
        judge = self._judge(monkeypatch)
        choice = judge.client.chat.completions.create.return_value.choices[0]
        choice.message.content = content
        choice.finish_reason = finish
        with pytest.raises(ValueError):
            judge.evaluate("Grade", {})

    def test_requires_gateway_key(self, monkeypatch):
        monkeypatch.delenv("BASETEN_API_KEY", raising=False)
        with pytest.raises(ValueError, match="BASETEN_API_KEY"):
            Judge("baseten/anthropic/claude-sonnet-4.6")

    def test_temporary_credit_reservation_is_retried(self, monkeypatch):
        judge = self._judge(monkeypatch)
        success = judge.client.chat.completions.create.return_value
        error = openai.APIStatusError(
            "in_flight_budget_exhausted", body=None,
            response=httpx.Response(402, request=httpx.Request("POST", "https://gateway.example/v1")),
        )
        judge.client.chat.completions.create.side_effect = [error, success]
        with patch("lab_core.evaluation.judge.time.sleep") as sleep:
            assert judge.evaluate("Grade", {})["verdict"] == "pass"
        sleep.assert_called_once_with(30)


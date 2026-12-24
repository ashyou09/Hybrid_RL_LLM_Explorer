import json
import os

import pytest

from research.llm import LLM, LLMUnavailable, extract_json, load_dotenv


def test_cache_makes_second_run_free(tmp_path):
    llm = LLM("fake", cache_dir=tmp_path)
    first = llm.complete("TILE TO JUDGE: molten rock")
    again = LLM("fake", cache_dir=tmp_path)            # fresh object, same cache file
    assert again.complete("TILE TO JUDGE: molten rock") == first
    assert (llm.api_calls, again.api_calls, again.cache_hits) == (1, 0, 1)
    saved = json.loads(llm.cache_path.read_text())
    assert next(iter(saved.values()))["prompt"] == "TILE TO JUDGE: molten rock"


def test_missing_key_is_a_clear_error(tmp_path, monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    monkeypatch.chdir(tmp_path)                          # no .env here
    llm = LLM("groq", cache_dir=tmp_path)
    assert not llm.available()[0]
    with pytest.raises(LLMUnavailable, match="GROQ_API_KEY"):
        llm.complete("hello")


def test_dotenv_loads_without_overriding(tmp_path, monkeypatch):
    env = tmp_path / ".env"
    env.write_text("# comment\nFOO_TEST_KEY=from_file\nBAR_TEST_KEY=\nBAZ_TEST_KEY='x'\n")
    monkeypatch.setenv("BAZ_TEST_KEY", "from_env")
    monkeypatch.delenv("FOO_TEST_KEY", raising=False)
    load_dotenv(env)
    assert os.environ["FOO_TEST_KEY"] == "from_file"
    assert "BAR_TEST_KEY" not in os.environ
    assert os.environ["BAZ_TEST_KEY"] == "from_env"
    monkeypatch.delenv("FOO_TEST_KEY")


def test_extract_json_tolerates_fences_and_preamble():
    assert extract_json('Sure!\n```json\n{"a": 1}\n```') == {"a": 1}
    with pytest.raises(ValueError):
        extract_json("no json here")


def test_claude_request_shape(tmp_path, monkeypatch):
    """Default Haiku 5.5 gets effort=low; Haiku 4.5 (which rejects it) gets none."""
    anthropic = pytest.importorskip("anthropic")
    sent = {}

    class Block:
        type, text = "text", '{"rules": []}'

    class Resp:
        stop_reason, content = "end_turn", [Block()]

    class Messages:
        def create(self, **kw):
            sent.clear()
            sent.update(kw)
            return Resp()

    class Client:
        messages = Messages()

    monkeypatch.setattr(anthropic, "Anthropic", lambda: Client())
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test")
    LLM("claude", cache_dir=tmp_path).complete("hi", system="sys")
    assert sent["model"] == "claude-haiku-5-5" and sent["output_config"] == {"effort": "low"}
    assert "temperature" not in sent and sent["system"] == "sys"
    LLM("claude", model="claude-haiku-4-5", cache_dir=tmp_path).complete("hi2")
    assert "output_config" not in sent


def test_http_requests_send_a_real_user_agent(tmp_path, monkeypatch):
    """Groq/OpenRouter sit behind Cloudflare, which blocks 'Python-urllib' (error 1010)."""
    import io
    import urllib.request

    seen = {}

    def fake_urlopen(req, timeout=None):
        seen["ua"] = req.get_header("User-agent")
        seen["auth"] = req.get_header("Authorization")
        return io.BytesIO(json.dumps({"choices": [{"message": {"content": "ok"}}]}).encode())

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setenv("GROQ_API_KEY", "test-key")
    assert LLM("groq", cache_dir=tmp_path).complete("hi") == "ok"
    assert seen["ua"] and "urllib" not in seen["ua"].lower()
    assert seen["auth"] == "Bearer test-key"


def test_pick_model_prefers_known_then_largest_llama():
    from research.llm import pick_model
    assert pick_model("groq", ["whisper-large-v3", "openai/gpt-oss-120b", "llama-3.1-8b-instant"]) \
        == "openai/gpt-oss-120b"
    assert pick_model("groq", ["whisper-large-v3", "mixtral-8x7b", "llama-9.9-90b-new", "llama-9.9-8b"]) \
        == "llama-9.9-90b-new"
    assert pick_model("groq", ["whisper-large-v3", "llama-guard-4-12b"]) is None


def test_retired_default_model_is_replaced_automatically(tmp_path, monkeypatch):
    import io
    import urllib.request

    used = {}

    def fake_urlopen(req, timeout=None):
        if req.data is None:     # GET /models
            body = {"data": [{"id": "whisper-large-v3"}, {"id": "openai/gpt-oss-120b"}]}
        else:
            used["model"] = json.loads(req.data)["model"]
            body = {"choices": [{"message": {"content": "ok"}}]}
        return io.BytesIO(json.dumps(body).encode())

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setenv("GROQ_API_KEY", "k")
    llm = LLM("groq", cache_dir=tmp_path)
    assert llm.complete("hi") == "ok"
    assert used["model"] == "openai/gpt-oss-120b" and llm.label == "groq:openai/gpt-oss-120b"
    assert llm.cache_path.name == "groq__openai_gpt-oss-120b.json"
    explicit = LLM("groq", model="my-model", cache_dir=tmp_path)
    explicit.complete("hi")
    assert used["model"] == "my-model"           # an explicit model is never replaced


def test_rate_limits_are_retried_but_long_waits_and_bad_requests_are_not():
    from types import SimpleNamespace

    from research.llm import _retry_wait
    err = lambda code, after=None: SimpleNamespace(code=code, headers={"Retry-After": after} if after else {})  # noqa: E731
    assert _retry_wait(err(429, "7"), 0) == 7
    assert _retry_wait(err(503), 3) == 8
    assert _retry_wait(err(429, "86000"), 0) is None      # daily limit: stop, the cache resumes later
    assert _retry_wait(err(401), 0) is None


def test_openrouter_never_uses_a_paid_model(tmp_path, monkeypatch):
    from research.llm import LLM, LLMUnavailable, pick_model
    monkeypatch.setenv("OPENROUTER_API_KEY", "x")
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **k: pytest.fail("a request was sent"))
    assert pick_model("openrouter", ["meta-llama/llama-9-90b"]) is None
    with pytest.raises(LLMUnavailable, match="free"):
        LLM("openrouter", "meta-llama/llama-9-90b", cache_dir=tmp_path).complete("hi")


def test_an_error_inside_a_200_reply_is_not_cached(tmp_path, monkeypatch):
    from research.llm import LLM, LLMUnavailable
    monkeypatch.setenv("OPENROUTER_API_KEY", "x")
    llm = LLM("openrouter", "some/model:free", cache_dir=tmp_path)
    monkeypatch.setattr(llm, "_post", lambda *a: {"error": {"code": 502, "message": "upstream"}})
    with pytest.raises(LLMUnavailable, match="upstream"):
        llm.complete("hi")
    assert not list(tmp_path.iterdir())


def test_a_cut_off_answer_is_asked_again_with_more_room(tmp_path, monkeypatch):
    from research.llm import LLM, LONG_ANSWER
    monkeypatch.setenv("GROQ_API_KEY", "x")
    llm, sent = LLM("groq", "m", cache_dir=tmp_path), []

    def post(url, body, headers):
        sent.append(body.get("max_completion_tokens"))
        done = len(sent) > 1
        return {"choices": [{"finish_reason": "stop" if done else "length", "message": {"content": "ok" if done else ""}}]}
    monkeypatch.setattr(llm, "_post", post)
    assert llm.complete("hi") == "ok" and sent == [None, LONG_ANSWER]

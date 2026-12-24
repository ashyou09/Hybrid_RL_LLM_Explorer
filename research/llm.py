"""One interface to several LLM providers, with a disk cache.

    llm = LLM("groq")                  # or "openrouter", "claude", "ollama", "fake"
    text = llm.complete(prompt, system=...)

Keys come from environment variables (or a local, git-ignored ``.env`` file):
GROQ_API_KEY, OPENROUTER_API_KEY, ANTHROPIC_API_KEY. Ollama and "local" need no key.

"local" runs an open model on this computer's CPU (``pip install llama-cpp-python``): it loads
``$LOCAL_LLM_DIR/<model>.gguf`` (default folder ``models/``) and needs no internet.

Every answer is cached in ``results/llm_cache/<provider>__<model>.json`` keyed by a
hash of (system, prompt), so re-running an experiment makes zero API calls and the
cache file documents exactly what the model said. Calls use temperature 0 where the
provider allows it.

The "claude-manual" provider (``research/standin.py``) replays answers that Claude wrote by hand
while building the experiments, so every level can run before an API key is available. Claude
knew the tiles and hypotheses, so this is not a blind test of the model.

The "fake" provider is a keyword matcher used only to test the pipeline offline.
Its outputs are never reported as LLM results.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

CACHE_DIR = Path("results/llm_cache")

PROVIDERS = {
    # name: (default model, env var with the key)
    "groq": ("openai/gpt-oss-120b", "GROQ_API_KEY"),
    "openrouter": ("nvidia/nemotron-3.5-super-vl:free", "OPENROUTER_API_KEY"),
    "claude": ("claude-haiku-5-5", "ANTHROPIC_API_KEY"),   # cheapest Claude model (needs API credits)
    "ollama": ("llama3.2:3b", None),
    "local": ("llama3.1-8b", None),               # a GGUF file, run with llama.cpp
    "claude-manual": ("hand-written-v1", None),   # Claude's answers, written by hand (no API)
    "fake": ("keyword-v1", None),
}

OPENAI_COMPATIBLE_URLS = {
    "groq": "https://api.groq.com/openai/v1/chat/completions",
    "openrouter": "https://openrouter.ai/api/v1/chat/completions",
}
OLLAMA_URL = "http://localhost:11434/api/chat"
MODELS_URLS = {
    "groq": "https://api.groq.com/openai/v1/models",
    "openrouter": "https://openrouter.ai/api/v1/models",
}

# Providers rename and retire models. When the default is not in the provider's live
# model list, the first available name below is used; failing that, the largest open
# chat model in the list (Llama family first). The model actually used is always
# recorded in llm.label and in the cache file name.
PREFERRED_MODELS = {
    "groq": ["openai/gpt-oss-120b", "llama-3.3-70b-versatile", "qwen/qwen3.8-27b", "openai/gpt-oss-20b"],
    "openrouter": ["nvidia/nemotron-3.5-super-vl:free", "z-ai/glm-5.3:free", "nvidia/nemotron-3-ultra-550b-a55b:free",
                   "meta-llama/llama-3.3-70b-instruct:free"],
}
_NOT_CHAT = ("whisper", "tts", "guard", "embed", "playai", "compound", "orpheus", "distil")


def pick_model(provider: str, available: list[str]) -> str | None:
    """Choose a chat model from a provider's live model list."""
    for name in PREFERRED_MODELS.get(provider, []):
        if name in available:
            return name
    chat = [m for m in available if not any(w in m.lower() for w in _NOT_CHAT)]
    if provider == "openrouter":
        chat = [m for m in chat if m.endswith(":free")]        # never a paid model
    if not chat:
        return None

    def size(m: str) -> int:
        nums = [int(n) for n in re.findall(r"(\d+)b", m.lower())]
        return max(nums) if nums else 0

    return sorted(chat, key=lambda m: ("llama" not in m.lower(), -size(m), m))[0]

# Some APIs sit behind Cloudflare, which rejects Python's default "Python-urllib"
# client name with HTTP 403 "error code: 1010"; send an explicit one instead.
USER_AGENT = "research-client/0.1"

# Claude models that reject the `effort` setting (older generation).
NO_EFFORT_MODELS = ("claude-haiku-4-5", "claude-sonnet-4-5")


# Free tiers limit requests per minute: wait and retry (a long wait means the daily
# limit is reached; stop then, the disk cache lets the next run continue).
MAX_RETRIES = 6
MAX_WAIT_S = 90.0
LONG_ANSWER = 6000          # tokens, for the second try after an answer was cut off


def _retry_wait(err: "urllib.error.HTTPError", attempt: int) -> float | None:
    """Seconds to wait before retrying, or None if retrying cannot help."""
    if err.code != 429 and err.code < 500:
        return None
    try:
        wait = float(err.headers.get("Retry-After", ""))
    except (TypeError, ValueError, AttributeError):
        wait = 2.0 ** attempt
    return wait if wait <= MAX_WAIT_S else None


class LLMUnavailable(RuntimeError):
    """Raised when a provider cannot be used (missing key, package or server)."""


def load_dotenv(path: str | Path = ".env") -> None:
    """Read KEY=VALUE lines from a local .env file into os.environ (existing vars win)."""
    path = Path(path)
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        if value.strip():
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def extract_json(text: str) -> dict:
    """Parse the first JSON object in a model reply (tolerates code fences and preamble)."""
    text = re.sub(r"```(?:json)?", "", text)
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end <= start:
        raise ValueError(f"No JSON object in reply: {text[:200]!r}")
    return json.loads(text[start:end + 1])


def read_json(text: str) -> dict:
    """Like ``extract_json``, but an unusable reply counts as an empty answer instead of stopping a long run."""
    try:
        data = extract_json(text)
    except ValueError:
        return {}
    return data if isinstance(data, dict) else {}


class LLM:
    def __init__(self, provider: str = "groq", model: str | None = None,
                 cache_dir: Path = CACHE_DIR, timeout: float = 120.0):
        if provider not in PROVIDERS:
            raise ValueError(f"Unknown provider {provider!r}; choose from {sorted(PROVIDERS)}")
        load_dotenv()
        self.provider = provider
        self.timeout = timeout
        self.cache_dir = Path(cache_dir)
        self.api_calls = 0       # real requests sent
        self.cache_hits = 0
        # with no explicit model, check the provider's live list before the first call
        self._auto_model = model is None and provider in MODELS_URLS
        self._set_model(model or PROVIDERS[provider][0])

    def _set_model(self, model: str) -> None:
        self.model = model
        safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", model)
        self.cache_path = self.cache_dir / f"{self.provider}__{safe}.json"
        self._cache = json.loads(self.cache_path.read_text()) if self.cache_path.exists() else {}

    @property
    def label(self) -> str:
        return f"{self.provider}:{self.model}"

    def available(self) -> tuple[bool, str]:
        env = PROVIDERS[self.provider][1]
        if env and not os.environ.get(env):
            return False, f"{env} is not set (see docs/setup.md)"
        return True, ""

    # ── public API ─────────────────────────────────────────────
    def complete(self, prompt: str, system: str = "") -> str:
        key = hashlib.sha256(f"{system}\n\x00\n{prompt}".encode()).hexdigest()
        if key in self._cache:
            self.cache_hits += 1
            return self._cache[key]["response"]
        ok, why = self.available()
        if not ok:
            raise LLMUnavailable(f"{self.label}: {why}")
        if self._auto_model:
            self._auto_model = False
            self.resolve_model()
            if key in self._cache:                   # the switched model may have it cached
                self.cache_hits += 1
                return self._cache[key]["response"]
        text = getattr(self, f"_call_{self.provider.replace('-', '_')}")(prompt, system)
        self.api_calls += 1
        self._cache[key] = {"system": system, "prompt": prompt, "response": text}
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        self.cache_path.write_text(json.dumps(self._cache, indent=1, sort_keys=True))
        return text

    def available_models(self) -> list[str]:
        """The provider's live model list (OpenAI-compatible providers only)."""
        if self.provider not in MODELS_URLS:
            return []
        env = PROVIDERS[self.provider][1]
        data = self._request(MODELS_URLS[self.provider], None,
                             {"Authorization": f"Bearer {os.environ.get(env, '')}"})
        return sorted(m["id"] for m in data.get("data", []))

    def resolve_model(self) -> str:
        """Switch to an available model if the current one is not offered."""
        try:
            models = self.available_models()
        except LLMUnavailable:
            return self.model          # cannot list: keep the default and let the call report
        if models and self.model not in models:
            choice = pick_model(self.provider, models)
            if choice:
                self._set_model(choice)
        return self.model

    # ── providers ──────────────────────────────────────────────
    def _post(self, url: str, body: dict, headers: dict) -> dict:
        return self._request(url, body, headers)

    def _request(self, url: str, body: dict | None, headers: dict) -> dict:
        req = urllib.request.Request(url, data=None if body is None else json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json",
                                              "Accept": "application/json",
                                              "User-Agent": USER_AGENT, **headers})
        for attempt in range(MAX_RETRIES + 1):
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    return json.loads(resp.read())
            except urllib.error.HTTPError as e:
                wait, why = _retry_wait(e, attempt), e.read()[:300]
                if wait is None or attempt == MAX_RETRIES or b"per-day" in why:      # daily limit: do not insist
                    raise LLMUnavailable(f"{self.label}: HTTP {e.code} {why!r}") from e
                time.sleep(wait)
            except urllib.error.URLError as e:
                raise LLMUnavailable(f"{self.label}: cannot reach {url} ({e.reason})") from e
            except TimeoutError as e:
                raise LLMUnavailable(f"{self.label}: no answer within {self.timeout:.0f} s") from e
        raise AssertionError("unreachable")

    def _messages(self, prompt: str, system: str) -> list[dict]:
        return ([{"role": "system", "content": system}] if system else []) + \
               [{"role": "user", "content": prompt}]

    def _call_openai_compatible(self, prompt: str, system: str) -> str:
        if self.provider == "openrouter" and not self.model.endswith(":free"):
            raise LLMUnavailable(f"{self.label}: only free models (names ending in :free) are used here")
        env = PROVIDERS[self.provider][1]
        body = {"model": self.model, "temperature": 0, "messages": self._messages(prompt, system)}
        retry = {"max_completion_tokens": LONG_ANSWER} | ({"reasoning_effort": "low"} if "gpt-oss" in self.model else {})
        for more in ({}, retry):
            data = self._post(OPENAI_COMPATIBLE_URLS[self.provider], body | more, {"Authorization": f"Bearer {os.environ[env]}"})
            if (data.get("choices") or [{}])[0].get("finish_reason") != "length":
                break                                # otherwise cut off, often while still "thinking": ask once more
        try:                                         # OpenRouter reports some failures with HTTP 200
            text = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError):
            text = None
        if not text:                                 # never cache a failure as an answer
            raise LLMUnavailable(f"{self.label}: no text in the reply: {json.dumps(data)[:300]}")
        return text

    _call_groq = _call_openai_compatible
    _call_openrouter = _call_openai_compatible

    def _call_ollama(self, prompt: str, system: str) -> str:
        data = self._post(OLLAMA_URL, {"model": self.model, "stream": False,
                                       "options": {"temperature": 0},
                                       "messages": self._messages(prompt, system)}, {})
        return data["message"]["content"]

    def _call_local(self, prompt: str, system: str) -> str:
        """Greedy decoding, reply restricted to a JSON object (every prompt asks for one)."""
        if getattr(self, "_engine", None) is None:
            try:
                from llama_cpp import Llama
            except ImportError as e:
                raise LLMUnavailable("pip install llama-cpp-python to use the local provider") from e
            path = Path(os.environ.get("LOCAL_LLM_DIR", "models")) / f"{self.model}.gguf"
            if not path.exists():
                raise LLMUnavailable(f"{self.label}: {path} not found (see docs/setup.md)")
            self._engine = Llama(str(path), n_ctx=8192, n_threads=os.cpu_count(), seed=0, verbose=False)
        out = self._engine.create_chat_completion(self._messages(prompt, system), temperature=0, max_tokens=1200,
                                                  response_format={"type": "json_object"})
        return out["choices"][0]["message"]["content"]

    def _call_claude(self, prompt: str, system: str) -> str:
        try:
            import anthropic
        except ImportError as e:
            raise LLMUnavailable("pip install anthropic to use the claude provider") from e
        client = anthropic.Anthropic()
        try:
            # short yes/no judgements: low effort where the model supports it
            extra = {} if self.model in NO_EFFORT_MODELS else {"output_config": {"effort": "low"}}
            response = client.messages.create(
                model=self.model, max_tokens=16000, **extra,
                **({"system": system} if system else {}),
                messages=[{"role": "user", "content": prompt}],
            )
        except anthropic.APIStatusError as e:
            raise LLMUnavailable(f"{self.label}: HTTP {e.status_code} {e.message}") from e
        except anthropic.APIConnectionError as e:
            raise LLMUnavailable(f"{self.label}: connection error") from e
        if response.stop_reason == "refusal":
            raise LLMUnavailable(f"{self.label}: request refused")
        return "".join(b.text for b in response.content if b.type == "text")

    def _call_claude_manual(self, prompt: str, system: str) -> str:
        from research.standin import reply
        return reply(prompt)

    def _call_fake(self, prompt: str, system: str) -> str:
        return fake_reply(prompt)


# ── offline stand-in ───────────────────────────────────────────
_HOT_WORDS = ("lava", "fire", "flame", "burn", "hot", "molten", "glow", "coal", "heat")


def fake_reply(prompt: str) -> str:
    """Keyword stand-in that answers the reflection and judge prompts in the right
    format. It only checks the plumbing; it has no understanding."""
    if "TILE TO JUDGE:" in prompt:
        tile = prompt.split("TILE TO JUDGE:", 1)[1].splitlines()[0].lower()
        hot = any(w in tile for w in _HOT_WORDS)
        return json.dumps({"dangerous": hot, "rule": "R1" if hot else None,
                           "reason": "keyword match" if hot else "no danger keyword"})
    died = re.findall(r"\[(E\d+)\] DIED after stepping on", prompt)
    return json.dumps({"rules": [{
        "id": "R1", "if": "the tile is hot, burning or glowing",
        "then": "do not move forward onto it", "confidence": 0.9, "evidence": died,
    }]} if died else {"rules": []})

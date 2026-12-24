"""Collect the Level 12 answers of an LLM, as far as its daily limit allows.

    python -m research.collect groq openai/gpt-oss-120b
    python -m research.collect openrouter nvidia/nemotron-3.5-super-vl:free

Answers are cached, so the same command continues the next day. It prints no result, only
whether the answers are complete: results are computed afterwards, by ``python -m research level 12``.
"""

import sys

from research.hybrid import Reader
from research.levels.common import Plan, world
from research.llm import LLM, LLMUnavailable


def collect(llm: LLM) -> str:
    try:
        Reader.ask(llm, world("surprise", 0, Plan()))
        state = "COMPLETE"
    except LLMUnavailable as e:
        state = f"stopped: {str(e)[:300]}"
    return f"{llm.label}: {llm.api_calls} new answers, {len(llm._cache)} in the cache, {state}"


if __name__ == "__main__":
    print(collect(LLM(*sys.argv[1:3], timeout=400)), flush=True)

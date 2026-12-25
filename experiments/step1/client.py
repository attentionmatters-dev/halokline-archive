"""Chat client for OpenAI-compatible endpoints with a fixed spending limit.

One interface covers hosted providers and local servers (Ollama, vLLM).
API keys come from environment variables named in the model configuration.
"""

from __future__ import annotations

import json
import os
import time
import urllib.request
from collections.abc import Callable
from dataclasses import dataclass


class BudgetExceeded(RuntimeError):
    """The next call could exceed the approved amount."""


@dataclass(frozen=True)
class Model:
    name: str
    provider: str
    base_url: str
    usd_per_million_input: float
    usd_per_million_output: float
    max_output_tokens: int
    key_env: str = ""
    limit_field: str = "max_tokens"

    def cost(self, tokens_in: int, tokens_out: int) -> float:
        return (
            tokens_in * self.usd_per_million_input + tokens_out * self.usd_per_million_output
        ) / 1_000_000


@dataclass
class Budget:
    """Counts spending. A call starts only if its worst case still fits."""

    limit_usd: float
    spent_usd: float = 0.0

    def reserve(self, worst_case: float) -> None:
        if self.spent_usd + worst_case > self.limit_usd:
            raise BudgetExceeded(
                f"spent {self.spent_usd:.4f} USD, next call up to {worst_case:.4f} USD, "
                f"limit {self.limit_usd:.2f} USD"
            )


def post_json(url: str, headers: dict[str, str], payload: dict) -> dict:
    request = urllib.request.Request(url, json.dumps(payload).encode(), headers)
    with urllib.request.urlopen(request, timeout=600) as response:
        return json.load(response)


def ask(
    model: Model, prompt: str, budget: Budget, send: Callable[[str, dict, dict], dict] = post_json
) -> dict:
    """Send one prompt without history and return the answer with its metadata.

    A failed call counts with its worst case, because it may still be billed.
    """
    # One token per byte is more than any common tokenizer needs.
    worst_case = model.cost(len(prompt.encode()) + 100, model.max_output_tokens)
    budget.reserve(worst_case)
    headers = {"Content-Type": "application/json"}
    if model.key_env:
        headers["Authorization"] = f"Bearer {os.environ[model.key_env]}"
    payload = {
        "model": model.name,
        "messages": [{"role": "user", "content": prompt}],
        model.limit_field: model.max_output_tokens,
    }
    started = time.monotonic()
    budget.spent_usd += worst_case
    reply = send(f"{model.base_url}/chat/completions", headers, payload)
    usage = reply.get("usage") or {}
    known = "prompt_tokens" in usage and "completion_tokens" in usage
    cost = model.cost(usage["prompt_tokens"], usage["completion_tokens"]) if known else worst_case
    budget.spent_usd += cost - worst_case
    choice = reply["choices"][0]
    return {
        "text": choice["message"].get("content") or "",
        "finish_reason": choice.get("finish_reason"),
        "model_reported": reply.get("model"),
        "tokens_in": usage.get("prompt_tokens"),
        "tokens_out": usage.get("completion_tokens"),
        "usd": cost,
        "seconds": round(time.monotonic() - started, 2),
    }

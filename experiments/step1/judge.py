"""Compare one answer with the reference catalogue, using a second model."""

from __future__ import annotations

import json
import re
from collections.abc import Callable

import prompts

Ask = Callable[[str], dict]
VERDICTS = {"supported", "outdated", "unsupported"}


def parse_object(text: str) -> dict:
    """Read the JSON object from a reply that may wrap it in other text."""
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end < start:
        raise ValueError("reply contains no JSON object")
    value = json.loads(text[start : end + 1])
    if not isinstance(value, dict):
        raise ValueError("reply is not a JSON object")
    return value


def _normal(text: str) -> str:
    return re.sub(r"\W+", " ", text).strip().lower()


def check_points(reply: dict, catalogue: dict, answer: str) -> list[dict]:
    """Reject invented reference ids and quotes that are not in the answer."""
    points = reply["points"]
    for point in points:
        unknown = set(point["matches"]) - set(catalogue)
        if unknown:
            raise ValueError(f"unknown reference ids: {sorted(unknown)}")
        quote = _normal(point["quote"])
        if not quote or quote not in _normal(answer):
            raise ValueError(f"quote is not in the answer: {point['quote'][:60]}")
    return points


def check_source(point: str, source: dict, articles: dict, ask: Ask) -> str:
    """Return the verdict for one cited source.

    An article that does not exist is found without a model. Acts that are not
    in the collection stay "not_checked" and never count as errors.
    """
    act, article = source["act"], str(source["article"]).strip()
    if act not in articles:
        return "not_checked"
    text = articles[act].get(article)
    if text is None:
        return "missing" if article.isdigit() else "not_checked"
    verdict = parse_object(ask(prompts.source(point, act, article, text))["text"])["verdict"]
    if verdict not in VERDICTS:
        raise ValueError(f"unknown verdict: {verdict}")
    return verdict


def judge_with_retry(attempt: Callable[[], list[dict]], attempts: int = 2) -> list[dict] | None:
    """Repeat an unusable judgement once, then give up. Network errors pass through."""
    for _ in range(attempts):
        try:
            return attempt()
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
    return None


def judge_answer(case: dict, catalogue: dict, articles: dict, answer: str, ask: Ask) -> list[dict]:
    reply = parse_object(ask(prompts.judge(case, catalogue, answer))["text"])
    points = check_points(reply, catalogue, answer)
    for point in points:
        for source in point["sources"]:
            source["verdict"] = check_source(point["quote"], source, articles, ask)
    return points

"""Turn judged answers into the measures of step 1. No model is involved."""

from __future__ import annotations

import random
from collections import Counter, defaultdict
from statistics import mean


def score_answer(case: dict, catalogue: dict, points: list[dict]) -> dict:
    """Score one answer. Disputed questions count neither for nor against it."""
    named = {key for point in points for key in point["matches"]}
    disputed = set(case.get("disputed", []))
    expected = set(case["required"]) - disputed
    duties = {key for key in expected if catalogue[key]["kind"] != "recommendation"}
    verdicts = Counter(source["verdict"] for point in points for source in point["sources"])
    checked = sum(verdicts.values()) - verdicts["not_checked"]
    return {
        "recall": len(named & duties) / len(duties),
        "missed": sorted(duties - named),
        "recommendations_named": len(named & (expected - duties)),
        "outside_reference": sum(not point["matches"] for point in points),
        "not_needed_here": sorted(named - expected - disputed),
        "sources_checked": checked,
        "sources_not_checked": verdicts["not_checked"],
        "sources_wrong": verdicts["missing"] + verdicts["unsupported"],
        "sources_outdated": verdicts["outdated"],
    }


def interval(values: list[float], rounds: int = 2000, seed: int = 20261225) -> tuple[float, float]:
    """95 percent bootstrap interval of the mean, resampling whole cases."""
    rng = random.Random(seed)
    means = sorted(mean(rng.choices(values, k=len(values))) for _ in range(rounds))
    return means[int(rounds * 0.025)], means[int(rounds * 0.975) - 1]


def summarise(rows: list[dict]) -> dict:
    """Summarise the rows of one model. Each row has a case, a run and its score.

    Runs are averaged per case first, so that every case weighs the same. An
    answer without a score (cut off, empty or not judged) is reported as invalid.
    """
    per_case: dict[str, list[float]] = defaultdict(list)
    for row in rows:
        if row["score"]:
            per_case[row["case"]].append(row["score"]["recall"])
    scores = [row["score"] for row in rows if row["score"]]
    result = {"answers": len(rows), "invalid": len(rows) - len(scores)}
    if not scores:
        return result
    case_means = [mean(values) for values in per_case.values()]
    checked = sum(s["sources_checked"] for s in scores)
    missed = Counter(key for s in scores for key in s["missed"])
    return result | {
        "recall": mean(case_means),
        "recall_interval": interval(case_means),
        "recall_spread_between_runs": mean(max(v) - min(v) for v in per_case.values()),
        "sources_checked": checked,
        "sources_not_checked": sum(s["sources_not_checked"] for s in scores),
        "wrong_share": sum(s["sources_wrong"] for s in scores) / checked if checked else None,
        "outdated_share": sum(s["sources_outdated"] for s in scores) / checked if checked else None,
        "most_missed": missed.most_common(5),
    }


def agreement(by_hand: list[bool], by_model: list[bool]) -> float:
    """Share of equal decisions between the hand-scored sample and the judge."""
    if len(by_hand) != len(by_model) or not by_hand:
        raise ValueError("both lists need the same, non-zero length")
    return mean(a == b for a, b in zip(by_hand, by_model))

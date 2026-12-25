"""Run step 1: ask the models, judge the answers, write the summary.

Usage: python3 experiments/step1/run.py CONFIG DATA_DIR OUTPUT_DIR

DATA_DIR holds cases.json, catalogue.json and articles.json. Finished answers
are kept, so an interrupted run continues where it stopped, and its earlier
spending counts towards the limit in CONFIG.
"""

from __future__ import annotations

import hashlib
import json
import sys
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import client  # noqa: E402
import judge  # noqa: E402
import prompts  # noqa: E402
import score  # noqa: E402


def read_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def append_row(path: Path, row: dict) -> None:
    with path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(row, ensure_ascii=False) + "\n")


def fingerprint(config: dict, data_dir: Path) -> str:
    """Identify settings, instructions and data, so that runs are never mixed."""
    digest = hashlib.sha256(json.dumps(config, sort_keys=True).encode())
    for text in (prompts.QUESTION, prompts.JUDGE, prompts.SOURCE):
        digest.update(text.encode())
    for name in ("cases.json", "catalogue.json", "articles.json"):
        digest.update((data_dir / name).read_bytes())
    return digest.hexdigest()[:12]


def other_provider(model: client.Model, judges: list[client.Model]) -> client.Model:
    for candidate in judges:
        if candidate.provider != model.provider:
            return candidate
    raise SystemExit(f"no judge from another provider for {model.name}")


def run(config: dict, data_dir: Path, out: Path, send: Callable = client.post_json) -> dict:
    data = {
        name: json.loads((data_dir / f"{name}.json").read_text(encoding="utf-8"))
        for name in ("cases", "catalogue", "articles")
    }
    models = [client.Model(**entry) for entry in config["models"]]
    judges = [client.Model(**entry) for entry in config["judges"]]
    out.mkdir(parents=True, exist_ok=True)
    mark = fingerprint({k: v for k, v in config.items() if k != "limit_usd"}, data_dir)
    calls_path, rows_path = out / "calls.jsonl", out / "answers.jsonl"
    calls, rows = read_rows(calls_path), read_rows(rows_path)
    if any(row["fingerprint"] != mark for row in calls + rows):
        raise SystemExit("OUTPUT_DIR holds results with other settings; use a new directory")
    budget = client.Budget(config["limit_usd"], sum(call["usd"] for call in calls))

    def ask(model: client.Model, purpose: str, prompt: str) -> dict:
        """Ask once and log the call, including the amount of a failed one."""
        before = budget.spent_usd
        entry = {
            "fingerprint": mark,
            "time": datetime.now(UTC).isoformat(timespec="seconds"),
            "purpose": purpose,
            "model": model.name,
        }
        try:
            reply = client.ask(model, prompt, budget, send)
        except client.BudgetExceeded:
            raise
        except Exception as error:
            append_row(
                calls_path,
                entry | {"usd": budget.spent_usd - before, "error": type(error).__name__},
            )
            raise
        append_row(calls_path, entry | reply)
        return reply

    done = {(row["model"], row["case"], row["run"]) for row in rows}
    for model in models:
        # The judge never comes from the provider of the model under test.
        judge_model = other_provider(model, judges)
        for case in data["cases"]:
            for number in range(1, config["runs"] + 1):
                if (model.name, case["id"], number) in done:
                    continue
                answer = ask(model, "answer", prompts.question(case))
                row = {
                    "fingerprint": mark,
                    "model": model.name,
                    "case": case["id"],
                    "run": number,
                    "judge": judge_model.name,
                    "answer": answer["text"],
                    "points": [],
                    "score": None,
                }
                if answer["finish_reason"] == "stop" and answer["text"].strip():
                    points = judge.judge_with_retry(
                        lambda: judge.judge_answer(
                            case,
                            data["catalogue"],
                            data["articles"],
                            answer["text"],
                            lambda prompt: ask(judge_model, "judge", prompt),
                        )
                    )
                    if points is not None:
                        row["points"] = points
                        row["score"] = score.score_answer(case, data["catalogue"], points)
                append_row(rows_path, row)
                rows.append(row)
    summary = {
        "fingerprint": mark,
        "instruction_version": prompts.VERSION,
        "usd": round(budget.spent_usd, 4),
        "models": {
            m.name: score.summarise([r for r in rows if r["model"] == m.name]) for m in models
        },
    }
    (out / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    settings = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(run(settings, Path(sys.argv[2]), Path(sys.argv[3])), indent=2))

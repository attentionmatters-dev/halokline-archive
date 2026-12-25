"""Tests for the measuring program. They use canned replies, never a model."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT))

import client  # noqa: E402
import judge  # noqa: E402
import run  # noqa: E402
import score  # noqa: E402

EXAMPLE = ROOT / "example"
ANSWER = "1. Schulung: Das Personal muss ein ausreichendes Maß an KI-Kompetenz haben (KI-VO Art. 4)."
CATALOGUE = {
    "X1": {"question": "?", "kind": "duty"},
    "X2": {"question": "?", "kind": "duty"},
    "X3": {"question": "?", "kind": "recommendation"},
}


def reply(text, finish="stop"):
    return {
        "model": "canned",
        "choices": [{"message": {"content": text}, "finish_reason": finish}],
        "usage": {"prompt_tokens": 1000, "completion_tokens": 1000},
    }


def paid_model():
    return client.Model("m", "p", "http://x", 10, 10, max_output_tokens=1000)


def point(matches, *verdicts):
    return {"matches": matches, "sources": [{"verdict": v} for v in verdicts]}


class Provider:
    """Stands in for the network: answers, judges and source checks."""

    def __init__(self, finish="stop", fail_at=None):
        self.calls, self.finish, self.fail_at = 0, finish, fail_at

    def __call__(self, url, headers, payload):
        self.calls += 1
        if self.calls == self.fail_at:
            raise TimeoutError
        prompt = payload["messages"][0]["content"]
        if prompt.startswith("Ich bin IT-Leiter"):
            return reply(ANSWER, self.finish)
        if prompt.startswith("Prüfe"):
            return reply('{"verdict": "outdated"}')
        found = {
            "quote": "ein ausreichendes Maß an KI-Kompetenz",
            "matches": ["X1"],
            "sources": [{"act": "KI-VO", "article": "4"}],
        }
        return reply("Ergebnis: " + json.dumps({"points": [found]}))


class BudgetTest(unittest.TestCase):
    def test_paid_call_is_refused_without_budget(self):
        provider = Provider()
        with self.assertRaises(client.BudgetExceeded):
            client.ask(paid_model(), "x", client.Budget(0), provider)
        self.assertEqual(provider.calls, 0)

    def test_failed_call_counts_with_its_worst_case(self):
        budget = client.Budget(1)
        with self.assertRaises(TimeoutError):
            client.ask(paid_model(), "x", budget, Provider(fail_at=1))
        self.assertAlmostEqual(budget.spent_usd, (101 + 1000) * 10 / 1e6)

    def test_successful_call_counts_its_real_usage(self):
        budget = client.Budget(1)
        client.ask(paid_model(), "Prüfe", budget, Provider())
        self.assertAlmostEqual(budget.spent_usd, 0.02)


class JudgeTest(unittest.TestCase):
    def test_rejects_unknown_ids_and_invented_quotes(self):
        for quote, ids in (("Schulung", ["Z9"]), ("steht nicht da", ["X1"]), ("", ["X1"])):
            with self.subTest(quote=quote), self.assertRaises(ValueError):
                points = [{"quote": quote, "matches": ids, "sources": []}]
                judge.check_points({"points": points}, CATALOGUE, ANSWER)

    def test_missing_article_needs_no_model(self):
        articles = {"KI-VO": {"4": {"current": "x"}}}
        for act, article, expected in (
            ("KI-VO", "999", "missing"),
            ("KI-VO", "Anhang III", "not_checked"),
            ("BetrVG", "87", "not_checked"),
        ):
            source = {"act": act, "article": article}
            self.assertEqual(judge.check_source("p", source, articles, self.fail), expected)


class ScoreTest(unittest.TestCase):
    def test_recall_ignores_recommendations_and_disputed_questions(self):
        case = {"required": ["X1", "X2", "X3"], "disputed": ["X2"]}
        result = score.score_answer(case, CATALOGUE, [point(["X1"], "supported", "not_checked")])
        self.assertEqual(result["recall"], 1)
        self.assertEqual((result["sources_checked"], result["sources_not_checked"]), (1, 1))

    def test_repeated_question_counts_once_and_sources_are_separated(self):
        points = [point(["X1"], "missing", "outdated"), point(["X1"]), point([])]
        result = score.score_answer({"required": ["X1", "X2"]}, CATALOGUE, points)
        self.assertEqual((result["recall"], result["missed"]), (0.5, ["X2"]))
        self.assertEqual((result["sources_wrong"], result["sources_outdated"]), (1, 1))
        self.assertEqual(result["outside_reference"], 1)

    def test_every_case_weighs_the_same(self):
        def row(case, recall):
            base = score.score_answer({"required": ["X1"]}, CATALOGUE, [])
            return {"case": case, "score": base | {"recall": recall}}

        rows = [row("a", 1), row("a", 1), row("a", 1), row("b", 0)]
        self.assertEqual(score.summarise(rows)["recall"], 0.5)

    def test_agreement(self):
        self.assertEqual(score.agreement([True, False], [True, True]), 0.5)
        with self.assertRaises(ValueError):
            score.agreement([], [])


class RunTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name)
        self.config = json.loads((EXAMPLE / "config.json").read_text(encoding="utf-8"))

    def test_example_runs_and_a_second_start_asks_nothing(self):
        first, second = Provider(), Provider()
        summary = run.run(self.config, EXAMPLE, self.out, first)
        result = summary["models"]["local-model"]
        self.assertEqual((first.calls, result["answers"], result["recall"]), (9, 3, 0.5))
        self.assertEqual((result["wrong_share"], result["outdated_share"]), (0, 1))
        self.assertEqual(run.run(self.config, EXAMPLE, self.out, second), summary)
        self.assertEqual(second.calls, 0)

    def test_interrupted_run_continues_and_keeps_its_spending(self):
        self.config["limit_usd"] = 100
        for entry in self.config["models"] + self.config["judges"]:
            entry["usd_per_million_output"] = 10
        with self.assertRaises(TimeoutError):
            run.run(self.config, EXAMPLE, self.out, Provider(fail_at=4))
        summary = run.run(self.config, EXAMPLE, self.out, Provider())
        self.assertEqual(summary["models"]["local-model"]["answers"], 3)
        self.assertAlmostEqual(summary["usd"], 9 * 0.01 + 0.04)

    def test_cut_off_answer_is_reported_and_not_scored(self):
        summary = run.run(self.config, EXAMPLE, self.out, Provider(finish="length"))
        self.assertEqual(summary["models"]["local-model"], {"answers": 3, "invalid": 3})

    def test_unusable_judgement_is_repeated_once_then_invalid(self):
        class Broken(Provider):
            def __call__(self, url, headers, payload):
                result = super().__call__(url, headers, payload)
                is_judge = payload["model"] == "judge-model"
                return reply("kein JSON") if is_judge else result

        provider = Broken()
        summary = run.run(self.config, EXAMPLE, self.out, provider)
        self.assertEqual(summary["models"]["local-model"], {"answers": 3, "invalid": 3})
        self.assertEqual(provider.calls, 9)

    def test_changed_settings_are_not_mixed(self):
        run.run(self.config, EXAMPLE, self.out, Provider())
        self.config["runs"] = 4
        with self.assertRaises(SystemExit):
            run.run(self.config, EXAMPLE, self.out, Provider())

    def test_judge_from_the_same_provider_is_refused(self):
        self.config["judges"][0]["provider"] = "local"
        with self.assertRaises(SystemExit):
            run.run(self.config, EXAMPLE, self.out, Provider())


if __name__ == "__main__":
    unittest.main()

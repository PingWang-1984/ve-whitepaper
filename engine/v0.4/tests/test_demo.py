"""Keep the four README examples aligned with actual engine decisions."""
import json
import subprocess
import sys
from datetime import date
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from demo import (run, run_same_record, evaluate_same_record, record,
                  SAME_RECORD_CLAIMS, REFERENCE_DATE)
from engine import evaluate
from language import parse
from determination import PENDING


class ReadmeDemo(TestCase):
    def test_same_quantity_different_coverage(self):
        report = run()
        q = report["query"]
        self.assertEqual((q["item"], q["area"], q["op"], int(q["threshold"])),
                         ("苹果", "中国", ">", 50_000_000))
        a, b, c, _ = report["cases"]
        self.assertEqual(a["records"][0]["quantity"], b["records"][0]["quantity"])
        self.assertEqual((a["state"], a["verdict"], a["proofs"]), (PENDING, None, []))
        self.assertEqual(len(a["ignored"]), 1)
        self.assertEqual((b["verdict"], c["verdict"]), ("假", "真"))

    def test_conflict_keeps_both_sources(self):
        conflict = run()["cases"][-1]
        self.assertEqual((conflict["verdict"], conflict["state"]), (None, "分列"))
        self.assertEqual(len(conflict["proofs"]), 2)
        self.assertEqual({p["locator"]: (p["verdict"], p["reason_code"])
                          for p in conflict["proofs"]},
                         {"row B": ("假", "SCOPED_EXCLUSION"),
                          "row C": ("真", "WITNESSED")})


class SameRecordDemo(TestCase):
    def test_four_claims_share_one_record_and_use_real_evaluator(self):
        with patch("demo.parse", wraps=parse) as parser, \
                patch("demo.evaluate", wraps=evaluate) as evaluator, \
                patch("sources.retrieve", side_effect=AssertionError("offline demo")):
            report = run_same_record()
        self.assertEqual(parser.call_count, 4)
        self.assertEqual(evaluator.call_count, 4)
        for call, claim in zip(parser.call_args_list, SAME_RECORD_CLAIMS):
            self.assertEqual(call.args, (claim, REFERENCE_DATE))
        shared = evaluator.call_args_list[0].args[1][0]
        for call in evaluator.call_args_list:
            self.assertEqual(len(call.args[1]), 1)
            self.assertIs(call.args[1][0], shared)
        self.assertTrue(report["synthetic"])
        self.assertEqual(report["reference_date"], "2025-01-01")
        self.assertEqual(report["record"]["quantity"], 48_000_000)
        self.assertEqual(report["record"]["start"], date(2024, 1, 1))
        self.assertEqual(report["record"]["end"], date(2024, 6, 30))
        cases = report["cases"]
        self.assertEqual([c["claim"] for c in cases], list(SAME_RECORD_CLAIMS))
        self.assertEqual([c["verdict"] for c in cases], ["真", "假", None, None])
        self.assertEqual(cases[0]["proofs"][0]["reason_code"], "WITNESSED")
        self.assertEqual(cases[1]["proofs"][0]["reason_code"], "SCOPED_EXCLUSION")
        self.assertEqual(cases[2]["state"], PENDING)
        self.assertEqual(cases[2]["query"]["threshold"], "50000000")
        self.assertIn("年度指标未完整覆盖目标年度。", cases[2]["ignored"])
        self.assertEqual(cases[3]["query"]["item"], "中国苹果")
        self.assertEqual(cases[3]["query"]["area"], "地球")
        self.assertEqual(cases[3]["state"], PENDING)
        self.assertEqual(cases[3]["reading_status"], "review_required")
        self.assertIn("对象或地点不一致", cases[3]["ignored"][0])
        self.assertEqual([c["reading_status"] for c in cases[:3]], ["parsed"] * 3)
        scenarios = report["illustrative_annual_completions"]["cases"]
        self.assertEqual([s["annual_tonnes"] for s in scenarios], [49_000_000, 51_000_000])
        self.assertEqual([s["comparison_satisfied"] for s in scenarios], [False, True])
        self.assertTrue(all(not s["used_as_evidence"] and s["synthetic"] for s in scenarios))

    def test_record_cannot_transfer_to_other_time_or_object(self):
        a = record("A", date(2024, 6, 30), 48)
        time_case = evaluate_same_record("2023年中国有苹果吗？", a)
        item_case = evaluate_same_record("2024年中国有香蕉吗？", a)
        area_case = evaluate_same_record("2024年日本有苹果吗？", a)
        for case in (time_case, item_case, area_case):
            self.assertEqual((case["verdict"], case["state"], case["proofs"]),
                             (None, PENDING, []))
            self.assertEqual(case["reading_status"], "parsed")
        self.assertIn("记录超出目标时段。", time_case["ignored"])
        self.assertIn("对象或地点不一致", item_case["ignored"][0])
        self.assertIn("对象或地点不一致", area_case["ignored"][0])

    def test_cli_preserves_original_modes_and_exposes_new_fields(self):
        path = Path(__file__).resolve().parents[1] / "demo.py"
        def cli(*args):
            return subprocess.check_output(
                [sys.executable, "-B", "-X", "utf8", str(path), *args], text=True, encoding="utf-8")
        original = cli()
        self.assertIn("A    OPEN", original)
        self.assertIn("B+C  CONFLICT", original)
        old = json.loads(cli("--json"))
        self.assertEqual(set(old), {"claim", "query", "synthetic", "cases"})
        self.assertEqual([c["case"] for c in old["cases"]], ["A", "B", "C", "B+C"])
        new = json.loads(cli("--same-record", "--json"))
        self.assertEqual(new["mode"], "same_record")
        self.assertEqual(new["record"]["quantity"], "48000000")
        self.assertEqual([c["claim"] for c in new["cases"]], list(SAME_RECORD_CLAIMS))
        self.assertEqual([c["verdict"] for c in new["cases"]], ["真", "假", None, None])
        self.assertIn("读法待核", cli("--same-record"))

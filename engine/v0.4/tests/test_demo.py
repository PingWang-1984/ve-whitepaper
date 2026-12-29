"""Keep the four README examples aligned with actual engine decisions."""
from unittest import TestCase

from demo import run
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

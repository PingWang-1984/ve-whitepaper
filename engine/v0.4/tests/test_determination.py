"""Development tests with synthetic material only. No held-out evaluation cases."""
from dataclasses import replace
from decimal import Decimal
from datetime import date, datetime
from itertools import product
import json
from unittest import TestCase

from determination import (Target, Record, decide, lineage, precheck, NOT_ENTERED,
                           SUSPENDED, UNANCHORED, PENDING)
from engine import judge, Observation, evaluate
from language import parse
from sources import CST

DAY = date(2026, 12, 18)
NOW = datetime(2026, 12, 18, 9, 0, tzinfo=CST)
TARGET = Target("甲", "有实际在位者", "甲地", DAY, DAY)
DOC = Record(TARGET, "synthetic:register", "section 1", "全期在位记录审查",
             "按假设，完整记录排除任职实例", "仅限指定区域和当日",
             ("synthetic:original",), coverage="覆盖同一职位全部在位者及完整目标时段",
             sufficient=True)


class SyntheticOffice:
    """Supply the same stipulated exclusion for any role, with no expected answer."""
    def office_exclusion(self, target):
        return replace(DOC, target=target)


class Mapping(TestCase):
    def test_anchor_scope(self):
        # Terms and a physical carrier may be observed independently.
        self.assertEqual(decide(TARGET, anchored=False)["verdict"], UNANCHORED)
        self.assertIsNone(decide(TARGET, anchored=None)["verdict"])
        self.assertEqual(decide(TARGET, anchored=True, existence=None)["state"], PENDING)

    def test_no_false_by_declaration(self):
        for field, value in (("coverage", ""), ("sufficient", None), ("trace", ()),
                             ("basis", ""), ("locator", " "), ("method", ""),
                             ("source", ""), ("limitations", ""), ("sufficient", False)):
            doc = replace(DOC, **{field: value})
            r = decide(TARGET, anchored=True, existence=False, record=doc)
            self.assertEqual((r["state"], r["verdict"]), (PENDING, None), field)
        self.assertIsNone(decide(TARGET, anchored=True, existence=False)["verdict"])

    def test_mismatched_exclusion(self):
        for args in (dict(start=date(2025, 12, 18)), dict(subject="乙"), dict(realm="象征界"),
                     dict(scope="乙地"), dict(relation="有头发")):
            r = decide(replace(TARGET, **args), anchored=True, existence=False, record=DOC)
            self.assertIsNone(r["verdict"])

    def test_sufficient_exclusion_no_witness_needed(self):
        r = decide(TARGET, anchored=True, existence=False, record=DOC)
        self.assertEqual(r["verdict"], "假")
        self.assertIsNone(r["t_observe"])
        self.assertEqual(r["reason_code"], "SCOPED_EXCLUSION")
        self.assertIsNone(decide(TARGET, anchored=True, existence=False, record=DOC,
                                 witnessed=True)["verdict"])

    def test_observation_and_existence_are_distinct(self):
        t = replace(TARGET, subject="光信号", relation="两次传播测量的比较")
        rec = replace(DOC, target=t, method="合成事件记录", basis="两次传播已发生",
                      coverage="", sufficient=None)
        def check(chain=None, witness=False, exists=True, record=rec):
            return decide(t, anchored=True, existence=exists, record=record,
                          witnessed=witness, chain=chain)
        self.assertEqual(check(("假设可追溯合法理",))["verdict"], SUSPENDED)
        self.assertEqual(check(())["verdict"], NOT_ENTERED)
        self.assertIsNone(check()["verdict"])
        self.assertIsNone(check((" ",))["verdict"])
        self.assertIsNone(check(("theory",), exists=None)["verdict"])
        self.assertIsNone(check((), witness=None)["verdict"])
        self.assertIsNone(check(witness=True)["verdict"])
        comparison = replace(rec, observed=NOW.isoformat(), basis="合成对照结果已核实")
        self.assertEqual(check(witness=True, record=comparison)["verdict"], "真")

    def test_privacy(self):
        t = replace(TARGET, realm="观测界")
        r = decide(t, anchored=True, existence=False, record=replace(DOC, target=t))
        self.assertEqual(r["state"], "无权判定")
        self.assertIsNone(r["verdict"])

    def test_negation_placement(self):
        for role in ("法国国王", "甲城实验市市长"):
            for text, answer in (("当今"+role+"是秃头", "假"),
                                 ("如今的"+role+"不是秃头", "假"),
                                 ("当今不存在一位秃头的"+role, "真")):
                r = judge(text, now=NOW, library=SyntheticOffice())
                self.assertEqual(r["verdict"], answer)
                self.assertIsNone(r["atoms"][1]["verdict"])
                json.dumps(r)
                blank = judge(text, now=NOW, library=object())
                self.assertIsNone(blank["verdict"])
                self.assertEqual(blank["state"], PENDING)

    def test_scope_failure_does_not_confer_truth(self):
        class OldOffice:
            def office_exclusion(self, target):
                return replace(DOC, target=replace(target, end=date(2026, 12, 19)))
        r = judge("如今的法国国王是秃头", now=NOW, library=OldOffice())
        self.assertIsNone(r["verdict"])

    def test_lineage(self):
        r = lineage(["X", "X", "Y", None])
        self.assertEqual(r, dict(groups={"X": [0,1], "Y": [2]}, unknown=[3],
                                 independence="UNKNOWN"))

    def test_annual_exclusion_requires_annual_data(self):
        q = parse("2024年中国苹果产量超过5000万吨", DAY)
        partial = Observation(q.item, q.area, q.start, q.start, "实际产量", "模拟",
                              "synthetic:month", "一日数据", "行1",
                              [{"url": "synthetic:source"}], Decimal("6"))
        self.assertEqual(evaluate(q, [partial])[:2], (None, PENDING))

    def test_evidence_path(self):
        q = parse("地球上没有苹果", DAY)
        item = Observation(q.item, q.area, DAY, DAY, "物种观察", "合成",
                           "synthetic:example", "例", "row 1", [{}])
        self.assertIsNone(evaluate(q, [item])[0])


class Precheck(TestCase):
    def test_disconnected_anchor(self):
        graph = {"claim": ("b",), "b": ("claim",)}
        no = {"claim": False, "b": False, "other": True}
        self.assertEqual(precheck("claim", graph, no)["state"], "逻辑无效")
        self.assertEqual(precheck("claim", graph, {})["state"], "待复核")
        r = decide(TARGET, dependencies=graph, anchors={"b": True}, anchored=True)
        self.assertEqual(r["precheck"]["state"], "通过")
        self.assertEqual(r["state"], PENDING)
        self.assertIsNone(r["verdict"])

    def test_other_cycle_still_checked(self):
        graph = {"claim": ("a", "b"), "a": ("claim",), "b": ("b",)}
        r = precheck("claim", graph, {"claim": True, "b": False})
        self.assertEqual(r["cycle"], ["b", "b"])
        self.assertEqual(r["state"], "逻辑无效")

    def test_small_graphs_against_direct_cycle_search(self):
        nodes = tuple("abc")
        def cycles(graph, node, trail):
            if node in trail:
                yield set(trail[trail.index(node):])
                return
            for nxt in graph[node]:
                yield from cycles(graph, nxt, trail+[node])
        for edges in product((0,1), repeat=9):
            graph = {n: tuple(k for j,k in enumerate(nodes) if edges[3*i+j])
                     for i,n in enumerate(nodes)}
            loops = list(cycles(graph, "a", []))
            for checks in product((False, None, True), repeat=3):
                anchors = dict(zip(nodes, checks))
                values = [{anchors[n] for n in loop} for loop in loops]
                expected = ("逻辑无效" if {False} in values else
                            "待复核" if any(True not in v for v in values) else "通过")
                self.assertEqual(precheck("a", graph, anchors)["state"], expected)

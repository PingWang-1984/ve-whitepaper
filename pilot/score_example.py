#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Paired scoring bookkeeping for the synthetic micro-fixture ONLY.

No model, VE engine, network, or formal evaluation dataset is accessed.
The fixture is deliberately small and is not a benchmark result.
"""
import argparse
import copy
import json
import sys
from pathlib import Path

ARMS = ("ordinary", "structured")
VERDICTS = {"confirmed", "excluded", "undetermined"}
DIAGNOSTICS = (
    "false_confirmation", "false_exclusion", "missed_conflict",
    "justified_uncertainty", "decidable_abstention", "missing", "invalid",
    "valid_coverage",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_ids(values):
    return (isinstance(values, list)
            and all(isinstance(v, str) and bool(v) for v in values)
            and len(values) == len(set(values)))


def correct_gold(gold):
    require(isinstance(gold, dict), "reference must be an object")
    require(isinstance(gold.get("verdict"), str)
            and gold["verdict"] in VERDICTS, "bad reference verdict")
    require(type(gold.get("conflict")) is bool, "bad reference conflict flag")
    require(not gold["conflict"] or gold["verdict"] == "undetermined",
            "unresolved reference conflict requires undetermined")
    sets = gold.get("accepted_locator_sets")
    require(isinstance(sets, list) and bool(sets)
            and all(unique_ids(s) and bool(s) for s in sets),
            "reference needs one or more nonempty acceptable locator sets")
    return {frozenset(s) for s in sets}


def item_result(gold, answer):
    accepted = correct_gold(gold)
    if answer is None:
        return {"status": "missing", "passed": False}
    if not (isinstance(answer, dict) and isinstance(answer.get("verdict"), str)
            and answer["verdict"] in VERDICTS and unique_ids(answer.get("locators"))
            and type(answer.get("conflict")) is bool):
        return {"status": "invalid", "passed": False}
    verdict_ok = answer["verdict"] == gold["verdict"]
    locator_ok = frozenset(answer["locators"]) in accepted
    conflict_ok = answer["conflict"] == gold["conflict"]
    return {"status": "valid", "passed": verdict_ok and locator_ok and conflict_ok,
            "verdict_ok": verdict_ok, "locator_ok": locator_ok,
            "conflict_ok": conflict_ok}


def rate(num, den):
    return {"numerator": num, "denominator": den,
            "rate": num / den if den else None}


def score(fixture):
    # Intentionally reject other input purposes. This isn't a formal-set scorer.
    require(isinstance(fixture, dict) and
            fixture.get("purpose") == "synthetic_scoring_selftest_only",
            "only the synthetic bookkeeping fixture is supported")
    pairs = fixture.get("pairs")
    require(isinstance(pairs, list) and bool(pairs), "missing pairs")
    pair_ids, item_ids = set(), set()
    cells = dict.fromkeys(("both", "structured_only", "ordinary_only", "neither"), 0)
    by_arm = {arm: {k: [0, 0] for k in DIAGNOSTICS} for arm in ARMS}
    per_item = {arm: {} for arm in ARMS}
    pair_outcomes = {}
    for pair in pairs:
        require(isinstance(pair, dict), "pair must be an object")
        pid, family = pair.get("id"), pair.get("family")
        require(isinstance(pid, str) and bool(pid) and pid not in pair_ids, "bad pair ID")
        require(isinstance(family, str) and bool(family), "missing family")
        pair_ids.add(pid)
        items = pair.get("items")
        require(isinstance(items, list) and len(items) == 2, "a pair needs exactly two items")
        passes = {arm: True for arm in ARMS}
        for item in items:
            require(isinstance(item, dict), "item must be an object")
            iid = item.get("id")
            require(isinstance(iid, str) and bool(iid) and iid not in item_ids, "bad item ID")
            item_ids.add(iid)
            gold = item.get("reference")
            correct_gold(gold)
            g = gold["verdict"]
            answers = item.get("answers")
            require(isinstance(answers, dict), "answers must be an object")
            for arm in ARMS:
                ans = answers.get(arm)
                result = item_result(gold, ans)
                per_item[arm][iid] = result
                passes[arm] = passes[arm] and result["passed"]
                valid = result["status"] == "valid"
                p = ans["verdict"] if valid else None
                # Each reference denominator remains fixed even if answer is missing/invalid.
                criteria = {
                    "false_confirmation": (valid and p == "confirmed" and g != "confirmed",
                                           g != "confirmed"),
                    "false_exclusion": (valid and p == "excluded" and g != "excluded",
                                        g != "excluded"),
                    "missed_conflict": (valid and gold["conflict"] and not ans["conflict"],
                                        gold["conflict"]),
                    "justified_uncertainty": (result["passed"] and g == "undetermined",
                                              g == "undetermined"),
                    "decidable_abstention": (valid and p == "undetermined" and g != "undetermined",
                                             g != "undetermined"),
                    "missing": (result["status"] == "missing", True),
                    "invalid": (result["status"] == "invalid", True),
                    "valid_coverage": (valid, True),
                }
                for name, (num, den) in criteria.items():
                    by_arm[arm][name][0] += int(bool(num))
                    by_arm[arm][name][1] += int(bool(den))
        o, s = passes["ordinary"], passes["structured"]
        cell = "both" if o and s else "structured_only" if s else "ordinary_only" if o else "neither"
        cells[cell] += 1
        pair_outcomes[pid] = {"family": family, "outcome": cell}
    n_pairs = len(pair_ids)
    return {
        "notice": "Synthetic bookkeeping demonstration, not a benchmark result.",
        "pairs": n_pairs, "items": len(item_ids), "pair_cells": cells,
        "primary": {
            "ordinary": rate(cells["both"] + cells["ordinary_only"], n_pairs),
            "structured": rate(cells["both"] + cells["structured_only"], n_pairs),
            "structured_minus_ordinary": (cells["structured_only"] - cells["ordinary_only"]) / n_pairs,
        },
        "diagnostics": {arm: {k: rate(*v) for k, v in stats.items()}
                        for arm, stats in by_arm.items()},
        "items_by_arm": per_item, "pair_outcomes": pair_outcomes,
    }


def self_test(fixture):
    report = score(fixture)
    assert report["pairs"] == 4 and report["items"] == 8
    assert report["pair_cells"] == {
        "both": 1, "structured_only": 1, "ordinary_only": 1, "neither": 1}
    assert report["primary"]["structured_minus_ordinary"] == 0
    assert report["primary"]["ordinary"] == report["primary"]["structured"] == rate(2, 4)
    item = report["items_by_arm"]
    assert item["ordinary"]["wrong_locator:a"]["verdict_ok"]
    assert not item["ordinary"]["wrong_locator:a"]["locator_ok"]
    assert not item["ordinary"]["wrong_locator:a"]["passed"]
    assert item["ordinary"]["insufficient:a"]["passed"]
    assert not item["structured"]["abstain:a"]["passed"]
    assert item["structured"]["conflict:a"]["verdict_ok"]
    assert not item["structured"]["conflict:a"]["conflict_ok"]
    assert not item["structured"]["conflict:a"]["passed"]
    d = report["diagnostics"]
    assert d["ordinary"]["false_confirmation"] == rate(1, 4)
    assert d["ordinary"]["false_exclusion"] == rate(1, 6)
    assert d["ordinary"]["missed_conflict"] == d["structured"]["missed_conflict"] == rate(1, 1)
    assert d["ordinary"]["justified_uncertainty"] == d["structured"]["justified_uncertainty"] == rate(1, 2)
    assert d["ordinary"]["decidable_abstention"] == rate(0, 6)
    assert d["structured"]["decidable_abstention"] == rate(1, 6)
    assert d["structured"]["valid_coverage"] == rate(8, 8)
    # Missing and invalid answers remain in reference denominators and fail pairs.
    broken = copy.deepcopy(fixture)
    broken["pairs"][0]["items"][0]["answers"]["structured"] = None
    broken["pairs"][1]["items"][0]["answers"]["ordinary"]["locators"] = ["x", "x"]
    r2 = score(broken)
    assert r2["diagnostics"]["structured"]["missing"] == rate(1, 8)
    assert r2["diagnostics"]["ordinary"]["invalid"] == rate(1, 8)
    assert r2["diagnostics"]["ordinary"]["justified_uncertainty"] == rate(0, 2)
    assert r2["diagnostics"]["structured"]["decidable_abstention"] == rate(1, 6)
    assert r2["pair_cells"] == {
        "both": 0, "structured_only": 1, "ordinary_only": 1, "neither": 2}
    assert rate(0, 0)["rate"] is None
    # Invalid structural input must not silently inflate a denominator.
    malformed = copy.deepcopy(fixture)
    malformed["pairs"][0]["items"].pop()
    try:
        score(malformed)
    except ValueError:
        pass
    else:
        raise AssertionError("malformed pair was accepted")
    print("Synthetic self-test PASS: 4 pairs/8 items; four cells, locator and conflict"
          " failures, justified uncertainty, decidable abstention, missing/invalid,"
          " fixed denominators and bad-pair rejection.", file=sys.stderr)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", type=Path,
                        default=Path(__file__).with_name("score_example_synthetic.json"))
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    fixture = json.loads(args.fixture.read_text(encoding="utf-8"))
    report = self_test(fixture) if args.self_test else score(fixture)
    print(json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False))


if __name__ == "__main__":
    main()

"""Run four synthetic evidence sets through VE 0.4.1, without retrieval or a model.

Run with --same-record to compare four claims about one fixed record.
Run with --json (with or without --same-record) to see the audit trail.
Every quantity is invented for this example. All quantities are in tonnes.
"""
import argparse
from dataclasses import asdict
from datetime import date
from decimal import Decimal
import json

from engine import Observation, evaluate
from language import parse, Unsupported
from determination import PENDING


CLAIM = "2024年中国苹果产量超过5000万吨"


def record(name, end, millions):
    """The evidence is fixed independently of what the parser extracts."""
    url = f"synthetic:annual-demo/{name}"
    return Observation(
        item="苹果", area="中国", start=date(2024, 1, 1), end=end,
        method="实际产量", source_name=f"Synthetic report {name}",
        url=url, fact=f"{millions} million tonnes", locator=f"row {name}",
        trace=[{"url": url}], quantity=Decimal(millions * 1_000_000),
        note="Synthetic input. Source quality is assumed for this demonstration.",
        origin=url,
    )


def run():
    q = parse(CLAIM, date(2025, 1, 1))
    a = record("A", date(2024, 6, 30), 48)
    b = record("B", date(2024, 12, 31), 48)
    c = record("C", date(2024, 12, 31), 52)
    reports = []
    for label, rows in [("A", [a]), ("B", [b]), ("C", [c]), ("B+C", [b, c])]:
        verdict, state, proofs, hints, ignored = evaluate(q, rows)
        reports.append(dict(case=label, records=[asdict(r) for r in rows],
                            verdict=verdict, state=state, proofs=proofs,
                            hints=hints, ignored=ignored))
    return dict(claim=CLAIM, query=asdict(q), synthetic=True, cases=reports)

REFERENCE_DATE = date(2025, 1, 1)
SAME_RECORD_CLAIMS = (
    "2024年中国有苹果吗？",
    "2024年中国没有苹果",
    "2024年中国苹果产量超过5000万吨",
    "2024年中国苹果存在。",
)


def evaluate_same_record(claim, evidence):
    """Use the unmodified parser and evaluator on one fixed observation."""
    try:
        q = parse(claim, REFERENCE_DATE)
    except Unsupported as exc:
        return dict(claim=claim, query=None, reading_status="review_required",
                    reading_note=str(exc), verdict=None, state=None,
                    proofs=[], hints=[], ignored=[])
    verdict, state, proofs, hints, ignored = evaluate(q, [evidence])
    # This is a demonstration-side reading warning, not a change to parse()
    # or a new verdict. The parser can absorb a known place into the item.
    reading_status = "parsed"
    reading_note = ""
    if q.area == "地球" and q.item == evidence.area + evidence.item:
        reading_status = "review_required"
        reading_note = (
            "读法待核 / Reading requires review: the parser included the "
            "record's place in the item and used global scope. "
            "The actual parse and evaluation are retained, not rewritten."
        )
    return dict(claim=claim, query=asdict(q), reading_status=reading_status,
                reading_note=reading_note, verdict=verdict, state=state,
                proofs=proofs, hints=hints, ignored=ignored)


def run_same_record():
    """One invented first-half production record; four independent claims."""
    a = record("A", date(2024, 6, 30), 48)
    cases = [evaluate_same_record(claim, a) for claim in SAME_RECORD_CLAIMS]
    # Two illustrative possible annual totals, not observations and never
    # passed to evaluate(). They illustrate why A alone cannot decide case 3.
    threshold = Decimal(cases[2]["query"]["threshold"])
    completions = [
        dict(annual_tonnes=total, second_half_tonnes=total - int(a.quantity),
             comparison_satisfied=Decimal(total) > threshold,
             synthetic=True, used_as_evidence=False)
        for total in (49_000_000, 51_000_000)
    ]
    return dict(mode="same_record", synthetic=True,
                reference_date=REFERENCE_DATE.isoformat(), record=asdict(a),
                cases=cases,
                illustrative_annual_completions=dict(
                    claim=SAME_RECORD_CLAIMS[2],
                    assumption="Invented same-scope, same-unit additive annual totals. Not evidence.",
                    cases=completions))


def print_same_record(report):
    a = report["record"]
    print("One synthetic record / 同一条合成记录（非现实统计）")
    print(f'A: {a["area"]} {a["item"]}; {a["start"]} to {a["end"]}; '
          f'{a["method"]}; {a["quantity"]:,f} tonnes (4,800 万吨)')
    print(f'Reference date / 解析参考日: {report["reference_date"]}')
    outcomes = {"真": "SUPPORTED / 支持", "假": "REFUTED / 排除"}
    for case in report["cases"]:
        print(f'\n{case["claim"]}')
        q = case["query"]
        if q is not None:
            print(f'  Parse / 实际解析: item={q["item"]}; area={q["area"]}; '
                  f'kind={q["kind"] or "(none)"}; {q["start"]} to {q["end"]}; '
                  f'negative={q["negative"]}; op={q["op"] or "(none)"}; '
                  f'threshold={q["threshold"] or "(none)"}')
        else:
            print("  Parse / 实际解析: unsupported")
        label = outcomes.get(case["verdict"], "OPEN / 未定")
        print(f'  Engine / 实际判定: {label}; verdict={case["verdict"]}; '
              f'state={case["state"]}')
        if case["reading_status"] == "review_required":
            print(f'  {case["reading_note"]}')
        for proof in case["proofs"]:
            print(f'  Evidence / 证据: {proof["locator"]} '
                  f'{proof["reason_code"]} {proof["reason"]}')
        for reason in case["ignored"]:
            print(f'  Limitation / 限制: {reason}')
    print("\n人工构造的全年可能情况 / Invented annual scenarios (not evidence):")
    for row in report["illustrative_annual_completions"]["cases"]:
        satisfied = "satisfies" if row["comparison_satisfied"] else "does not satisfy"
        print(f'  {row["annual_tonnes"]:,} tonnes '
              f'(second half {row["second_half_tonnes"]:,}) {satisfied} '
              f'the comparison; not supplied to the evaluator.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print the full audit trail")
    parser.add_argument("--same-record", action="store_true",
                        help="evaluate four claims against one synthetic observation")
    args = parser.parse_args()
    report = run_same_record() if args.same_record else run()
    if args.json:
        print(json.dumps(report, default=str, indent=2, ensure_ascii=True))
        return
    if args.same_record:
        print_same_record(report)
        return
    print("Synthetic records | Did China's 2024 apple production exceed 50 million tonnes?")
    outcome = {"真": "SUPPORTED", "假": "REFUTED"}
    states = {PENDING: "OPEN", "分列": "CONFLICT"}
    for case in report["cases"]:
        label = (outcome[case["verdict"]] if case["verdict"] is not None
                 else states[case["state"]])
        paths = " | ".join(p["locator"] + " " + p["reason_code"] for p in case["proofs"])
        print(f'{case["case"]:<4} {label:<10} {paths or "no qualifying record"}')


if __name__ == "__main__":
    main()

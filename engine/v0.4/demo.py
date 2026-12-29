"""Run four synthetic evidence sets through VE 0.4.1, without retrieval or a model.

Run with --json to see the original paths and rejected-record explanations.
Every quantity is invented for this example. All quantities are in tonnes.
"""
import argparse
from dataclasses import asdict
from datetime import date
from decimal import Decimal
import json

from engine import Observation, evaluate
from language import parse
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print the full audit trail")
    args = parser.parse_args()
    report = run()
    if args.json:
        print(json.dumps(report, default=str, indent=2, ensure_ascii=True))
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

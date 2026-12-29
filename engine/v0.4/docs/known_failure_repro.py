# SPDX-License-Identifier: AGPL-3.0-only
"""Offline, synthetic reproductions of three known VE 0.4.1 failure paths.
Run from the repository root: python -B -X utf8 engine/v0.4/docs/known_failure_repro.py
The expected column describes what the stipulated evidence warrants. The actual
column is the software output, not a claim about any real report or species.
No network, model, credentials, or writes are required.
"""
import json
import sys
from datetime import datetime
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path.cwd() / "engine" / "v0.4"))
import sources
from sources import Source, Unavailable, CST, digest
from engine import judge
from language import parse

class SyntheticSource:
    def __init__(self, case):
        self.case = case

    def get(self, url, hours=24, refresh=False):
        if self.case == "annual" and url.endswith("/banana-production.csv"):
            body = "Entity,Code,Year,Bananas - Production (tonnes)\nJapan,JPN,2023,1234\n"
        elif self.case in ("current", "history", "hypothetical") and url.endswith("/index.html"):
            body = '<a href="./202509/t20250930_77.html" title="2025年9月全市果品产销信息">synthetic</a>'
        elif self.case in ("current", "history", "hypothetical") and url.endswith("t20250930_77.html"):
            context = {
                "current": "2025年果季本期实际取得如下结果。",
                "history": "2025年果季本期数据尚未取得。以下为2024年果季历史数据。",
                "hypothetical": "2025年果季暂无实际数据。以下仅是数值假设，并非实测。",
            }[self.case]
            body = "2025年9月全市果品产销信息。" + context + "猕猴桃现收现销2.40万吨，占总量的一部分。入库0.80万吨。"
        elif self.case in ("live", "dead", "absent") and "wbsearchentities" in url:
            body = json.dumps({"search": [{"id": "Q987654", "match": {"text": "合成鳍兽"}}]})
        elif self.case in ("live", "dead", "absent") and "EntityData" in url:
            props = {"P31": "Q16521", "P105": "Q7432", "P846": "4321", "P225": "Fictus pinnatus"}
            body = json.dumps({"entities": {"Q987654": {
                "labels": {"zh": {"value": "合成鳍兽"}},
                "claims": {p: [{"mainsnak": {"datavalue": {"value": v}}}] for p, v in props.items()}
            }}})
        elif self.case in ("live", "dead", "absent") and "api.gbif.org" in url:
            remarks = {
                "live": "2025年7月14日，当场看到一个活体，正在活动。",
                "dead": "仅观察2019年死亡并保存至今的遗骸，当日未见活体。",
                "absent": "仅有未出现记录，无个体。",
            }[self.case]
            row = dict(
                occurrenceStatus="ABSENT" if self.case == "absent" else "PRESENT",
                basisOfRecord="HUMAN_OBSERVATION", species="Fictus pinnatus", speciesKey=4321,
                kingdom="Animalia", individualCount=0 if self.case == "absent" else 1,
                countryCode="JP", key=9977, eventDate="2025-07-14", occurrenceRemarks=remarks,
            )
            body = json.dumps({"results": [row]}, ensure_ascii=False)
        else:
            raise Unavailable("synthetic fixture has no such source")
        return Source(url, body, "2026-12-18T12:00:00+08:00", digest(body.encode()), "synthetic fixture")

def probe(group, case, text, now, expected, parse_polarity=False):
    result = judge(text, library=SyntheticSource(case), model=False, now=now)
    row = {
        "group": group, "case": case, "claim": text,
        "expected": expected, "actual": result["verdict"],
        "mismatch": result["verdict"] != expected,
        "state": result["state"], "reason_code": result.get("reason_code"),
    }
    if parse_polarity:
        row["parse_negative"] = parse(text, now.date()).negative
    print(json.dumps(row, ensure_ascii=False))

def main():
    print("SYNTHETIC ONLY / 合成材料；null 表示材料不足，非判假。")
    with patch.object(sources, "retrieve", side_effect=AssertionError("network disabled")), \
         patch.object(sources, "urlopen", side_effect=AssertionError("network disabled")):
        d1 = datetime(2025, 1, 1, 12, tzinfo=CST)
        for s, expected in [
            ("日本从未有香蕉这种水果", "假"),
            ("日本从未有过香蕉这种水果", "假"),
            ("日本有香蕉这种水果", "真"),
            ("日本没有香蕉这种水果", "假"),
        ]:
            probe("C1", "annual", s, d1, expected, True)
        d2 = datetime(2025, 12, 20, 12, tzinfo=CST)
        for case, yes, no in [("current", "真", "假"), ("history", None, None), ("hypothetical", None, None)]:
            probe("C2", case, "2025年中国有猕猴桃吗？", d2, yes)
            probe("C2", case, "2025年中国没有猕猴桃", d2, no)
        d3 = datetime(2026, 12, 18, 12, tzinfo=CST)
        for case, expected in [("live", "假"), ("dead", None), ("absent", None)]:
            probe("C3", case, "2024年合成鳍兽灭绝", d3, expected)

if __name__ == "__main__":
    main()

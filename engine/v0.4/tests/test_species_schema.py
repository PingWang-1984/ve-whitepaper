# SPDX-License-Identifier: AGPL-3.0-only
"""Offline regression for malformed species-source JSON, no real queries."""
import json
from datetime import datetime
from unittest import TestCase
from unittest.mock import patch

from engine import judge
from sources import CST, Source, Unavailable, digest

NOW = datetime(2026, 12, 18, 12, tzinfo=CST)
CLAIMS = ("2025年日本有合成鳍兽吗", "2024年合成鳍兽灭绝")

class SpeciesFixture:
    def __init__(self, zone=None, modify=None):
        self.zone = zone
        self.modify = modify
    def get(self, url, hours=24, refresh=False):
        if "wbsearchentities" in url:
            zone = "search"
            data = {"search":[{"id":"Q987654","match":{"text":"合成鳍兽"}}]}
        elif "EntityData" in url:
            zone = "entity"
            props = {"P31":"Q16521","P105":"Q7432","P846":"4321","P225":"Fictus pinnatus"}
            data = {"entities":{"Q987654":{"labels":{"zh":{"value":"合成鳍兽"}},
                    "claims":{p:[{"mainsnak":{"datavalue":{"value":v}}}] for p,v in props.items()}}}}
        elif "api.gbif.org" in url:
            zone = "occurrence"
            data = {"results":[dict(occurrenceStatus="PRESENT",basisOfRecord="HUMAN_OBSERVATION",
                  species="Fictus pinnatus",speciesKey=4321,kingdom="Animalia",individualCount=1,
                  countryCode="JP",key=9977,eventDate="2025-07-14",occurrenceRemarks="合成活体对照")]}
        else:
            raise Unavailable("synthetic only")
        if zone == self.zone:
            self.modify(data)
        body=json.dumps(data,ensure_ascii=False)
        return Source(url,body,"2026-12-18T12:00:00+08:00",digest(body.encode()),"synthetic")

def put(field, value):
    return lambda p: p.update({field:value})
def row(field, value):
    return lambda p: p["results"][0].update({field:value})
def taxon(field, value):
    return lambda p: p["entities"]["Q987654"].update({field:value})

class SpeciesSourceSchema(TestCase):
    def run_claim(self, claim, lib):
        with patch("sources.retrieve",side_effect=AssertionError("network disabled")), \
             patch("sources.urlopen",side_effect=AssertionError("network disabled")):
            return judge(claim,library=lib,model=False,now=NOW)

    def test_malformed_source_does_not_decide_or_raise(self):
        cases = [
            ("search null","search",put("search",None)),
            ("search object","search",put("search",{})),
            ("search id null","search",lambda p:p["search"][0].update(id=None)),
            ("search mixed malformed identity","search",lambda p:p["search"].append(None)),
            ("search row null","search",put("search",[None])),
            ("search match null","search",lambda p:p["search"][0].update(match=None)),
            ("entity null","entity",lambda p:p["entities"].update(Q987654=None)),
            ("entity claims null","entity",taxon("claims",None)),
            ("entity labels null","entity",taxon("labels",None)),
            ("taxon claim list null","entity",lambda p:p["entities"]["Q987654"]["claims"].update(P31=None)),
            ("taxon claim row null","entity",lambda p:p["entities"]["Q987654"]["claims"].update(P31=[None])),
            ("taxon mixed malformed identity","entity",lambda p:p["entities"]["Q987654"]["claims"]["P31"].append(None)),
            ("taxon aliases null row","entity",taxon("aliases",{"zh":[None]})),
            ("results null","occurrence",put("results",None)),
            ("results object","occurrence",put("results",{})),
            ("occurrence row null","occurrence",put("results",[None])),
            ("issues null","occurrence",row("issues",None)),
            ("issues element null","occurrence",row("issues",[None])),
            ("issues string","occurrence",row("issues","TAXON_MATCH_HIGHERRANK")),
            ("country object","occurrence",row("countryCode",{"bad":"JP"})),
            *[("count "+repr(v),"occurrence",row("individualCount",v)) for v in (0,"0","1",-1,True,None,1.0)],
        ]
        for name,zone,modify in cases:
            for claim in CLAIMS:
                with self.subTest(case=name,claim=claim):
                    got=self.run_claim(claim,SpeciesFixture(zone,modify))
                    self.assertIsNone(got["verdict"])
                    self.assertFalse(got["proofs"])

    def test_valid_and_optional_fields_preserved(self):
        # This preserves existing entry-point behavior, not a claim that
        # ordinary occurrence metadata proves a living witness (C3).
        for fixture in (SpeciesFixture(),SpeciesFixture("occurrence",lambda p:p["results"][0].pop("individualCount")),
                        SpeciesFixture("occurrence",row("issues",[])),
                        SpeciesFixture("occurrence",lambda p:p["results"].insert(0,None)),
                        SpeciesFixture("entity",lambda p:p["entities"]["Q987654"]["claims"]["P31"].append({"mainsnak":{"snaktype":"novalue"}})),
                        SpeciesFixture("entity",lambda p:p["entities"]["Q987654"]["claims"].update(P123456=None))):
            for claim,expected in zip(CLAIMS,("真","假")):
                with self.subTest(case=fixture.zone,claim=claim):
                    self.assertEqual(self.run_claim(claim,fixture)["verdict"],expected)
        for claim in CLAIMS:
            with self.subTest(claim=claim):
                result=self.run_claim(claim,SpeciesFixture("occurrence",row("issues",["TAXON_MATCH_HIGHERRANK"])))
                self.assertIsNone(result["verdict"])

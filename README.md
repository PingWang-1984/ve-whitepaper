# VE · Veritas Enuntiationis

[中文首页](README.zh-CN.md) · [Run](#run-the-demo) · [Evidence & limits](#evidence-and-limits) · [Read the whitepaper](#papers-and-software) · [Support the research](#support-the-research)

## What can one observation establish?

Suppose a report records actual apple production in China: **48 million tonnes, January–June 2024**. This record is synthetic, not a real agricultural statistic. For this demo, assume the supplied report is reliable and the quantities use the same units.

- **SUPPORTED** · “Were there apples in China in 2024?” At least one physical instance existed during the recorded period.
- **REFUTED** · “There were no apples in China in 2024.” An instance in that period excludes the stated absence.
- **OPEN** · “China's 2024 apple production exceeded 50 million tonnes.” The record covers only half the year. Annual totals of 49 or 51 million tonnes both fit the record. These are invented possibilities, not evidence.
- **READING REVIEW · OPEN** · “2024年中国苹果存在。” One reading is “Apples existed in China in 2024”; another treats “Chinese apples” as a category or name. Actual parse: item `中国苹果`, area `地球` (“Earth”). The reading needs review; no verdict and no silent rewrite.

VE is an open research project by [P. Wang](https://github.com/PingWang-1984). It asks how a machine can connect a claim to evidence with the right object, relationship, scope and time, without turning insufficient evidence into a false verdict.

## Run the demo

Python 3.10+ and the standard library. Clone **main** to get the current demo; it runs offline without a model, account or API key.

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper
python -B -X utf8 engine/v0.4/demo.py --same-record
```

Inspect the actual parses, verdicts, rejected evidence and source paths:

```sh
python -B -X utf8 engine/v0.4/demo.py --same-record --json
```

The same synthetic record goes through the published [parser](engine/v0.4/language.py) and [evaluator](engine/v0.4/engine.py) for all four claims. The reading-review flag reports the actual parsing mismatch; it does not replace the engine's verdict.

### Previous coverage example: one number, different evidence

![Synthetic example. A half-year figure of 48 million tonnes leaves the annual claim open. Full-year figures of 48 and 52 million refute and support it respectively. With both annual reports, VE keeps both paths.](engine/v0.4/docs/coverage.svg)

```sh
python -B -X utf8 engine/v0.4/demo.py
```

```text
A    OPEN       no qualifying record
B    REFUTED    row B SCOPED_EXCLUSION
C    SUPPORTED  row C WITNESSED
B+C  CONFLICT   row B SCOPED_EXCLUSION | row C WITNESSED
```

A, B and C are invented reports. With B and C together, the engine retains both contradictory paths and leaves the combined verdict unset. Add `--json` for the complete audit trail.

## Evidence and limits

[Evidence interpretation and failure cases](engine/v0.4/docs/evidence.md) explain what this software check does and does not establish.

- **Evidence is supplied.** Both demos start with structured observations and assume their trustworthiness. Identifying the correct date, measure, event and source from arbitrary prose is a separate task. A reviewer or source adapter must substantiate the evidence and any claim of sufficient coverage or external anchoring; the engine checks applicability, not universal authenticity or independence.
- **Formal regression.** [Direct cycle-search tests](engine/v0.4/tests/test_determination.py) compare the precheck against all **13,824** three-node graph and anchor-status combinations with a fixed root. This is a finite software regression on supplied graphs, not empirical validation of real arguments or a measure of accuracy.
- **Open problems.** The engine covers selected Chinese claim types. It cannot reliably enumerate every reading of a compound sentence or recover a distinction that was lost in the input. See [two indistinguishable encodings with opposite answers](RESEARCH.md#english).

From the repository root, reproduce the tests:

```sh
cd engine/v0.4
python -B -m unittest discover -s tests -v
```

**Verification status for this main-branch update:** demo tests 5/5 and historical Engine 0.1 tests 19/19 passed; translation-sync structural checks passed (not a linguistic accuracy assessment). The clean Linux baseline passed 49/54, and the updated suite passed 52/57 with the same five pre-existing meaning-test failures associated with Windows-based simplified/traditional Chinese conversion. The updated Windows suite passed all 57 tests on Python 3.10 and 3.12 in the [GitHub Actions verification run](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52527835572). These are software test counts, not a benchmark of truth judgment on unseen claims.

Run `python app.py` in the same directory for the experimental Chinese web interface. **Live lookups can send query terms to external services.** Use public or synthetic examples and see the [privacy and coverage notes](engine/v0.4/README.md#english).

## The research question

Imagine an observer who always faces north. A stone on their left is always west. What observation could separate “left” from “west”? Leave the stone in place and turn south.

VE studies what distinctions are lost when observations are compressed into words and rules, and what additional observations would discriminate between compatible explanations. The long-term goal is a system that can identify missing distinctions even when its current interpretation is wrong. It also distinguishes a recorded report, the event it refers to, and a person's own experience. The prototype is only a partial implementation of these research questions.

## Papers and software

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22899298.svg)](https://doi.org/10.5281/zenodo.22899298)

[简体中文 · 原文](whitepaper/zh-CN.md) · [繁體中文](whitepaper/zh-TW.md) · [English](whitepaper/en.md) · [Français](whitepaper/fr.md) · [Español](whitepaper/es.md)

- **Current main:** [Whitepaper 1.1.2](whitepaper/) · [revision notes](whitepaper/releases/v1.1.2.md#english) · [five-language PDF and Markdown](whitepaper/releases/v1.1.2/) · [Engine 0.4.1 source and guide](engine/v0.4/) · [translation workflow](whitepaper/README.md#sync).
- **Historical archive:** [Engine 0.4.1 ZIP](whitepaper/releases/v1.1.2/VE-Engine-0.4.1.zip) is unchanged and does not contain `demo.py`. Use main for the demonstration.
- **Latest formal GitHub release:** [v1.1.1 / Engine 0.4.0](https://github.com/PingWang-1984/ve-whitepaper/releases/tag/v1.1.1), with verified [version DOI 10.5281/zenodo.25331081](https://doi.org/10.5281/zenodo.25331081). The [concept DOI 10.5281/zenodo.22899298](https://doi.org/10.5281/zenodo.22899298) covers the version family; neither DOI identifies the newer contents of main.
- [Historical Engine 0.1 desktop and batch tools](engine/README.md) · [Report a reproducible counterexample](https://github.com/PingWang-1984/ve-whitepaper/issues).

The Simplified Chinese text is authoritative; the four other editions are translations. Structural alignment is checked, but translation meaning still needs human review. See [citation metadata](CITATION.cff). Cite the whitepaper by version and section; for software results, include the commit, environment and test command.

## Support the research

**Seeking small research grants, compute and independent review** for Chinese annotation, a bounded inference experiment and external reproduction.

The [proposed pilot](PILOT.md) asks a question that can fail: with the same model, initial answer, evidence and inference budget, does explicitly checking evidence attribution reduce errors beyond an ordinary review? The structured-prompt pilot has not yet run. A [synthetic scorer self-test](pilot/score_example.py) is available: four invented pairs (eight items), with one pair in each outcome cell and a zero difference by construction. This is a software check, not a model evaluation. From the repository root:

```sh
python -B pilot/score_example.py --self-test
```

If improved results cannot be reproduced, or fewer errors merely come from declining more decidable cases, we will revise before scaling. Negative findings belong in the record.

[Review the pilot plan](PILOT.md) · [Discuss research collaboration](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot&body=Organization%20or%20research%20group%3A%20%0AProposed%20collaboration%3A%20%0APublic%20program%20link%20%28optional%29%3A%20%0A%0APlease%20keep%20confidential%20details%20out%20of%20this%20public%20issue.). This is a public discussion channel; avoid private details. Support would fund the test, not guarantee a positive result.

## Licensing

| Material | License | Commercial use |
| --- | --- | --- |
| [VE Engine](engine/) including its tests, examples and guides; [pilot scoring software](pilot/score_example.py) and its [synthetic fixture](pilot/score_example_synthetic.json) | [GNU AGPL v3 only](engine/LICENSE) | Permitted under the AGPL. [Alternative terms](engine/LICENSING.md) are available by separate written agreement where rights permit. |
| [Translation tools](whitepaper/tools/) and launcher | [GNU AGPL v3 only](engine/LICENSE) | Permitted under the AGPL. |
| Whitepaper, glossary and theoretical appendices | [CC BY-SA 4.0](LICENSE) | Permitted under CC BY-SA. See [commercial licensing for the documents](COMMERCIAL.md) if different terms are needed. |

The [Academic Use Agreement](Academic-Use-Agreement.md) provides an additional permission for qualifying academic uses of the theoretical documents. The root license and document agreements do not govern the software and accompanying examples listed under the AGPL above.

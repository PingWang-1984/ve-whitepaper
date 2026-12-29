# VE · Veritas Enuntiationis

[中文首页](README.zh-CN.md) · [Run the demo](#run-the-demo) · [Research plan](PILOT.md) · [Whitepaper](whitepaper/en.md) · [Downloads](whitepaper/releases/v1.1.2/)

**When does a source justify saying that a claim is false?**

A report says **48 million tonnes**. If it covers six months, the annual total could still exceed 50 million. If it covers the full year, the very same number rules that out. A citation checker could find the correct number in both reports and still miss the difference.

VE is an open research project by [P. Wang](https://github.com/PingWang-1984). It studies how a machine can trace a sentence back to the observation that would support or refute it, and explain what remains unknown.

![Synthetic example. A half-year figure of 48 million tonnes leaves the annual claim open. Full-year figures of 48 and 52 million refute and support it respectively. With both annual reports, VE keeps both paths.](engine/v0.4/docs/coverage.svg)

A, B and C are **invented reports**. With B and C together, the engine retains each source and its verdict. It leaves the combined verdict unset.

**Seeking research support** for a paired evaluation of evidence attribution in Chinese. [What a grant would test](PILOT.md) · [Discuss a partnership](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot&body=Organization%20or%20research%20group%3A%20%0AProposed%20collaboration%3A%20%0APublic%20program%20link%20%28optional%29%3A%20%0A%0APlease%20keep%20confidential%20details%20out%20of%20this%20public%20issue.)

## Run the demo

Python 3.10+ and the standard library. After cloning, the demo runs offline without a model, account or API key.

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper
python engine/v0.4/demo.py
```

```text
A    OPEN       no qualifying record
B    REFUTED    row B SCOPED_EXCLUSION
C    SUPPORTED  row C WITNESSED
B+C  CONFLICT   row B SCOPED_EXCLUSION | row C WITNESSED
```

Add `--json` to inspect the parsed claim, dates, rejected evidence and individual paths. The [demo](engine/v0.4/demo.py) passes a Chinese sentence and structured fixtures to the published [parser](engine/v0.4/language.py) and [evaluator](engine/v0.4/engine.py). It assumes the reports are trustworthy. Extracting dates from arbitrary prose is a separate research problem.

## What can a reviewer verify?

| Question | Public evidence | Limit |
| --- | --- | --- |
| Can a missing record turn into a false verdict? | [Tests for missing coverage, wrong dates and incomplete evidence](engine/v0.4/tests/test_determination.py) | The adapter or reviewer must still justify completeness. |
| Can a circular argument bypass an external check? | [A direct cycle search](engine/v0.4/tests/test_determination.py#L139) checks the [precheck](engine/v0.4/determination.py) on all **13,824** three-node graph and anchor combinations with a fixed root. | The graph and external evidence status are supplied. Real source independence remains open. |
| Can stronger reasoning recover a lost distinction? | [Two cases have the same three recorded features but opposite answers.](RESEARCH.md#english) | Any deterministic rule reading only those features must fail on at least one case. |

To reproduce the **54 regression tests** on this branch, run from the repository root:

```sh
cd engine/v0.4
python -m unittest discover -s tests -v
```

The suite checks software behavior on fixed cases. It does not estimate accuracy on unseen claims. For the Chinese web interface, run `python app.py` in the same directory. **Live lookups can send terms to external services.** Use public examples and read the [privacy and coverage notes](engine/v0.4/README.md#english).

## The research question

Imagine an observer who always faces north. A stone on their left is always west. **What observation could separate “left” from “west”?** Leave the stone in place and turn south.

This is the starting point of VE. People compress observations into words and rules. A judgment depends on whether that compression preserved the distinction the question needs. The long-term goal is for a system to propose the next discriminating observation, even when the researcher and the model share a mistaken assumption.

The current engine handles selected Chinese claim types. It cannot reliably discover every reading of a compound sentence or establish that two publications come from independent observations. Our [proposed pilot](PILOT.md) asks whether explicit evidence checks reduce errors beyond an ordinary second review at the same inference budget.

## Papers and software

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22899298.svg)](https://doi.org/10.5281/zenodo.22899298)

[简体中文 · 原文](whitepaper/zh-CN.md) · [繁體中文](whitepaper/zh-TW.md) · [English](whitepaper/en.md) · [Français](whitepaper/fr.md) · [Español](whitepaper/es.md)

- [Whitepaper 1.1.2](whitepaper/) · [Revision notes and negation scope](whitepaper/releases/v1.1.2.md#english) · [PDF and Markdown](whitepaper/releases/v1.1.2/) · [Translation workflow](whitepaper/README.md#sync)
- [Engine 0.4.1](engine/v0.4/) · [Earlier desktop and batch tools](engine/README.md) · [Report a counterexample](https://github.com/PingWang-1984/ve-whitepaper/issues)
- Cite the whitepaper by version and section. For software results, include the commit and test command. The demo and its two tests are additions on `main` after the 0.4.1 release archive.

## Licensing

| Material | License | Commercial use |
| --- | --- | --- |
| [VE Engine](engine/) including its tests, examples and guides | [GNU AGPL v3 only](engine/LICENSE) | Permitted under the AGPL. [Alternative terms](engine/LICENSING.md) are available by separate written agreement where rights permit. |
| [Translation tools](whitepaper/tools/) and launcher | [GNU AGPL v3 only](engine/LICENSE) | Permitted under the AGPL. |
| Whitepaper, glossary and theoretical appendices | [CC BY-SA 4.0](LICENSE) | Permitted under CC BY-SA. See [commercial licensing for the documents](COMMERCIAL.md) if different terms are needed. |

The [Academic Use Agreement](Academic-Use-Agreement.md) provides an additional permission for qualifying academic uses of the theoretical documents. The root license and document agreements do not govern the software under `engine/`.

# VE · Veritas Enuntiationis

**VE studies what evidence establishes and what remains open.**

[中文首页](README.zh-CN.md) · [Run the prototype](#run-the-demo) · [Evidence & limits](#evidence-and-limits) · [Whitepaper](#papers-and-software) · [Support the research](#support-the-research)

## Can a real video prove today's snowfall?

*Thought experiment, not software output.* A Beijing street video says “Filmed today, 8 a.m.” Original footage and records establish actual snowfall there last year.

- **Supported:** snow fell there during last year's recording.
- **Refuted:** this video was filmed at 8 a.m. today.
- **Open (insufficient evidence):** whether snow was falling there at 8 a.m. today.

The footage fits snow or no snow today. Check applicable evidence for that place/time; missing records do not prove absence.

*Prototype: selected Chinese claims and structured evidence.*

## What is VE?

VE (Veritas Enuntiationis) is an open research framework and experimental software project by [P. Wang](https://github.com/PingWang-1984). A claim being true is distinct from our being able to establish its truth now. Search retrieves material, logic assesses inference, and language models help interpret text. VE studies how to make judgments accountable to reviewable evidence.

- **Identify the referent:** fix the entity, relation, domain, scope and time.
- **Assess the evidence:** distinguish applicable positive grounds, sufficient grounds for exclusion and insufficient material. Source independence and circularity also need checking.
- **Separate domains:** the Entity domain (publicly testable physical and theoretical entities and relations), Symbolic domain (symbolic contents and rules), and Observational domain (first-person experience) have separate judgments, not one combined verdict. A screen displaying an image, the meaning of its caption, the actual snowfall and your experience of viewing it are distinct questions. An outside observer can check your report and related public evidence, not confirm your experience on your behalf. The Real is the remainder the three cannot exhaust.

A missing search result does not establish absence. Keep conflicting paths separate and unresolved conditions open. See [chapters 6–7 and Appendix A](whitepaper/en.md) and the [original screen/event example](https://github.com/PingWang-1984/ve-whitepaper/blob/b58d2505e139d062cfdbc3042747daf9439fa510/whitepaper/zh-CN.md#L1117-L1119).

## The research question

An observer faces north and always marks a stone to their west with a symbol. Does it mean “left” or “west”? Ten thousand identical observations cannot distinguish the two.

The observer stands between an eastern and western stone. Write down both predictions, then have them face south without moving the stones. If the symbol means “left”, they will mark the eastern stone; if it means “west”, the western one.

**Seek new observations that distinguish competing explanations so that reality can correct a rule.** This is a long-term research direction, not an existing general capability of the prototype. Other explanations may fit. See [the research note on observation and rules](RESEARCH.md#english).

[Research plan and concrete deliverables](#support-the-research) · [Run the current prototype](#run-the-demo)

## Run the demo

The public Engine **0.4.1** is a limited research prototype for selected Chinese claim types and evidence paths. Given structured records, it checks selected entity, scope, time and evidence conditions and retains supporting, excluding, unresolved and conflicting paths. It cannot understand arbitrary sentences or videos or authenticate every source independently.

Python 3.10+ and standard library. Clone main; offline demo requires no account, model or API key:

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper
python -B -X utf8 engine/v0.4/demo.py --same-record
```

Actual synthetic output: one half-year record supports existence, refutes absence and leaves an annual threshold open; the fourth claim has a parsing mismatch: the demo adds a reading-review warning and the engine leaves the verdict unset, with the existence check incomplete. Source reliability is stipulated, not authenticated. Run `python -B -X utf8 engine/v0.4/demo.py --same-record --json` to inspect actual parses, paths and limits.

[Walk through the synthetic demo and actual output](engine/v0.4/docs/demo-walkthrough.md#english) · [Evidence interface and failure boundaries](engine/v0.4/docs/evidence.md#english) · [Local interface](engine/v0.4/README.md#english) (live lookups may send query terms to external services; use public or fictional inputs only).

## Evidence and limits

- A finite software regression covers **13,824** three-node graph and anchor-status combinations for reachable-cycle checks. This is not an authentication of actual scientific arguments.
- [Public CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52528752995) at commit b58d2505: Windows Python 3.10 / 3.12 each 57/57; Linux 52/57 (five known meaning-test failures); historical suite 19/19. These are not accuracy rates on unseen claims.
- The prototype can still misread negation, misattribute a record's event time or factual status, or mistake evidence of occurrence for evidence of a living individual ([offline synthetic review](engine/v0.4/docs/demo-walkthrough.md#known-failure-paths-offline-synthetic-review)). Adapters or reviewers must substantiate records. No universal truth authentication, shared truth database or operational truth hypergraph exists in this prototype.
- [Report reproducible counterexamples](https://github.com/PingWang-1984/ve-whitepaper/issues) or read the [review method and implemented scope](engine/v0.4/docs/evidence.md#english).

## Papers and software

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22899298.svg)](https://doi.org/10.5281/zenodo.22899298)

[简体中文 · Original](whitepaper/zh-CN.md) · [繁體中文](whitepaper/zh-TW.md) · [English](whitepaper/en.md) · [Français](whitepaper/fr.md) · [Español](whitepaper/es.md)

- **Current main:** [Whitepaper 1.1.2](whitepaper/) · [revision notes](whitepaper/releases/v1.1.2.md#english) · [five-language PDF and Markdown](whitepaper/releases/v1.1.2/) · [Engine 0.4.1](engine/v0.4/).
- **Historical archive:** [0.4.1 ZIP](whitepaper/releases/v1.1.2/VE-Engine-0.4.1.zip) predates the added demo. Use main for the demo. See also [historical Engine 0.1](engine/README.md).
- **Latest formal GitHub release:** [v1.1.1 / Engine 0.4.0](https://github.com/PingWang-1984/ve-whitepaper/releases/tag/v1.1.1) with [version DOI 10.5281/zenodo.25331081](https://doi.org/10.5281/zenodo.25331081); the [concept DOI](https://doi.org/10.5281/zenodo.22899298) covers the version family. Neither identifies newer main contents.

Simplified Chinese is the original; the other four editions are translations. [Translation sync](whitepaper/README.md#sync) checks structure, not translation accuracy. [Citation metadata](CITATION.cff): cite version, section, commit, environment and command.

## Support the research

**Seeking small research grants, compute and independent review** for Chinese annotation, failure-case review and bounded, falsifiable experiments.

The [proposed pilot](PILOT.md) plans 100 Chinese minimal pairs (200 items), independently annotated by two reviewers (400 initial annotations), with 80 held-out pairs and at most 600 inference calls. Planned deliverables are annotations and disagreements, a scoring protocol, reproducible results and failures. It compares explicit evidence-attribution review with ordinary review using the same model, initial answer, materials, and input/output budget limits. The primary outcome is the fraction of all 80 held-out pairs with both items' verdicts and decisive evidence or missing conditions (including conflicts) correct. A separate cost cap and resource authorization precede inference; failures stay in the denominator and results, including negative findings, are released where redistribution permits. It tests a prompting approach, not an already demonstrated engine advantage. The formal pilot has not yet run. The [scorer self-test](pilot/score_example.py) is a synthetic software check, not a model evaluation. If the approach cannot reliably reduce errors without merely increasing abstentions, revise it first and preserve negative findings.

[Discuss research collaboration](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot) · [Full pilot plan](PILOT.md). Do not enter private details in public discussions.

## Licensing

| Material | License | Commercial use |
| --- | --- | --- |
| [VE Engine](engine/) including its tests, examples and guides; [pilot scoring software](pilot/score_example.py) and its [synthetic fixture](pilot/score_example_synthetic.json) | [GNU AGPL v3 only](engine/LICENSE) | Permitted under the AGPL. [Alternative terms](engine/LICENSING.md) are available by separate written agreement where rights permit. |
| [Translation tools](whitepaper/tools/) and launcher | [GNU AGPL v3 only](engine/LICENSE) | Permitted under the AGPL. |
| Whitepaper, glossary and theoretical appendices | [CC BY-SA 4.0](LICENSE) | Permitted under CC BY-SA. See [commercial licensing for the documents](COMMERCIAL.md) if different terms are needed. |

The [Academic Use Agreement](Academic-Use-Agreement.md) provides additional permission for qualifying academic uses of the theoretical documents, not a prerequisite for exercising rights already granted by the applicable open license. The root license and document agreements do not govern the software and accompanying examples listed under the AGPL above.

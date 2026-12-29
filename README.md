# VE · Veritas Enuntiationis

[P. Wang](https://github.com/PingWang-1984)

> **How can finite minds know a world they cannot exhaust, and know in what sense their understanding holds?**

VE is open research on existence, knowledge and truth determination.

**World → observation → understanding → symbols → test understanding against the world**

[中文](README.zh-CN.md) · [Theory](whitepaper/) · [Research](RESEARCH.md#english) · [Prototype](#run-the-demo) · [Contribute](#support-the-research)

## One sentence, two worlds

An actor shouts “Fire!” So might someone in a real fire. The text alone cannot distinguish them.

In the performance:

- The actor shouted (**Entity domain**).
- The script prescribes the line (**Symbolic domain**).
- You confirm your own fear (**Observational domain**).

All three can hold without proving or excluding a fire.

**Symbols convey understanding, not necessarily the conditions that warrant it.**

*Thought experiment, not software output.*

## The research question

In VE's ontology, physical things (Wu, 物) exist independently of observers, who are themselves part of the world. We abstract candidate relations, categories and rules (Li, 理) from phenomena, express them in symbols, then return to publicly reviewable phenomena to test our understanding.

Suppose past fires suggested a rule: whenever someone shouts “Fire!”, there must be a fire. A rehearsal with those same words and sufficient evidence of no fire overturns that rule, without establishing every correct alternative.

**When we compress our understanding of the world into language, what is preserved, and what is lost?**

VE separates three domains of judgment:
- **Entity domain:** physical entities and theoretical entities anchored in phenomena. Wu denotes physical things only.
- **Symbolic domain:** symbolic content and rules. A character's claim about fire does not establish a fire within the story.
- **Observational domain:** first-person experience, which others cannot confirm on the experiencer's behalf.

These domains have separate judgments. The Real is the remainder they cannot exhaust, not a missing record or fourth verdict. Wu–Li mappings require existence, observation and judgment timestamps. Pure cycles verified to lack effective external anchors cannot establish their own truth. Passing the cycle check does not establish truth; insufficient evidence leaves the relevant check incomplete.

[Whitepaper, Chapters 6, 7, 11 and Appendix A](whitepaper/en.md) · [Research notes: finding missing distinctions](RESEARCH.md#english)

## Where the research stands

| Layer | Scope |
| --- | --- |
| **Theory** | [Whitepaper 1.1.2](whitepaper/): mappings from physical things to abstractions, distinct domains, anchoring and conditions for truth assessment. |
| **Software** | [Engine 0.4.1](engine/v0.4/): limited Chinese parsing, structured evidence checks, cycle prechecks and path-specific judgments. |
| **Long-term research** | [Research notes](RESEARCH.md#english): finding missing distinctions and observations that separate competing explanations. |

Reducing AI hallucinations is a possible engineering benefit, not the theoretical identity of VE.

### Run the demo

Python 3.10+. Clone main for an offline demo without a model or API key:

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper
python -B -X utf8 engine/v0.4/demo.py --same-record
```

Actual synthetic results: support, refutation, incomplete check, and a parsing mismatch with an incomplete check.

[Demo and actual output](engine/v0.4/docs/demo-walkthrough.md#english) · [JSON verdicts and trace](engine/v0.4/docs/demo-walkthrough.md#run-the-demo)

### Evidence and limits

The prototype cannot reliably interpret arbitrary claims, authenticate all evidence or discover rules autonomously. No shared truth repository or truth hypergraph is operational. Known negation, event-attribution and living-instance failure paths remain documented. [Implementation, independent review and known failures](docs/PROJECT_REFERENCE.md#evidence-and-limits)

## Papers and software

[简体中文 · Original](whitepaper/zh-CN.md) · [繁體中文](whitepaper/zh-TW.md) · [English](whitepaper/en.md) · [Français](whitepaper/fr.md) · [Español](whitepaper/es.md)

[PDF and archives](whitepaper/releases/v1.1.2/) · [Versions and citation](docs/PROJECT_REFERENCE.md#papers-and-software). Simplified Chinese is the original; translations still require semantic review.

## Support the research

Independent review, counterexamples, collaboration and small research grants are welcome. The [proposed pilot](PILOT.md) plans 100 Chinese minimal pairs, two independent annotators, 80 held-out pairs and at most 600 inference calls. It has not run; it tests a review-prompt method, not the entire theory of VE.

[Discuss collaboration](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot) · [Report a counterexample](https://github.com/PingWang-1984/ve-whitepaper/issues)

## Licensing

Theoretical documents: [CC BY-SA 4.0](LICENSE); software: [GNU AGPL v3 only](engine/LICENSE). [Full licensing and alternative terms](docs/PROJECT_REFERENCE.md#licensing).

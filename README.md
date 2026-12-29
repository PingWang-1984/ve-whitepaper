# VE · Veritas Enuntiationis

> **How can finite minds know a world they cannot exhaust, and know what warrants their understanding?**

VE studies how understanding forms, becomes symbols, and returns to the world for testing.

## Is the theatre on fire?

Suppose an actor shouts “Fire!”, the script prescribes that line, and you confirm your fear. The shout is an event, the line is symbolic content, and fear is firsthand experience. None establishes or excludes an actual fire. A real fire could leave identical words.

**VE studies claim judgment and how new observations can reveal missing distinctions and correct rules.** Today's prototype checks selected Chinese claims and structured evidence.

*Thought experiment, not software output.*

[P. Wang](https://github.com/PingWang-1984) · [中文](README.zh-CN.md) · [Theory & reading guide](whitepaper/) · [Research](RESEARCH.md#english) · [Prototype](#run-the-demo) · [Contribute](#support-the-research)

## The research question

**World → observation → understanding → symbols → test understanding against the world**

In VE's ontology, physical things (Wu, 物) exist independently of observers, who are themselves physical beings. We abstract candidate relations, categories and rules (Li, 理), express them in symbols, then test them against publicly reviewable phenomena.

A recording may establish that someone shouted “Fire!”, not that the script prescribes those words or that a fire occurred at that place and time. A performance and an actual fire can even coincide. Different evidence answers different questions.

Suppose the candidate rule is that shouting “Fire!” entails a real fire there and then. A rehearsal with the same shout and checked evidence sufficient to exclude fire across that same place and interval refutes it. Merely finding no fire report is insufficient. One counterexample does not establish every correct alternative.

**When we compress our understanding of the world into language, what is preserved, and what is lost?**

### How is understanding tested?

- **Identify the referent.** Not knowing what “it” denotes in “it is burning” differs from knowing which theatre is meant but lacking evidence of a fire.
- **Separate domains.** Entity: physical entities and theoretical entities anchored in phenomena. Symbolic: contents and rules within a specified system. Observational: first-person experience confirmed by its experiencer. The same proposition may be assessed independently across domains, without merging verdicts.
- **Match evidence to the claim.** Fix relation, scope and event time. Record existence, observation and judgment times separately; judgment time is for provenance. An independent external anchor must connect to the relevant dependency path. Admission by a cycle precheck is not evidence for the specific claim. Pure cycles verified to lack effective external anchors cannot justify themselves; insufficient evidence leaves the relevant check incomplete.

The Real is what the three domains cannot exhaust, not a missing record or a fourth verdict.

[Whitepaper reading guide, Chapters 6, 7, 11 and Appendix A](whitepaper/) · [Research note: distinguishing left from west](RESEARCH.md#english)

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

The same synthetic half-year record returns two actual outputs: “Apples existed in China in 2024” → `真` (true); “China's 2024 apple production exceeded 50 million tonnes” → `verdict=None` (check incomplete).

[Demo, actual output and runnable failure reproductions](engine/v0.4/docs/demo-walkthrough.md#english) · [JSON verdicts and trace](engine/v0.4/docs/demo-walkthrough.md#run-the-demo)

### Evidence and limits

The prototype cannot reliably interpret arbitrary claims, authenticate all evidence or discover rules autonomously. No shared truth repository or truth hypergraph is operational. Known negation, event-attribution and living-instance failure paths remain documented. [Implementation, independent review and known failures](docs/PROJECT_REFERENCE.md#evidence-and-limits)

## Papers and software

[简体中文 · Original](whitepaper/zh-CN.md) · [繁體中文](whitepaper/zh-TW.md) · [English working draft](whitepaper/en.md) · [Français](whitepaper/fr.md) · [Español](whitepaper/es.md)

[PDF and archives](whitepaper/releases/v1.1.2/) · [Versions and citation](docs/PROJECT_REFERENCE.md#papers-and-software). Simplified Chinese is the governing original; translations are working drafts. See the [reading guide and translation note](whitepaper/).

## Support the research

Independent review, counterexamples, collaboration and small research grants are welcome. The [proposed pilot](PILOT.md) plans 100 Chinese minimal pairs, two independent annotators, 80 held-out pairs and at most 600 inference calls. It has not run; it tests a review-prompt method, not the entire theory of VE.

[Discuss collaboration](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot) · [Report a counterexample](https://github.com/PingWang-1984/ve-whitepaper/issues)

## Licensing

Theoretical documents: [CC BY-SA 4.0](LICENSE); software: [GNU AGPL v3 only](engine/LICENSE). [Full licensing and alternative terms](docs/PROJECT_REFERENCE.md#licensing).

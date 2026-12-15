# VE · Veritas Enuntiationis

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22899298.svg)](https://doi.org/10.5281/zenodo.22899298)

[Try the Python engine](engine/README.md) · [中文运行指南](engine/README.zh-CN.md) · [Whitepaper 1.1.0](whitepaper/) · [Releases](https://github.com/PingWang-1984/ve-whitepaper/releases)

**VE (Veritas Enuntiationis)** is a framework for executable truth-value adjudication. It records which claim was tested, what evidence was available and why a judgment was reached.

## VE whitepaper 1.1.0 · 句式之真

[简体中文](whitepaper/zh-CN.md) · [繁體中文](whitepaper/zh-TW.md) · [English](whitepaper/en.md) · [Français](whitepaper/fr.md) · [Español](whitepaper/es.md)

[PDFs and offline Markdown bundle](whitepaper/releases/v1.1.0/) · [中文 PDF](whitepaper/releases/v1.1.0/VE-v1.1.0-zh-CN.pdf) · [English PDF](whitepaper/releases/v1.1.0/VE-v1.1.0-en.pdf)

The Chinese original and four editions cover all fifteen chapters and appendices A–C. French and Spanish are machine translations. Start with §4.2 for the three verdicts, §7 for the worked example, or Appendix C for the test procedure. [Update translations locally](whitepaper/README.md#sync).

The paper describes the proposed rules. Engine 0.1 retains more detailed status labels. See §7.6 for the mapping. The shared repository and hypergraph are research designs.

## VE Engine 0.1

If a box is partly obscured and an observer sees no red ball, can the observer conclude that the box contains no red ball? VE records incomplete evidence separately from a negative finding. The [research prototype](engine/) includes a Chinese desktop interface, a JSONL batch runner and a local SQLite history. The rule tests run without a model or API key.

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper/engine
python -m unittest -v
python batch.py examples.jsonl results.jsonl
```

To open the desktop app, run `python desktop.py` with Tk installed. For a guided example, see the [engine guide](engine/README.md). The optional model runs locally through Ollama. Model output requires review before it can become an approved record.

## Framework

- **Three-domain separation** — Entity, Symbolic, Observational
- **Anchoring** — Truth requires an entity anchor
- **Anti-circularity** — The engine checks the supplied dependencies for closed loops without independent anchors
- **Timestamps** — Exist-time and observe-time as distinct conditions
- **Versioning** — Every adjudication is traceable and revisable

See the [version notes](whitepaper/releases/v1.1.0.md) for changes to the whitepaper.

---

## Licensing

| Material | License | Commercial use |
| --- | --- | --- |
| [VE Engine](engine/) including its tests, examples and guides | [GNU AGPL v3 only](engine/LICENSE) | Permitted under the AGPL. [Alternative terms](engine/LICENSING.md) are available by separate written agreement where rights permit. |
| [Translation tools](whitepaper/tools/) and launcher | [GNU AGPL v3 only](engine/LICENSE) | Permitted under the AGPL. |
| Whitepaper, glossary and theoretical appendices | [CC BY-SA 4.0](LICENSE) | Permitted under CC BY-SA. See [commercial licensing for the documents](COMMERCIAL.md) if different terms are needed. |

The [Academic Use Agreement](Academic-Use-Agreement.md) provides an additional permission for qualifying academic uses of the theoretical documents. The root license and document agreements do not govern the software under `engine/`.

---

## 🔗 Contact

- **GitHub Issues**: [Open an issue](https://github.com/PingWang-1984/ve-whitepaper/issues)
- **Email**: 198914151+PingWang-1984@users.noreply.github.com
- **Author**: P. Wang

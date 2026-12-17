# VE Engine 0.1

[VE Engine 0.4.0](v0.4/README.md) is the current single-sentence research prototype. This page documents the earlier desktop and batch tools.

[中文运行指南](README.zh-CN.md) · [Framework and papers](../README.md) · [Software licensing](LICENSING.md)

VE Engine is an experimental Python implementation of selected rules from **Veritas Enuntiationis**. Give it a claim, a time window and, when available, a source and observation. It produces a report for each assertion, including its domain, the evidence used and the reason for the result. The current interface and language heuristics are in Chinese.

## Run locally

Use Python 3.10+ with SQLite. The desktop interface also needs Tk. The rule engine and unit tests use the standard library. Run these commands from the repository's `engine` directory.

```sh
python -m unittest -v
python batch.py examples.jsonl results.jsonl
python desktop.py
```

On Windows you can also double-click [开始判定.cmd](开始判定.cmd). [VE-0.1.pyw](VE-0.1.pyw) is a standalone source snapshot of the desktop app for machines with Python and Tk. Run the modular entry point `desktop.py` when changing the code.

### What to expect

The sample batch writes three groups to a **new** file and skips the group identified as private experience. A second run needs a new output name. The following examples illustrate the limits of each run.

| Input | What the example demonstrates |
| --- | --- |
| “当今法国国王是秃头。” | A 2026 calibration case separates the existence of a title, the absence of a physical officeholder and an inapplicable attribute. |
| “我感到疼痛。” | The model cannot judge another person's experience. The batch runner skips this record. |
| “电子存在。” | Without an observable chain of evidence the program returns an undetermined result for this theoretical entity. |
| “甲箱内有一个蓝色球。” | The fixture supplies a simulated inspection. The limited rules alone cannot evaluate its meaning. With a model you can inspect the quoted evidence. |

In the desktop UI, select an example in the upper left and press **执行判定**. Uncheck **使用本机 AI 分析新命题** to work without a model. Calibration fixtures have fixed outcomes and are excluded from the review database. They do not measure general model accuracy.

## Test an assertion

For example, save the following as one line of UTF-8 JSON in `input.jsonl`. This fictional inspection leaves part of the box hidden.

```json
{"p":"2026年甲箱内存在红球。","t":"2026","source":"Synthetic inspection A","observed":"2026-12-15","evidence":"2026年，检查员没有发现红球，箱子内侧被遮挡。"}
```

```sh
python batch.py input.jsonl inspection.jsonl
```

Look at `items[0].result.status` and `items[0].result.reason`. The default rules return **不可判定** (undetermined). For optional semantic analysis, use `python batch.py input.jsonl inspection-ai.jsonl --ai` with Ollama and `qwen2.5-coder:7b-instruct-q4_K_M` already installed. The app can start a loopback-only Ollama service if needed. It does not download weights. Check `warnings` for fallback to the limited rule path.

Required fields are `p` (claim) and `t` (existence window). All other fields are optional.

| Field | Meaning |
| --- | --- |
| `source`, `observed`, `evidence` | Source identifier, observation time and quoted material |
| `phenomenon` | Observable evidence chain for a theoretical entity, excerpted from the evidence |
| `deps`, `supports` | Dependency paths such as `A→B→A`, and external anchor IDs, each separated by newlines |
| `confirmed` | Boolean recording whether a person checked dependency completeness |
| `until` | Record expiry date in YYYY-MM-DD format |

### Review and storage

The batch runner writes to a requested JSONL file. Add `--log` to append eligible results to the desktop database. In the UI, **追加至判定日志** saves a report, and **判定历史与复核** opens human review. Only eligible reviewed records become anchor versions. An unreviewed candidate is insufficient as an external anchor.

SQLite data lives under `~/Documents/ChatGPT/ve/VE-Data/ve.sqlite3`. Reports and exports can contain plaintext source material and reviewer IDs. Privacy detection uses heuristics and can miss sensitive inputs. Use synthetic or public examples and keep real reports, model logs and databases out of Git.

## Scope and contributions

- [analyze.py](analyze.py) and [local_model.py](local_model.py) produce candidate assertions. The checks include quotation matching and some time, scope and uncertainty cues. They cannot authenticate a source or guarantee semantic entailment.
- [graph.py](graph.py) checks the graph supplied by the caller. Omitted dependencies remain unknown. [rules.py](rules.py) evaluates the supplied conditions.
- [store.py](store.py) keeps claims, atoms, runs, reports, reviews and anchor versions separate. The application does not implement automated evidence gathering or the full truth hypergraph.
- [test_ve.py](test_ve.py) includes deterministic tests and a model stub. The tests check behavior, not how often open-ended judgments are correct.

A useful [issue](https://github.com/PingWang-1984/ve-whitepaper/issues/new) includes a minimal public or synthetic input, the expected and observed statuses, the rule involved, the Python version and whether a model was used. For changes, add a regression test and run the suite. See [licensing and contributions](LICENSING.md) before submitting code.

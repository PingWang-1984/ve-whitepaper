# VE · 软件、研究与版本详解 / Project status and research index

[English](#english) · [返回中文首页](../README.zh-CN.md) · [English homepage](../README.md) · [理论原型](THEORY_PROTOTYPE.md) · [工程蓝图](ENGINEERING_ROADMAP.md) · [研究进度](RESEARCH_PROGRESS.md)

本页是 VE 的项目参考文档，将工程复现、失败边界、资助、版本和许可与理论入口分开。旧雪视频案例见[证据说明](../engine/v0.4/docs/evidence.md)及[上一版首页](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/README.zh-CN.md)。VE 理论原文见[白皮书](../whitepaper/zh-CN.md)；从物到理的研究问题见[研究札记](../RESEARCH.md)。[白皮书阅读导览](../whitepaper/) 说明核心英译语义错误及拟议架构、当前实现的区别。

## 运行演示

当前公开 Engine **0.4.1** 是有限的中文句式与证据路径研究原型。它能对部分已经结构化的记录进行对象、范围、时间与证据条件检查，保留支持、排除、待核和冲突路径。它不能理解任意句子或视频，也不能独立认证所有来源。

Python 3.10+ 与标准库；克隆 main，离线无需账号、模型或 API 密钥：

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper
git checkout e454db9ba9716404f3623f1f573217491d0b5be4
python -B -X utf8 engine/v0.4/demo.py --same-record
```

实际合成演示（这里“未定”是尚未完成检验的通俗说法，不是新增的正式判词）：同一条半年记录分别支持存在、排除不存在，年度阈值未定；第四条原句解析偏差，演示额外标记读法待核；引擎判词留空、存在检验未完成。来源可信度只是示例假定，不是软件已认证的结果。命令固定经核查的公开快照；若需检视当前主分支，可另行切换到 main。运行 `python -B -X utf8 engine/v0.4/demo.py --same-record --json` 查阅原始解析、路径及限制。进入 `engine/v0.4` 后运行 `python -B -X utf8 -m docs.known_failure_repro` 可复核13个定向合成夹具（6个预期不符、7个对照相符）；非通用准确率，也不是现有 CI 的测试步骤。

[看懂合成数据演示及其实际输出](../engine/v0.4/docs/demo-walkthrough.md) · [证据接口与失败边界](../engine/v0.4/docs/evidence.md) · [本地界面](../engine/v0.4/README.md)（联网查询可能发送检索词，请只输入公开或虚构材料）。

## 证据与局限

- 已给出三节点可达反循环测试的 **13,824** 种组合；这是有限软件回归，不是实际科学论证的真实性认证。
- 已复核的固定提交 b58d2505 的[公开 CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52528752995)：Windows Python 3.10 / 3.12 各57/57，Linux 52/57（五项已知词义测试失败），历史套件19/19。它们不是陌生命题的准确率。其后仅文档更新的 [f9a73c7 主分支 CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52534698313) 也成功；Linux 仍按已知失败兼容策略执行。公开主分支固定快照 [e454db9 CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52551295164) 的实际日志亦为 Windows 两环境各57/57、Linux 52/57（5项已知失败），历史套件19/19，归档 SHA-256 校验通过。兼容性策略成功不代表所有平台全绿。
- 本版仍可能误读否定、错配记录的时间或事实状态、从出现记录误推活体（[离线合成复核](../engine/v0.4/docs/demo-walkthrough.md#已知失败路径离线合成复核)）。证据接入者或评审者必须核对记录；程序没有通用真值认证能力，也没有运行中的共享真值库或超图谱。
- [提交可复核反例](https://github.com/PingWang-1984/ve-whitepaper/issues)或阅读[复核方法与已实现范围](../engine/v0.4/docs/evidence.md)。

## 论文与软件

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22899298.svg)](https://doi.org/10.5281/zenodo.22899298)

[简体中文 · 原文](../whitepaper/zh-CN.md) · [繁體中文](../whitepaper/zh-TW.md) · [English](../whitepaper/en.md) · [Français](../whitepaper/fr.md) · [Español](../whitepaper/es.md)

- **当前 main：** [白皮书 1.1.2](../whitepaper/) · [修订说明](../whitepaper/releases/v1.1.2.md) · [五语 PDF 与 Markdown](../whitepaper/releases/v1.1.2/) · [Engine 0.4.1](../engine/v0.4/)。
- **历史归档：** [0.4.1 ZIP](../whitepaper/releases/v1.1.2/VE-Engine-0.4.1.zip) 不含后来新增的演示，请用 main 运行。另见[旧版 Engine 0.1](../engine/README.zh-CN.md)。
- **正式 GitHub Latest：** [v1.1.1 / Engine 0.4.0](https://github.com/PingWang-1984/ve-whitepaper/releases/tag/v1.1.1) 的[版本 DOI 10.5281/zenodo.25331081](https://doi.org/10.5281/zenodo.25331081)；[概念 DOI](https://doi.org/10.5281/zenodo.22899298) 对应版本家族。二者均不标识 main 最新内容。

简中为原文，其他四种为译本：[译本同步](../whitepaper/README.md#sync)核验结构，不保证译义。[引用元数据](../CITATION.cff)：请注明版本、章节、提交、环境及命令。

## 支持研究

**寻求小额研究资助、算力和独立评审。** 优先用于中文标注、失败案例复核及可证伪的有限实验。

[拟议试验](../PILOT.md#中文)拟构造100对中文最小对照（200题），由两名评审者独立标注，共400条一审记录，80对留出评估，最多600次推理调用。计划交付标注与分歧、评分协议、可复核结果与失败案例。试验比较同一模型、初答、材料、输入与输出预算上限下，显式证据归属复审与普通复审。主指标是80对留出题中两题的判词和关键证据/缺口（含冲突）都正确的比例；另设费用上限，经资源授权才启动，失败计入分母、许可允许的结果及负结果均公开。这是提示方法的试验，不是已验证的引擎优势。正式试验尚未运行。[评分自测](../pilot/score_example.py)是合成软件检查，不是模型评估。如果不能稳定降低误判而不只是增加弃判，应先修订方法，保留负结果。

[参与研究与合作讨论](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot) · [完整试验计划](../PILOT.md#中文)。公开讨论请勿填写私密资料。

## 许可

| 材料 | 许可 | 商业使用 |
| --- | --- | --- |
| [VE Engine](../engine/)（含测试、示例和指南）；[试验评分软件](../pilot/score_example.py)及其[合成示例](../pilot/score_example_synthetic.json) | [GNU AGPL v3 only](../engine/LICENSE) | 可按 AGPL 使用。在权利允许时，可通过独立书面协议约定[其他条款](../engine/LICENSING.md)。 |
| [翻译工具](../whitepaper/tools/)与启动器 | [GNU AGPL v3 only](../engine/LICENSE) | 可按 AGPL 使用。 |
| 白皮书、术语表与理论附录 | [CC BY-SA 4.0](../LICENSE) | 可按 CC BY-SA 使用。如需其他条款，见[文档商业许可说明](../COMMERCIAL.md)。 |

[学术使用补充协议](../Academic-Use-Agreement.md)为符合条件的理论文档学术使用提供额外许可，并非行使开放许可已经授予权利的前置条件。根许可与文档协议不适用于上表明确归入 AGPL 的软件与配套示例。另见[英文许可总览](../README.md#licensing)。

## English

[中文首页](../README.zh-CN.md) · [English homepage](../README.md) · [Research notes](../RESEARCH.md#english)

This page gathers implementation details, reproducible demonstrations, known failures, project versions, research plans and licensing. See the [whitepaper reading guide](../whitepaper/) for an important English translation correction and the distinction between proposed architecture and operational software. The philosophical framework is described in the [whitepaper](../whitepaper/en.md).

## Run the demo

The public Engine **0.4.1** is a limited research prototype for selected Chinese claim types and evidence paths. Given structured records, it checks selected entity, scope, time and evidence conditions and retains supporting, excluding, unresolved and conflicting paths. It cannot understand arbitrary sentences or videos or authenticate every source independently.

Python 3.10+ and standard library. Clone main; offline demo requires no account, model or API key:

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper
git checkout e454db9ba9716404f3623f1f573217491d0b5be4
python -B -X utf8 engine/v0.4/demo.py --same-record
```

Actual synthetic output (here “open” is shorthand for an incomplete check, not an additional formal verdict): one half-year record supports existence, refutes absence and leaves an annual threshold open; the fourth claim has a parsing mismatch: the demo adds a reading-review warning and the engine leaves the verdict unset, with the existence check incomplete. Source reliability is stipulated, not authenticated. The commands pin an audited public snapshot; switch separately to main to inspect the current version. Run `python -B -X utf8 engine/v0.4/demo.py --same-record --json` to inspect actual parses, paths and limits. From `engine/v0.4`, run `python -B -X utf8 -m docs.known_failure_repro` to reproduce 13 targeted synthetic fixtures (six expected mismatches and seven matching controls); this is neither a general accuracy estimate nor a step in the current CI workflow.

[Walk through the synthetic demo and actual output](../engine/v0.4/docs/demo-walkthrough.md#english) · [Evidence interface and failure boundaries](../engine/v0.4/docs/evidence.md#english) · [Local interface](../engine/v0.4/README.md#english) (live lookups may send query terms to external services; use public or fictional inputs only).

## Evidence and limits

- A finite software regression covers **13,824** three-node graph and anchor-status combinations for reachable-cycle checks. This is not an authentication of actual scientific arguments.
- [Public CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52528752995) at commit b58d2505: Windows Python 3.10 / 3.12 each 57/57; Linux 52/57 (five known meaning-test failures); historical suite 19/19. These are not accuracy rates on unseen claims. The subsequent documentation-only [main CI at f9a73c7](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52534698313) also succeeded under the same Linux compatibility policy. The audited public main snapshot [e454db9 CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52551295164) logs likewise show 57/57 in each Windows environment, 52/57 on Linux (five known failures), 19/19 in the historical suite, and successful archive SHA-256 verification. Compatibility-policy success does not mean every platform passed every test.
- The prototype can still misread negation, misattribute a record's event time or factual status, or mistake evidence of occurrence for evidence of a living individual ([offline synthetic review](../engine/v0.4/docs/demo-walkthrough.md#known-failure-paths-offline-synthetic-review)). Adapters or reviewers must substantiate records. No universal truth authentication, shared truth database or operational truth hypergraph exists in this prototype.
- [Report reproducible counterexamples](https://github.com/PingWang-1984/ve-whitepaper/issues) or read the [review method and implemented scope](../engine/v0.4/docs/evidence.md#english).

## Papers and software

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22899298.svg)](https://doi.org/10.5281/zenodo.22899298)

[简体中文 · Original](../whitepaper/zh-CN.md) · [繁體中文](../whitepaper/zh-TW.md) · [English](../whitepaper/en.md) · [Français](../whitepaper/fr.md) · [Español](../whitepaper/es.md)

- **Current main:** [Whitepaper 1.1.2](../whitepaper/) · [revision notes](../whitepaper/releases/v1.1.2.md#english) · [five-language PDF and Markdown](../whitepaper/releases/v1.1.2/) · [Engine 0.4.1](../engine/v0.4/).
- **Historical archive:** [0.4.1 ZIP](../whitepaper/releases/v1.1.2/VE-Engine-0.4.1.zip) predates the added demo. Use main for the demo. See also [historical Engine 0.1](../engine/README.md).
- **Latest formal GitHub release:** [v1.1.1 / Engine 0.4.0](https://github.com/PingWang-1984/ve-whitepaper/releases/tag/v1.1.1) with [version DOI 10.5281/zenodo.25331081](https://doi.org/10.5281/zenodo.25331081); the [concept DOI](https://doi.org/10.5281/zenodo.22899298) covers the version family. Neither identifies newer main contents.

Simplified Chinese is the original; the other four editions are translations. [Translation sync](../whitepaper/README.md#sync) checks structure, not translation accuracy. [Citation metadata](../CITATION.cff): cite version, section, commit, environment and command.

## Support the research

**Seeking small research grants, compute and independent review** for Chinese annotation, failure-case review and bounded, falsifiable experiments.

The [proposed pilot](../PILOT.md) plans 100 Chinese minimal pairs (200 items), independently annotated by two reviewers (400 initial annotations), with 80 held-out pairs and at most 600 inference calls. Planned deliverables are annotations and disagreements, a scoring protocol, reproducible results and failures. It compares explicit evidence-attribution review with ordinary review using the same model, initial answer, materials, and input/output budget limits. The primary outcome is the fraction of all 80 held-out pairs with both items' verdicts and decisive evidence or missing conditions (including conflicts) correct. A separate cost cap and resource authorization precede inference; failures stay in the denominator and results, including negative findings, are released where redistribution permits. It tests a prompting approach, not an already demonstrated engine advantage. The formal pilot has not yet run. The [scorer self-test](../pilot/score_example.py) is a synthetic software check, not a model evaluation. If the approach cannot reliably reduce errors without merely increasing abstentions, revise it first and preserve negative findings.

[Discuss research collaboration](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot) · [Full pilot plan](../PILOT.md). Do not enter private details in public discussions.

## Licensing

| Material | License | Commercial use |
| --- | --- | --- |
| [VE Engine](../engine/) including its tests, examples and guides; [pilot scoring software](../pilot/score_example.py) and its [synthetic fixture](../pilot/score_example_synthetic.json) | [GNU AGPL v3 only](../engine/LICENSE) | Permitted under the AGPL. [Alternative terms](../engine/LICENSING.md) are available by separate written agreement where rights permit. |
| [Translation tools](../whitepaper/tools/) and launcher | [GNU AGPL v3 only](../engine/LICENSE) | Permitted under the AGPL. |
| Whitepaper, glossary and theoretical appendices | [CC BY-SA 4.0](../LICENSE) | Permitted under CC BY-SA. See [commercial licensing for the documents](../COMMERCIAL.md) if different terms are needed. |

The [Academic Use Agreement](../Academic-Use-Agreement.md) provides additional permission for qualifying academic uses of the theoretical documents, not a prerequisite for exercising rights already granted by the applicable open license. The root license and document agreements do not govern the software and accompanying examples listed under the AGPL above.

# VE · 句式之真

**VE 研究怎样让真值判定接受证据检验：能判什么，还缺什么。**

[English](README.md) · [运行原型](#运行演示) · [证据与局限](#证据与局限) · [白皮书](#论文与软件) · [支持研究](#支持研究)

## 真实的视频，能证明今天下雪吗？

*思想实验，原型不核查视频。* 北京某街口的雪视频标着“今天8点拍摄”。核实原片及记录，确认是去年同地的真实降雪。

- **支持：** 去年拍摄时，当地下雪。
- **排除：** 视频拍于今天8点。
- **未定（材料不足）：** 今天8点，当地是否下雪。

旧视频兼容今天下雪或不下雪。需要今天8点当地的适用证据或充分排除依据；没查到不等于没下雪。

*原型只处理部分中文句式和结构化证据。*

## VE 是什么？

VE（Veritas Enuntiationis，句式之真）是 [P. Wang](https://github.com/PingWang-1984) 发起的开放真值判定理论与实验性软件项目。一个命题为真，与我们现在能够判定它为真，不是同一件事。搜索能找材料，逻辑能检验推导，语言模型能协助解释；VE 研究如何让判断接受可复核的证据检验。

- **所指：** 先固定对象、关系、界域、范围及时间。
- **判定：** 区分适用的正面依据、充分的排除依据与不足以判定的材料。独立性与非循环也需要查验。
- **界域：** 实体界（可公共检验的物理、理论实体及关系）、象征界（符号内容与规则）、观测界（亲历者的体验）分别判定，不合并为一个总判词。屏幕曾显示画面（公共现象）、字幕表达了什么、北京实际降雪、你亲身观看是不同的问题。第三方可以核查体验报告及公共证据，但不能替你确认体验。实在界是三界不能穷尽的剩余。

没有查到，不等于不存在。相反的充分证据分列；尚未核实的条件保留待核。见[白皮书第6、7章及附录A](whitepaper/zh-CN.md)；[屏幕与事件的原始示例](https://github.com/PingWang-1984/ve-whitepaper/blob/b58d2505e139d062cfdbc3042747daf9439fa510/whitepaper/zh-CN.md#L1117-L1119)。

## 从物到理

一个观察者面向北方时，总把正西的一块石头标成同样的符号。它表示“左”，还是“西”？观察一万次不变情景也区分不了。

观察者原先站在东西两块石头之间。先写下两种预测，再让他转身朝南，石头不动。如果符号表示“左”，他会标东边；如果表示“西”，他会标西边。

**寻找能够区分竞争解释的新观测，让现实有机会纠正规则。** 这也是 VE 的长期研究方向，不是原型已经拥有的通用能力；其他解释可能仍成立。见[从物到理：研究札记](RESEARCH.md)。

[查看研究计划与具体交付](#支持研究) · [运行当前原型](#运行演示)

## 运行演示

当前公开 Engine **0.4.1** 是有限的中文句式与证据路径研究原型。它能对部分已经结构化的记录进行对象、范围、时间与证据条件检查，保留支持、排除、待核和冲突路径。它不能理解任意句子或视频，也不能独立认证所有来源。

Python 3.10+ 与标准库；克隆 main，离线无需账号、模型或 API 密钥：

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper
python -B -X utf8 engine/v0.4/demo.py --same-record
```

实际合成演示：同一条半年记录分别支持存在、排除不存在，年度阈值未定；第四条原句解析偏差，演示额外标记读法待核；引擎判词留空、存在检验未完成。来源可信度只是示例假定，不是软件已认证的结果。运行 `python -B -X utf8 engine/v0.4/demo.py --same-record --json` 查阅原始解析、路径及限制。

[看懂合成数据演示及其实际输出](engine/v0.4/docs/demo-walkthrough.md) · [证据接口与失败边界](engine/v0.4/docs/evidence.md) · [本地界面](engine/v0.4/README.md)（联网查询可能发送检索词，请只输入公开或虚构材料）。

## 证据与局限

- 已给出三节点可达反循环测试的 **13,824** 种组合；这是有限软件回归，不是实际科学论证的真实性认证。
- 固定提交 b58d2505 的[公开 CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52528752995)：Windows Python 3.10 / 3.12 各57/57，Linux 52/57（五项已知词义测试失败），历史套件19/19。它们不是陌生命题的准确率。
- 本版仍可能误读否定、错配记录的时间或事实状态、从出现记录误推活体（[离线合成复核](engine/v0.4/docs/demo-walkthrough.md#已知失败路径离线合成复核)）。证据接入者或评审者必须核对记录；程序没有通用真值认证能力，也没有运行中的共享真值库或超图谱。
- [提交可复核反例](https://github.com/PingWang-1984/ve-whitepaper/issues)或阅读[复核方法与已实现范围](engine/v0.4/docs/evidence.md)。

## 论文与软件

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22899298.svg)](https://doi.org/10.5281/zenodo.22899298)

[简体中文 · 原文](whitepaper/zh-CN.md) · [繁體中文](whitepaper/zh-TW.md) · [English](whitepaper/en.md) · [Français](whitepaper/fr.md) · [Español](whitepaper/es.md)

- **当前 main：** [白皮书 1.1.2](whitepaper/) · [修订说明](whitepaper/releases/v1.1.2.md) · [五语 PDF 与 Markdown](whitepaper/releases/v1.1.2/) · [Engine 0.4.1](engine/v0.4/)。
- **历史归档：** [0.4.1 ZIP](whitepaper/releases/v1.1.2/VE-Engine-0.4.1.zip) 不含后来新增的演示，请用 main 运行。另见[旧版 Engine 0.1](engine/README.zh-CN.md)。
- **正式 GitHub Latest：** [v1.1.1 / Engine 0.4.0](https://github.com/PingWang-1984/ve-whitepaper/releases/tag/v1.1.1) 的[版本 DOI 10.5281/zenodo.25331081](https://doi.org/10.5281/zenodo.25331081)；[概念 DOI](https://doi.org/10.5281/zenodo.22899298) 对应版本家族。二者均不标识 main 最新内容。

简中为原文，其他四种为译本：[译本同步](whitepaper/README.md#sync)核验结构，不保证译义。[引用元数据](CITATION.cff)：请注明版本、章节、提交、环境及命令。

## 支持研究

**寻求小额研究资助、算力和独立评审。** 优先用于中文标注、失败案例复核及可证伪的有限实验。

[拟议试验](PILOT.md#中文)拟构造100对中文最小对照（200题），由两名评审者独立标注，共400条一审记录，80对留出评估，最多600次推理调用。计划交付标注与分歧、评分协议、可复核结果与失败案例。试验比较同一模型、初答、材料、输入与输出预算上限下，显式证据归属复审与普通复审。主指标是80对留出题中两题的判词和关键证据/缺口（含冲突）都正确的比例；另设费用上限，经资源授权才启动，失败计入分母、许可允许的结果及负结果均公开。这是提示方法的试验，不是已验证的引擎优势。正式试验尚未运行。[评分自测](pilot/score_example.py)是合成软件检查，不是模型评估。如果不能稳定降低误判而不只是增加弃判，应先修订方法，保留负结果。

[参与研究与合作讨论](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot) · [完整试验计划](PILOT.md#中文)。公开讨论请勿填写私密资料。

## 许可

| 材料 | 许可 | 商业使用 |
| --- | --- | --- |
| [VE Engine](engine/)（含测试、示例和指南）；[试验评分软件](pilot/score_example.py)及其[合成示例](pilot/score_example_synthetic.json) | [GNU AGPL v3 only](engine/LICENSE) | 可按 AGPL 使用。在权利允许时，可通过独立书面协议约定[其他条款](engine/LICENSING.md)。 |
| [翻译工具](whitepaper/tools/)与启动器 | [GNU AGPL v3 only](engine/LICENSE) | 可按 AGPL 使用。 |
| 白皮书、术语表与理论附录 | [CC BY-SA 4.0](LICENSE) | 可按 CC BY-SA 使用。如需其他条款，见[文档商业许可说明](COMMERCIAL.md)。 |

[学术使用补充协议](Academic-Use-Agreement.md)为符合条件的理论文档学术使用提供额外许可，并非行使开放许可已经授予权利的前置条件。根许可与文档协议不适用于上表明确归入 AGPL 的软件与配套示例。另见[英文许可总览](README.md#licensing)。

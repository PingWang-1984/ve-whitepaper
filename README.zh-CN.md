# VE · 句式之真

**Veritas Enuntiationis | P. Wang · 开放理论与工程研究**

> 一个有限的智慧存在，凭什么能够认识一个无法被自己穷尽的世界，并且知道自己的认识在何种意义上成立？

[English](README.md) · [理论原型](docs/THEORY_PROTOTYPE.md) · [工程蓝图](docs/ENGINEERING_ROADMAP.md) · [研究进度](docs/RESEARCH_PROGRESS.md) · [白皮书](whitepaper/) · [参与研究](#支持研究)

![VE研究地图：物独立于命名；运用既有象征与合法理，检验所指及关系；新现象触发候选生成与回锚；下方三项研究资产](docs/assets/research-map-cn.svg)

## 三项核心研究资产

| 研究资产 | 阅读与检验入口 |
|---|---|
| **01 · 理论原型** | [结构图、公式、五态判定矩阵、贯穿案例](docs/THEORY_PROTOTYPE.md)：把物—理映射、三界判定、证据与认识修订组织为可审查的理论规格。 |
| **02 · 工程蓝图** | [系统的数据流、模块契约及五个验收阶段](docs/ENGINEERING_ROADMAP.md)：从局部判定器出发，逐步建设事件证据、版本化记录、有限超图谱及规则检验。 |
| **03 · 研究进度** | [已公开成果、可运行证据、已知失败与待验证计划](docs/RESEARCH_PROGRESS.md)：记录实际工作，不以完成百分比替代理论或实证。 |

## 既有符号与新的认识

**用已有符号理解和检验现象，并不等于每次都重新生成一个概念。** 已有结构可支持推导扩展；若新现象连已有结构也无法覆盖，则须重新捕获并检验候选理。

假设一个观察者总是面向北方，每次都标记正西方的一块石头。“左”和“西”两个规则能同样解释所有旧记录。让他原地转身朝南，石头不动；**先冻结两个预测，再看新观察**：若标向东侧，原来的“西”规则就遇到反例，而“左”并不因此成为唯一正确解释。

这是人工构造的理论示意，不是现有引擎已自动完成的研究。它展示了 VE 为什么不仅需要判断已有命题，还需要保存使认识成立的关系与条件，寻找可能纠正认识的新证据。

[完整理论原型及贯穿案例](docs/THEORY_PROTOTYPE.md#贯穿案例) · [研究札记](RESEARCH.md)。

## 现在和未来

| 状态 | 具体资产与边界 |
|---|---|
| **已公开理论** | 白皮书1.1.2、物—理映射、三界与五种正式判定状态、时间戳与反循环条件。理论不是已证明的普遍认识论。 |
| **有限实现** | Engine 0.4.1：部分中文解析、结构化证据的适用性核查、给定图预检和单路径判定。 |
| **可复现研究软件证据** | 13,824个给定图/锚有限回归；合成演示；三类已知解析/适配器失败及对照。它们不是自然语言准确率或全理论验证。 |
| **待建设** | 类型化事件与证据路径 → 版本化锚定记录 → 局部超图与候选规则 → 可区分的新观察。 |
| **拟议、尚未运行** | 100对独立标注的中文最小对照、80对留出；有限提示复审试验不等于引擎贡献或VE整体理论。 |

[查看各阶段的可验收交付与停止条件](docs/ENGINEERING_ROADMAP.md#3-五个可验收的建设阶段) · [完整证据账本](docs/RESEARCH_PROGRESS.md)。

### 运行演示

当前 Engine 0.4.1 是有限试验性实现，而不是项目所设想的完整系统。[离线运行、真实输出及失败复现](engine/v0.4/docs/demo-walkthrough.md) · [源码与指南](engine/v0.4/)。

### 证据与局限

[软件实现、复核证据、CI及失败解释](docs/PROJECT_REFERENCE.md)；共享真值库、超图谱、通用规则发现与分布式节点皆未建成。公开研究结果仅限实际检验，未公开工作不计入账本。

## 论文与软件

[简体中文原文](whitepaper/zh-CN.md) · [繁體中文](whitepaper/zh-TW.md) · [English 工作译稿](whitepaper/en.md) · [Français](whitepaper/fr.md) · [Español](whitepaper/es.md) · [五语PDF及归档](whitepaper/releases/v1.1.2/)

[阅读导览](whitepaper/) · [版本与DOI](docs/PROJECT_REFERENCE.md#论文与软件) · [引用](CITATION.cff)。

## 支持研究

优先需要软件工程、独立评审、许可允许的数据及有限算力。希望资助的是一系列带验收门槛的研究工作，而非保证通用真值判定的成功。

[工程交付与资源用途](docs/ENGINEERING_ROADMAP.md#5-需要什么支持) · [拟议独立评估](PILOT.md#中文) · [讨论合作](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot) · [提交反例](https://github.com/PingWang-1984/ve-whitepaper/issues)。

## 许可

理论文档：[CC BY-SA 4.0](LICENSE)；软件：[AGPL-3.0-only](engine/LICENSE)。[详细许可与版本说明](docs/PROJECT_REFERENCE.md#许可)。

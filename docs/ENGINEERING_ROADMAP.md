# VE · 从理论到可执行的认识过程

**Engineering roadmap · 工程蓝图**

[English](#english) · [理论原型](THEORY_PROTOTYPE.md) · [研究进度](RESEARCH_PROGRESS.md) · [理论原文](../whitepaper/zh-CN.md) · [研究札记](../RESEARCH.md) · [当前引擎](../engine/v0.4/) · [项目首页](../README.zh-CN.md)

VE 的工程目标，不只是让 AI 检查语言中的事实，而是探索如何将**认识的形成、表达、检验与修正**转化为可执行、可复核的过程。

白皮书提出了判定程序、真值库、真值超图谱和分布式认知架构。目前公开的 Engine 0.4.1 只实现了其中有限的判定路径。本蓝图将其作为起点，而非已经建成的通用认识系统。

## 1. 架构蓝图与实现状态

- **已实现：** 可运行的有限模块，具有公开代码或回归测试。

- **有限原型：** 已有部分路径，但能力、数据质量或适用范围尚有限制。

- **待建设：** 根据白皮书设计的拟议模块，尚无通用、经过验证的实现。

下图展示的是**目标数据流**，而不是当前软件已经全部连通的运行架构。

```mermaid
flowchart TD
    P["输入：命题或候选认识<br/>Claim or proposed understanding"]
    S["输入：观察、材料、原始记录<br/>Observations and source records"]

    G["已实现｜Existing<br/>给定依赖图反循环预检<br/>Supplied-graph cycle check"]
    A["有限原型｜Limited<br/>读法、对象、范围、时间解析<br/>Claim interpretation"]
    B["有限原型｜Limited<br/>来源适配器与结构化记录<br/>Source adapters"]

    C["待建设｜Planned<br/>事件、关系、角色、时间与证据路径<br/>Typed evidence-path construction"]
    H["待建设｜Planned<br/>新依赖、锚点与来源关系复核<br/>Dependency and provenance review"]
    D["已实现｜Existing<br/>给定目标与审查条件的单路径判定<br/>Scoped determination"]

    R["有限原型｜Limited<br/>分路径报告、冲突与检验缺口<br/>Judgments, conflicts and gaps"]
    O["有限原型｜Limited<br/>私人体验分流；仅本人确认<br/>Private routing / experiencer-only confirmation"]

    V["待建设｜Planned<br/>版本化实体与关系锚定记录<br/>Versioned truth repository"]
    X["待建设｜Planned<br/>限定的物理与理论实体超图<br/>Grounded hypergraph"]
    K["待建设｜Planned<br/>规则候选、竞争解释与反例<br/>Candidate rules and counterexamples"]
    N["待建设｜Planned<br/>提出有区分力的新观测<br/>Discriminating observations"]

    P -->|若已提供依赖图| G
    P -->|未提供依赖图| A
    G --> A
    S --> B
    A --> C
    B --> C
    C --> H
    H --> D
    G -. 无效或待复核路径 .-> R
    D --> R
    P -. 亲历体验 .-> O

    R -->|"经核实、适宜入库的公共锚定记录"| V
    V -->|"历史版本与有效记录"| C
    V --> X
    X -->|"查询已有关系、模板与锚定路径"| C
    X -->|"已有结构可推导扩展时"| K
    R -->|"已有结构不能覆盖新现象或反例"| K
    R -->|"未解决的条件"| N
    K -->|"候选须经检验"| N
    N -. "提出检验，取得新材料后重新审查" .-> S

    classDef existing fill:#D9F2E2,stroke:#25754D,color:#183B29;
    classDef limited fill:#FFF0CF,stroke:#A66B12,color:#553B0D;
    classDef planned fill:#E7EDF9,stroke:#496B9F,color:#243B60;

    class G,D existing;
    class A,B,R,O limited;
    class C,H,V,X,K,N planned;
```

**阅读图示时应注意：**

- 当前反循环模块检查的是调用者提供的依赖图；它不负责自动认证外部锚点。

- 当前判定模块依据调用者或适配器提供的结构化目标、记录及核阅条件工作，并不直接感知世界。

- 亲历体验在独立的私人通道处理，不进入公共真值库。

- 成熟结构的查询与使用不必重新生成概念。只有需要扩展已有关系或现象超出现有结构时才生成候选；候选解释并非结论，新观测须重新进入证据检验流程。

- 没有充分依据的记录不得因模型确信、重复出现或被写入图谱而自动升级为真。

## 2. 模块之间究竟传递什么？

| 模块 | 输入 | 输出与责任边界 |
| --- | --- | --- |
| 命题解析与候选生成 | 原句、语境、参考时间 | 保留原句，提出对象、关系、界域、范围、时间、量词与否定范围；不能确认的读法显式列为待核。 |
| 材料适配与证据路径 | 原始观测、文档、记录及来源 | 定位具体证据片段，区分观测事件、报道、推测、历史记录，记录来源关系与已知限制。材料的真实性仍须核阅。 |
| 判定与反循环预检 | 固定目标、经审查的锚定状态、适用记录、依赖图 | 对每条路径执行判定或保留检验缺口。预检通过不等于该命题获得真值。 |
| 版本化真值库 | 经核验的实体与关系锚定记录 | 保存记录版本、有效时间窗与可追溯依据；处理冲突、历史版本和失效，不存储所有可能命题的无条件真假。 |
| 真值超图谱 | 已锚定的实体、关系及合法映射 | 描述多元关系、角色、理子集与候选生成结构。每条新映射仍须接受相应检验。 |
| 认识修正与观测设计 | 现有解释、相反证据及缺失条件 | 提出竞争规则、不同预测和可区分的新观测；保留被反例推翻的旧解释。 |

未来的结构化接口必须至少保留：

- **所指与关系：** 实体标识、事件标识、参与角色、关系、界域、量词、否定范围及目标时段。

- **时间与来源：** 存在时间、观测时间、判定时间；另行记录材料采集、发布或核阅时间，避免将它们混为一谈。

- **证据责任：** 原始出处与定位、上游来源、适用性、覆盖能力、冲突及尚未核实的条件。

- **版本：** 所使用的理论版本、判定程序版本、记录版本及修订历史。

以上是拟议的接口契约，并非已经发布的通用数据格式。

### 当前可以复现的工程起点

公开 0.4.1 包含以下可运行路径：

```text
language.parse(...)
        ↓
engine.evaluate(query, observations)
        ↓
determination.decide(...)
```

- [有限解析器](../engine/v0.4/language.py)

- [结构化记录与评价器](../engine/v0.4/engine.py)

- [单路径判定表与反循环预检](../engine/v0.4/determination.py)

- [判定与图结构测试](../engine/v0.4/tests/test_determination.py)

- [实际演示、已知失败与复现入口](../engine/v0.4/docs/demo-walkthrough.md)

[固定提交 b58d2505 的公开 CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52528752995) 中，Windows 两组 Python 环境均通过 57 项测试，Linux 通过 52/57（存在五项已知兼容性失败）。判定模块另有覆盖 13,824 种三节点图与锚点状态组合的有限回归。

这些是真实的软件工程进展，但并不证明系统能够理解或判定任意命题。

## 3. 五个可验收的建设阶段

**以下里程碑均为拟议目标。** 每阶段先冻结测试材料、通过条件和资源上限，再实施与验收。未通过，不以扩大系统规模掩盖失败。

### M1 · 修复已知证据误判

**目标：** 使当前原型达到更可信的有限工程基线。

优先处理已公开复现的三类失败：

| 失败路径 | 验收重点 |
| --- | --- |
| C1：否定解析 | 同一实体、范围与证据下，“从未有”“从未有过”等句式不得因否定丢失而得到相反读法。歧义须保留待核。 |
| C2：事件时间与事实状态 | 历史事件、假设与当前实际记录必须分开；时间字段出现并不足以证明数字属于该事件。 |
| C3：活体与遗骸 | 死亡遗骸不得被当作有效存活实例；同时保留真正适用的存活观测。 |

**验收：**

- 三类问题均提供冻结的正反例、修复前后输出和原始记录。

- 每类至少三组独立构造的对照，不允许一律拒判来掩盖错误。

- 既有回归不得新增失败；兼容性失败必须如实披露。

- 第三方能够复跑，并核对实际解析与判词。

**交付：** 小型可审计修复集、回归测试和版本化失败记录。

### M2 · 建立事件与证据的结构化契约

**目标：** 解决“材料看似有关，却并非这个命题的依据”的问题。

先针对受限中文输入与已知结构化数据，设计事件、关系角色、量词、否定、界域及独立时间窗口。让人或适配器能够明确提交证据路径，而不是要求判定器自行从自由文本中推断全部事实。

**验收提案：**

冻结至少 24 对工程对照案例，覆盖：

1. 同名实体与所指；

2. 同一事件与不同事件；

3. 多元关系及参与角色；

4. 量词与否定范围；

5. 事件时间与发布或核阅时间；

6. 实际发生、假设、转述与证据归属。

改变决定性条件时，判词或未决原因必须发生相应变化；无法确定条件时保留缺口。对照中的明确可判案例不得被统一弃判。

**交付：** 版本化接口规范、合成材料、路径输出及测试集。该阶段不是通用自然语言理解能力的验收。

### M3 · 建设局部真值库与来源复核

**目标：** 将一次判定延伸为能够历史回放、更新和修正的记录系统。

先在单机实现有限实体与关系的版本化记录，而非立即建设共享数据库。

**验收：**

- 同一材料的多次转载被识别为共同来源，不计成多次独立观测。

- 不同来源标识本身不足以确认独立性；缺乏依据时仍标为未知。

- 已确认无外部锚点的循环、锚点未核实的循环及具备有效外部锚点的循环得到相应处理。

- 过期记录、不同时间窗、相反证据及新版本不会覆盖既有历史。

- 使用固定输入、规则版本与证据摘要，可独立复现历史判定。

- 私人体感、体验记录及无授权材料不得进入公共锚定记录集合。

**交付：** 本地版本化存储、审计与回放工具、来源关系复核用例。

这一步将落实白皮书第9章所提出的长期复核机制的一个有限子集，而非验证其大规模存储量、响应速度或分布式治理设想。

### M4 · 有限超图与规则修正 demonstrator

**目标：** 从“判断一个断言”前进到“寻找能够纠正认识的条件”。

在已锚定的有限实体和关系上，建设具备角色与时间约束的多元关系图，生成候选规则和相互竞争的解释。

例如，在[左与西的思想实验](../RESEARCH.md)中，两条规则均符合旧观察；转身后才产生不同预测。工程任务不是预先告诉系统哪个含义正确，而是检查它是否能够发现两条解释尚未被区分，并提出有效的检验。

**验收提案：**

- 至少采用三个具有不同结构的合成案例族，保留多个符合旧材料的候选解释。

- 在揭示新观测前，冻结候选解释及各自预测。

- 对原表示无法区分的案例，必须明示缺失信息，而不是凭空给出唯一解释。

- 新证据须能够区分指定候选，反例出现时保留旧规则与修订理由。

- 新规则或超边不能绕过锚定、来源和反循环检查而被自动接纳。

- 不使用答案本身作为输入特征，也不将有限示例成功宣传为普遍发现规律的能力。

**交付：** 可复现的限定超图、预测和反例记录、边界失败案例。

### M5 · 独立标注、受控实验与模型接入评估

**目标：** 从软件回归走向真正独立的实证评价。

公开的[PILOT.md](../PILOT.md)已经提出一个可检验但尚未运行的有限试验：

- 100 对中文最小对照案例，共 200 题。

- 两名独立评审者完成 400 条初始标注。

- 20 对开发案例，80 对留出案例。

- 同模型、同材料、同初答与匹配预算下，比较普通复审和显式证据归属复审。

- 最多 600 次调用，其中留出部分最多 480 次。

**验收：** 每对案例的两题均须满足预先冻结的判词、关键证据或缺口及冲突标记要求。所有 80 对留出案例均进入分母，包括失败及未完成项。若成对准确率没有改善，或误判减少只来自对更多可判问题弃判，应先修订方法。

这项试验检验的是**复审提示的效果，而非 VE 引擎的独立贡献**。后续若要评价引擎组件，必须在真正调用并记录组件的受控试验中，与合适的基线进行比较。

**交付：** 独立标注与分歧、冻结协议、评分程序、许可允许的原始输出、负结果和复现说明。

## 4. 仍需研究的远期架构

白皮书进一步提出：

- 真值库的高频缓存、深度验证与持续验证结构；

- 真值超图谱中的理子集、超边、元映射器和生成约束；

- 多个 VEAI 节点的独立运算、差异复核与可选择的版本同步；

- 语言模型生成候选、符号模块进行判定，以及更深入的模型与图谱融合。

这些方向关系到 VE 能否支持更丰富的认知架构，但尚无通用系统的公开实现和验证。

**在前述有限里程碑通过独立复核之前，不以建设全球真值库、训练完整世界模型或部署分布式节点作为近期工程承诺。**

## 5. 需要什么支持？

当前阶段最有价值的资源不是无限扩大计算，而是：

| 支持方向 | 拟用于 |
| --- | --- |
| 软件工程 | 修复 C1–C3、稳定判定契约、建设回归与版本化记录 |
| 独立评审 | 标注、反例构造、证据归属和来源复核 |
| 数据与存储 | 在许可允许时，形成能够重新检查的材料与复现包 |
| 有限算力 | 执行预先冻结、设定调用与费用上限的试验 |

M1–M3 优先使用普通 CPU 与离线测试，M4 从小型可复现结构开始。各阶段工期、工时与分项费用须在获得资源和确定范围后单独估算，不将拟议验收闸门视为交付期限。M5 的模型调用须另行获得资源授权，并在启动前确定预算。

**停止或修订条件：** 已知错误未修复、独立参考尚不能合理建立、来源不可核验、隐私边界无法满足，或资源上限耗尽时，停止扩大试验，公开说明未完成部分。不能以规模代替证据，也不能以通过有限测试宣称整套理论已经得到证明。

[研究合作与资助](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot) · [提交反例](https://github.com/PingWang-1984/ve-whitepaper/issues)

## 理论依据与公开复现点

本蓝图依据 VE 1.1.2 简体中文原文及公开固定提交 `f9a73c791f8c23aecfafd725a3f2779c8a0994aa`：

- [第7章：判定运行机制](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L995)

- [第9章：真值库长期演化与自校准](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L1403)

- [第11章：物—理映射](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L1487)

- [第12–13章：超图谱及元映射器](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L1699)

- [第14–15章：分布式认知生态、融合与边界](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L3068)

- [附录A.5：判定状态及未完成检验](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L3320-L3354)

工程蓝图中的接口选择与验收门槛属于待验证的设计提案，不更改白皮书公理或判定条件。

---

## English

[Theory prototype](THEORY_PROTOTYPE.md#english-guide) · [Research progress](RESEARCH_PROGRESS.md#english)

### From theory to an executable process of inquiry

VE investigates how finite understanding of the world can be represented, tested and revised. Its engineering ambition extends beyond fact-checking language-model outputs.

The [whitepaper](../whitepaper/en.md) proposes a determination procedure, truth repository, truth hypergraph and distributed cognitive architecture. Engine 0.4.1 implements only a limited subset.

The diagram above marks existing modules, limited prototypes, and planned components. Its arrows describe a proposed architecture, **not an already operational integrated system**.

### Engineering boundaries

| Layer | Responsibility |
| --- | --- |
| Interpretation | Preserve the original claim and propose referents, relations, domains, time windows, quantities and negation scope. |
| Evidence construction | Identify specific source units, event identity, roles, applicability, provenance and unresolved conditions. |
| Determination | Evaluate reviewed, scoped paths. A passed cycle check does not establish truth. |
| Versioned repository | Retain reviewed entity/relation anchoring records, conflicting paths, validity windows and revision history. |
| Hypergraph and candidate rules | Represent multi-entity relations and generate proposed mappings, not automatically authenticated knowledge. |
| Inquiry and revision | Identify missing distinctions, competing predictions and observations that could discriminate between them. |

Private first-person experience does not enter the public truth repository.

### Proposed milestones and acceptance gates

**M1 — Repair known failure paths.** Reproduce and repair C1–C3: negation scope, event-time/factual-status attribution, and confusion between living instances and remains. Preserve matched valid controls and independently reproducible tests. Blanket abstention is not a repair.

**M2 — Establish typed evidence contracts.** Freeze at least 24 engineering contrast pairs covering identity, events, roles, negation, time and factual status. Require correct path-specific decisions or explicit unresolved conditions. These fixtures do not establish general parsing accuracy.

**M3 — Build a local versioned repository.** Demonstrate shared-source grouping, unknown independence where review is incomplete, externally anchored versus unanchored cycles, historical replay, expiration, conflict retention and privacy separation.

**M4 — Demonstrate limited rule discovery and revision.** Use at least three synthetic families with competing explanations. Freeze predictions before revealing new observations; identify missing information, preserve counterexamples and require reviewed grounding for every accepted new mapping. This is a finite demonstration, not autonomous general knowledge discovery.

**M5 — Conduct independently annotated evaluation.** The [proposed pilot](../PILOT.md) comprises 100 Chinese minimal pairs, 400 initial annotations from two reviewers, 20 development pairs, 80 held-out pairs and at most 600 inference calls, including 480 held-out calls. The primary endpoint requires correct verdicts, evidence or missing conditions, and conflict flags on both items in each pair; failures remain in the denominator.

The pilot evaluates a review-prompt intervention, not the marginal effect of the VE engine. A later component-level comparison must explicitly invoke and log the component under controlled conditions.

### Resources and stopping conditions

The immediate priorities are software engineering, independent annotation, source review and reproducibility. M1–M3 prioritize CPU-based offline development; M4 starts with bounded structures. Stage duration, effort and line-item budgets remain to be scoped; the gates are not delivery dates. Model calls require separately authorized resources and a frozen cost cap.

Stop or revise when evidence cannot be validated, independent reference annotations cannot be established, privacy cannot be preserved, a stage fails its acceptance criteria, or its resource cap is reached. Negative results remain part of the research record.

Distributed nodes, scalable hypergraphs, continuous verification and deeper language-model integration remain research directions. They are not near-term delivery promises.

[Current implementation and evidence boundaries](../engine/v0.4/docs/evidence.md#english) · [Research notes](../RESEARCH.md#english) · [Proposed pilot](../PILOT.md) · [Research collaboration](https://github.com/PingWang-1984/ve-whitepaper/issues)

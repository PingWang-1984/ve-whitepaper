# VE · 理论原型 / Theory prototype

> 一个有限的智慧存在，如何认识它不能穷尽的世界，并知道自己的认识在何种意义上成立？

本页将 VE 白皮书 1.1.2 的理论结构展开为可以逐项检查、反驳和将来实现的原型。它不是软件能力清单，也不是对理论正确性或 AI 性能的实证证明。

**阅读约定：** 【理论】白皮书规定；【示意】本文构造的案例或图；【待形式化】尚须给出精确语义、算法与验收标准。简体中文原文为依据。本页源定位固定于 [1772efc3819b49373fcd402b174d23d953c546de](https://github.com/PingWang-1984/ve-whitepaper/tree/1772efc3819b49373fcd402b174d23d953c546de)，与 f9a73c7 的简中原文为同一 Git blob。

[Structure / English guide](#english-guide) · [判定矩阵](#判定矩阵) · [贯穿案例](#贯穿案例) · [从理论到架构](#从理论到架构) · [待形式化的缺口](#待形式化的缺口) · [工程蓝图](ENGINEERING_ROADMAP.md) · [研究进度](RESEARCH_PROGRESS.md)

## 结构总览

【理论】物独立于观测者及命名而存在，观测者自身亦是物。象征界则是共享的符号系统，它可以先于一位具体观测者而存在。观测者可以调用既有的能指、合法理与关系，指认和表达所观测的事物；也可以从已有结构尚不能覆盖的现象中捕获新的候选理。符号能够指向物或理，但不能代替所指本身，也不保证命题在实体界成立。

**既有结构的运用与新结构的生成是两条不同路径。**

- **运用既有结构：** 对已有命题分解断言、定位所指及关系，核查界域、证据路径与时段，再分别判定。符号可直接锚定可观测物理实体；理论实体通过现象链锚定；纯象征在其自身界域内接受判定。已锚定的节点、理子集与超边可被查询和遍历，并非每次都要重新抽象。
- **生成或修订结构：** 当新现象或反例超出现有结构，用象征系统捕获现象链、提出待判定理；必要时创设能指或运用抽象等生成算子，经锚定、反循环、时间戳与复核后才可纳入合法理主链。新命名不等于新理，缺少锚定记录也不等于必须发明概念。由既有合法理推导扩展与从新现象链出发的第一性生成互补。

```mermaid
flowchart TB
    W["物 Wu · 独立于命名与观测"]
    O["有限观测者 · 本身也是物"]
    F["所观测的现象 / 条件 / 记录"]
    S["既有象征系统 · 能指、表达、规则"]
    K["既有已锚定结构 · 合法理、节点、关系"]
    P["输入或表达命题"]
    A["分解断言 · 所指、关系、范围、界域、时间"]
    C["反循环预检 · 查阅锚定记录 / 适用条件"]
    E["实体界 · 物理实体直接锚定 / 理论实体现象链检验"]
    Y["象征界 · 合法位置与内部规则检验"]
    X["观测界 · 亲历者本人确认"]
    R["分界报告 · 不合并三界总判词"]
    U["新现象或反例超出已有结构"]
    N["象征捕获 / 候选理 · 必要时抽象或命名"]
    G["锚定、反循环、时间、独立复核"]
    H["待核 / 纯象征 · 不入实体推理主链"]
    B["实在界 · 不可穷尽的理论边界，不输出判词"]
    W --> O --> F
    S -->|指认、解释与表达| P
    K -->|既有关系作为参照| P
    F -->|表达或检验| P
    P -->|已有依赖先预检| A --> C
    K -->|检索与遍历| C
    C --> E
    C --> Y
    A -->|亲历体验的权限通道| X
    F -->|公共现象记录| E
    E --> R
    Y --> R
    X -->|不存入公共库| R
    F -->|新现象超出现有结构时| U
    R -->|反例确需新结构时| U
    S -->|捕获与命名| N
    U --> N --> G
    G -->|通过| K
    G -->|未通过或待核| H
    E -->|合格公共锚定记录| K
    R -.->|认识未穷尽存在| B
```

*图示分开既有结构的运用和条件性生成；象征系统不是抽象完成之后才出现的阶段。现象记录不等于私人体验或已认证证据；实在界不参与判词转换。该图不是已部署的计算管线。*

### 三界判定，四界理论

| 界域 | 判定所及 | 成立条件的区别 | 不能代替 |
|---|---|---|---|
| **实体界 E** | 物理对象与过程；可经现象链锚定的理论实体与关系 | 公共可检验；理论实体必有可追溯现象链 | 不凭概念、名字或文字存在证明物理事物实际存在 |
| **象征界 S** | 语言、数学、叙事等指定符号系统的内容与规则 | 系统内合法位置、逻辑检验、观测条件及反循环预检 | 不把符号内成立推出世界中同一事件发生 |
| **观测界 O** | 亲历者第一人称体验 | 体验者本人确认；他人的公共报告不能替本人确认 | 外部行为或仪器记录不直接等同于体验 |
| **实在界** | 三界即使完成指定判定仍不能穷尽的剩余 | 本体论前提与判定边界，不是第四判定区域 | 不等于缺少材料或暂时不可判定，不输出真假 |

物只含物理实体，实体界还涵盖经检验获得锚定的理论实体；理可有合法理及纯象征之分，后者不因缺乏物理锚点便丧失符号系统内的成立资格。公共真值库不存私人观测界体验；白皮书另讨论象征界嵌套的观测界，但公共判定通道不输出其亲历体验的真值。

源：固定原文 [§6.2.1、§6.2.5，L731–803](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L731-L803)、[§13.1，L2328–2354](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L2328-L2354)、[§13.3–13.4，L2694–2796](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L2694-L2796)、[第6章，L659–994](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L659-L994)、[第11章，L1487–1621](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L1487-L1621)。

## 判定对象与规则

【理论】VE 不以词项存在替代整句的所指。分解断言时须保留原句、可能读法、隐含前提、关系、范围及时间。一个断言的对象可以是关系或过程，而不只是一个可命名的物。例如分别找到甲、乙、石头与记号，并不能建立“甲用这个记号选择了乙”这一组合关系。

白皮书给出了以下核心公式（这里是理论形式，不是完整的可执行语义证明）：

```text
A.2  True(P,R,T_exist) ⇔ ∃E [Entity(P,E,R,T_exist) ∧ Exists(E,R,T_exist)]
A.3  True_obs(P,R,T_exist,T_observe) ⇔ ∃E [Entity(P,E,R,T_exist) ∧ Exists(E,R,T_exist) ∧ Witnessed(E,R,T_observe)]
A.4  True_obs(P,R,T_exist,T_observe) ⇒ ¬ClosedCycle(Dep(P),R,T_exist)
A.7  TheoreticalEntity(E,R_E,T_exist) ⇒ PhenomenonChain(E,T_exist)
```

`Entity` 是命题和所指间的锚定关系；`Exists` 针对指定所指及存在时段；`Witnessed` 是经观测、命名、锚定和检验的条件，不专指第一人称经验，也不等于肉眼看见。A.2 为理论上的成立条件，A.3 为程序欲输出的观测真值；成立不等于当前证据已经完成检验。依据原文 A.5 的注释，假还要求充分排除断言所需条件，非检索失败。

三元时间：`T_exist` 是断言目标对象/关系的存在窗口；`T_observe` 是观测、命名与锚定检验所涉及的时刻或窗口；`T_judge` 是判定发生的时刻，属追溯元数据，不进入真值成立条件。旧报告为真不自动保证新时段为真（A.8）；系统须保留原判定时段与历史版本。

反循环只审查所用依赖路径。已经核实没有有效外部锚点的纯循环阻断；锚点尚未核查则待核。有外部锚点允许继续审查，不证明所用论证或来源可靠。数学递归、过程循环及叙事回环不是当然无效。

源：[§7.3–7.6，L1041–1315](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L1041-L1315)、[A.2–A.9，L3272–3430](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L3272-L3430)。

## 判定矩阵

【理论】固定一条读法、所指与关系、界域、时段、证据路径，先核权限及反循环，再进行以下转换。这里的“否”不是未知值。

| 锚定 | 存在检验 | 目标观测 | 合法理推导链 | 结果/进度 |
|---|---|---|---|---|
| 已核实失败 | — | — | — | **锚定失败型不可判定** |
| 成立 | 有充分排除依据 | — | — | **假** |
| 成立 | 成立 | 已满足 | — | **真（观测真值）** |
| 成立 | 成立 | 经核查，尚未满足 | 已核实无链 | **未进入判定通道** |
| 成立 | 成立 | 经核查，尚未满足 | 有可追溯的合法链 | **悬置型不可判定** |
| 尚未核查 | — | — | — | 锚定待核查（进度） |
| 成立 | 尚未完成 | — | — | 存在检验未完成（进度） |
| 成立 | 成立 | 经核查，尚未满足 | 尚未核查 | 推导链待核查（进度） |
| 成立 | 成立 | 尚未核查 | — | 目标观测待核查（进度） |

粗体为 A.5 五种正式结果；未知、读法待消歧、无权判定、逻辑无效及冲突不是额外的真值。两条适用且充分的证据若发生冲突，保留各自判词和路径，整体不强行归并。不能把三界压成总分。原表见[§7.6 L1283–1315](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L1283-L1315)及[A.5 L3320–3354](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L3320-L3354)。

## 贯穿案例

### 一个记号能否揭示一个关系？

【示意：手工构造的受控实验规格，非实测/非现有软件功能】两块石头 W、E 分别在固定的西、东位置。观察者 B 站在中间，每次只把记号牌 X 放在一块石头旁；每轮清除上一轮标记。我们尝试理解他所用的记号。下面记录在案例中假定已核实，不是实际摄像或测量数据。

| 事件ID | 存在时段 | B 朝向 | W/E 位置 | X 指向 |
|---|---|---|---|---|
| r1 | t1 | 北 | 西/东 | W |
| r2 | t2 | 北 | 西/东 | W |
| r3，预留检验 | t3 | 南 | 西/东 | E |

只用前两条记录：候选 H1“X 选择身体左侧”，H2“X 选择地理西侧”都与观测相容。**先冻结两条候选及预测，再看 r3：** H1 预测 E、H2 预测 W。

```mermaid
flowchart LR
    R12["r1、r2 · 朝北 / 选 W"] --> H1["H1：身体左侧"]
    R12 --> H2["H2：地理西侧"]
    H1 -->|预先预测| E["t3：E"]
    H2 -->|预先预测| W["t3：W"]
    R3["r3 · 朝南 / 实际选 E（合成）"] -->|相符| E
    R3 -->|反例| W
    E --> K["H1 未被本次推翻；其他解释仍可能"]
    W --> V["保留 H2 旧版本与反例；不能继续宣称全称成立"]
```

这是 [研究札记“左与西”](../RESEARCH.md) 机制的扩展示意：新观察将两个旧数据无法区分的候选分开。只支持 H1 在这次检验中的预测，不据有限记录证明 H1 唯一正确或永恒为真。如果数据只剩“X,W；X,W”，朝向、地点、事件同一性丢失，则无论分类器多强都不能仅凭这些相同记录确立哪条候选。下一项工作是恢复结构，而不是增加重复记录。

### 同一实验，三种可分别核查的命题

| 命题 | 界域与判定资格 | 本案例给定材料下 |
|---|---|---|
| t3 时 B 把 X 放在 E 旁 | E；完整、匹配事件的观察 | 真（案例设定） |
| t3 时 B 把 X 放在 W 旁 | E；同一事件，明确每轮只能选一个目标、有充分排除 | 假（案例设定） |
| 在 H1 的定义中，X 表示身体左侧 | S；检查所给定义 | 真于该候选符号约定，不保证 H1 是 B 的真实规则 |
| B 在 t3 确实感到了困惑 | O；需 B 本人确认 | 未取得私人确认时，外部评审者无权替 B 判定；可另查 B 是否报告过困惑 |
| 仅有一段 t1 的录像在 t3 被重新上传，能否确定 t3 选择 | E；事件时段与观看/上传时刻不得互换 | 存在检验未完成，而非假 |

【示意】若待检对象已确认不能建立所指，是锚定失败；若锚定和存在已经独立确认、但指定目标观测未满足，按合法链有/无区分悬置与未进入。这里不虚构剩余形式状态对应的额外观测。**t3 的预测不能代填 t3 的存在或观测。** 即使表中所定义的全部断言都完成判定，也不等于穷尽石头、B、语言或他的体验。这是与实在界的结构区别。

### 将关系保留下来：从观察记录到理论结构

【示意：未来超图谱中的最小样式】把“左”或“西”存成文字不能保留使其成立的关系。保留 n 元事件及参与角色：

```mermaid
flowchart LR
    B["物理节点 B · 观察者"] --> HE(("h3 · 选择事件"))
    W["物理节点 W · 西石"] --> HE
    E["物理节点 E · 东石"] --> HE
    X["物理节点 X · 标牌"] --> HE
    H["朝向=南 · t3"] --> HE
    HE --> M["关系模板：谁 / 参照系 / 何时 / 选择何物"]
    HE --> S["锚定路径 · r3 原件 / 定位 / 三元时间 / 版本"]
```

候选的理论实体 H1/H2 是从多个已锚定事件抽出的关系结构，不是另一块物理石头。`1` 与 `Flow` 标记离散对象和持续过程；`∈` 表示节点归属理子集，`⊆` 表示子集之间的嵌套；`Abst` 提出新的抽象。此 n 元示意还需要明确事件角色、关系模板和证据关联，不能把同时出现的 B、E、X 当成已经证明关系成立。原文提出的 HEID、节点集、模板、三元时间、锚定路径、状态与版本可作为未来数据契约；本图中的字段与角色是说明用建议，不是已实现 schema。

## 从理论到架构

【理论设计，未宣称实现】白皮书将真值库与真值超图谱分为不同层次。前者保存可追溯的锚定与版本记录，后者拟在这些基础上组织关系与生成新结构。不能因数据入库或节点存在，便认定其关系或推导为真。原始材料、待核路径、已锚定主链及私人体验须保持边界。

```mermaid
flowchart TB
    RAW["原始材料 / 现象记录 · 待核，不是真值库"] --> REV["独立 VEAI 判定 · 预检 / 锚定 / 存在 / 观测"]
    REV -->|未完成或冲突| HOLD["待核与差异记录"]
    REV -->|符合录入规则| DB["真值库 · 锚定档案 / 证据路径 / 历史版本"]
    DB --> HG["真值超图谱 · 节点 / 理子集 / n 元超边 / 关系模板"]
    HG -->|查询与遍历既有结构| REV
    HG -->|需要扩展时| GEN["元映射器 · 推导生成"]
    GEN -->|重新检验，不能自动升级| REV
    RAW -->|已有结构无法覆盖| FIRST["第一性生成 · 新现象 / 旧规则反例"]
    FIRST -->|捕获候选理后检验| REV
    REV --> EX["独立节点复核 / 交换路径"]
    EX --> ROOT["被动根记录层 · 汇聚 / 版本对齐 / 增量分发"]
    ROOT -->|各节点自主选择接纳| DB
```

| 理论模块 | 白皮书中的设计职责 | 本案例中可检查的目标 |
|---|---|---|
| 真值库 | 保存锚定、时段、版本记录 | r1–r3 证据定位不丢失；新材料以新版本追加，不删除旧路径（A.6） |
| 真值超图谱 | 构造物理/理论节点、理子集、超边与关系模板，映射依赖锚定 | H1/H2 和 r1–r3 的支持/排除路径各自可追溯；保留角色及参照系 |
| 元映射器 | v1.1.2 给出 `1`、`Flow`、`∈`、`Abst`、`∧`、`¬`、`→`、`∨`、`=`、时间戳、反循环十一项；生成受合法性约束 | 从已有结构提出候选，但不能仅靠逻辑连接将候选写为已锚定合法理；方向性映射不自动等于因果 |
| 第一性生成 | 当新现象、反例或跨维度条件超出现有结构，重新提炼并检验候选理 | r3 在设定内推翻 H2 的全称预测，先复核证据及适用范围；确有需要时另提候选，保留旧版本与反例 |
| 分布式认知生态 | 节点自主复核、根节点机械汇聚，不以权威裁决取代证据；允许差异与分叉 | 第二位研究者能循原路径复核不同结果，而不是被迫接受上传标签 |

这不是说现有数据库/知识图谱/逻辑系统均无法表示这些结构；VE 的理论提案在于将可检验锚定、候选生成及版本化反例修订一起作为约束，具体比较尚待开展。

固定原文：[第10章真值库与映射层](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L1455-L1485)、[第12章结构组件](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L1699-L2303)、[§13.1–13.2 算子/约束](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L2304-L2610)、[§13.4–13.6 生成及悬置](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L2712-L3067)、[第14章分布式生态](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L3068-L3183)。

## 待形式化的缺口

把理论原型转入程序，应让以下问题成为可公开审查的契约，而非靠模型填补：

| 问题 | 为什么不能只靠现有公式 | 最小可验收的规格 |
|---|---|---|
| 所指与关系的唯一性 | A.5 的真、假分别存在量化；若一条读法允许不同候选 E，两式可在不同 E 上同时成立。原文要求固定路径互斥，须把限定进入语义 | 明确读法、原子断言、实体标识、关系角色、时窗及路径的类型；不能唯一定位则保留候选，跨路径冲突独立保存 |
| 事实、证据、观测的区分 | `Exists`、`Witnessed` 与充分排除需要独立证据条件；未知不可由 ¬ 代填，`Witnessed` 的时间和目标关系需明确 | 给每条记录原始位置、目标事件、适用范围、观测与来源链、排除覆盖和限制；相符和不相符样例逐项复核；形式状态不自证来源真实性 |
| 关系模板与推导合法性 | 非纯循环只证明达到准入条件，不证明所连接的关系或推导；同一现象可能支持多个竞争规则 | 规定依赖图的类型及有效外部锚点审查，保留候选预测与独立检验；至少用 W/E 反例反驳错误全称规则 |
| 类型、生成、时间及版本 | 白皮书同时以类别作理论节点和理子集示例，关系模板与节点的角色以及多时段关系需要明确；不能直接把普通集合等同于节点 | 独立的 Node/Set/Hyperedge/Template 类型；可审查约束、失效与历史追加；多角色及跨时段例须能表达，失败留待核 |
| 自主认识及治理 | 实在的不可穷尽性是理论前提；候选生成与自涌现并无现有跨领域实证，根节点不裁决还需版本协商与来源审查的具体规则 | 有明示失败条件的盲评，保留原始记录、预测、反例和独立分歧；本例先实现纸上规范与受控数据，再检验能否自动生成/修订 |

【当前证据】Engine 0.4.1 部分实现给定结构化路径的判定转换、预检及有限中文解析。现有两个离线苹果演示和图回归支持特定软件行为；本页 W/E 案例、完整超图谱、自主抽象与分布式认知是理论示意/未来设计。旧 Engine 0.1 有手工登记与 SQLite 历史记录，不等于新架构已接通。见[证据与实际局限](../engine/v0.4/docs/evidence.md)和[项目参考](PROJECT_REFERENCE.md)。

## English guide

VE is an open theory of how a finite observer can extract, express and revise knowledge about a world that exceeds its representations. The Chinese 1.1.2 whitepaper is authoritative. This page is a reviewable **theory prototype**, not an implementation claim or empirical endorsement.

- **Ontology and limits:** Wu denotes physical things and processes. Li covers extracted relations, categories and rules. The Entity domain covers physical entities and theoretical entities grounded through publicly testable phenomenon chains. The Symbolic domain assesses contents within a specified symbol system; the Observational domain concerns first-person experience, confirmed by the experiencer. The Real is the inexhaustible remainder, not a fourth verdict. See [Chapter 6, English working draft](../whitepaper/en.md#6-the-four-domains-of-ve) and [governing Chinese Chapter 6](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L659-L994) and [Chapter 11](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L1487-L1621).

- **Use versus generation:** a shared symbolic system can predate an individual observer (Ch. 6). Existing signs and grounded relations can be used and tested without recreating their abstractions; physical referents may be grounded directly, theoretical entities via phenomenon chains, and pure symbolic constructs assessed within their own domain. First-principles generation is activated when existing structures fail to cover new phenomena; it uses the symbolic system to formulate a candidate Li, followed by grounding, cycle checks, timestamps and independent review. It complements derivation from existing grounded structures. [§6.2, §13.3–13.4, Chinese source](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L731-L803) · [generation paths](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L2694-L2796).

- **Determination:** distinguish ontological truth conditions (A.2) from witnessed truth (A.3). Apply the five formal outcomes to a fixed reading, referent, relation, domain, time and evidential path. A missing record is not sufficient exclusion. Prechecking pure circular dependencies only determines admissibility. Separate domains and conflicting paths; preserve timestamps and history. [A.2–A.9, governing source](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L3272-L3430).

### Five formal outcomes at a glance

For a fixed reading, referent/relation, domain, time window and reviewed evidential path:

| Grounding | Existence | Witnessing / chain | Formal outcome |
|---|---|---|---|
| Verified failure to establish the referent | — | — | Undecidable due to anchoring failure |
| Established | Sufficient grounds for exclusion | — | False |
| Established | Established | Witnessing complete | Witnessed truth |
| Established | Established | Witnessing condition reviewed and not yet met; no lawful chain after review | Not entered into determination |
| Established | Established | Witnessing condition reviewed and not yet met; lawful, traceable chain | Suspended (undecidable) |

A still-unchecked referent, incomplete existence check, unreviewed witnessing condition or unreviewed chain is a progress state, not another truth value; conflicting adequate paths remain separate. A third party cannot decide a private first-person experience in the experiencer's place. See [A.5, authoritative Chinese source](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L3320-L3354).

- **Worked conceptual experiment:** the invented records r1/r2 show a north-facing observer choosing the western stone with a mark X. They fit both ‘relative left’ and ‘geographic west’. Freeze distinct predictions before r3: facing south, X selects the eastern stone. This invented counterexample rejects the universal west hypothesis under stipulated conditions; it does not prove the left hypothesis uniquely. The example traces the same events into E/S/O judgments, a proposed n-ary event structure, and a versioned revision. None of it is an executed experiment of Engine 0.4.1.

- **Architecture proposal:** the truth repository stores traceable anchors and versions; the truth hypergraph adds nodes, Li subsets, hyperedges, relation templates and constrained generation. First-principles generation introduces new candidate Li when old structures fail. Independent VEAI nodes would review and exchange records; the root aggregates without becoming an authority. [Chapters 10–14](https://github.com/PingWang-1984/ve-whitepaper/blob/1772efc3819b49373fcd402b174d23d953c546de/whitepaper/zh-CN.md#L1455-L3183).

- **Open work:** define a typed claim/event/path semantics, distinct evidence and world predicates, reviewed independence and exclusion criteria, formal generator contracts, provenance/version behavior and falsifiable evaluation. A consistent rule table or graph regression does not establish real-world truth. [Project reference](PROJECT_REFERENCE.md#english) and [evidence interface](../engine/v0.4/docs/evidence.md#english) delimit actual software.

[Engineering roadmap](ENGINEERING_ROADMAP.md#english) · [Research record](RESEARCH_PROGRESS.md#english).

A useful first milestone is not to automate an alleged universal truth oracle. It is to make the worked experiment, its competing hypotheses, evidence gaps and revision record executable and independently reviewable.

# 证据路径与判词 · Evidence paths and verdicts

[English](#english) · [Engine 0.4.1](../README.md) · [Research note](../../../RESEARCH.md)

**复核对象：** 公开白皮书简体中文 1.1.2 与公开引擎 0.4.1 路径，以提交 `9d7fb8885a68475526b78d6be473b29a7e002c37` 为固定复核点。白皮书规则见 [§7.5–7.6](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L1231-L1299) 和 [A.5](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L3320-L3354)。该 `main` 快照含发布包之后加入的离线演示；软件行为以实际提交为准。本页是接口说明，不改变规则，不宣称独立现实真值认证。

## 一、输入责任与实现边界

`language.parse(text, today) → engine.evaluate(query, observations) → determination.decide(target, …)` 是一条可离线复现的结构化路径，不是所有 `judge()` 读法的通用解析器。

| 层 / API | 人或适配器提供 | 代码实际检查 | 不能由这一步推出 |
| --- | --- | --- | --- |
| [`language.parse`](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/engine/v0.4/language.py#L53-L122) | 原句、判定参考日 | 受限中文模板；对象词表、地点、时间窗口、否定/比较范围、指标阈值（统一为吨）。输出 `Query` 或抛出 `Unsupported`。 | 认识所有词义、锚定复合断言、独立确认现实所指。模板失败不是已经证明锚定失败；`public_query` 报 `NO_ADAPTER`，不报假。 |
| [`Observation`](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/engine/v0.4/engine.py#L18-L32) 与适配器 | 对象、地点、实际记录时段、方法、来源名、URL、事实说明、定位、上游迹线；按方法给数值/限制/源头标识。 | 数据结构本身不作现实认证；适配器另有指标、类别、原始记录字段等检查。 | 来源内容真实可靠；抓到题名或名称就是对应实物；人工观察一定正确。 |
| [`evaluate`](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/engine/v0.4/engine.py#L34-L91) | 已核阅材料及适用的方法语义；数值由调用者/适配器正确提取和换算为吨。 | 对象、地点和时段适配，有限的材料/方法检查，数值比较，构造 `Record`，按各路径调用 `decide`；保留支持、排除、旁证、冲突及部分忽略缘由。 | 核验任意文本的每个事实、单位、覆盖能力、来源的诚信或互相独立。 |
| [`decide`](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/engine/v0.4/determination.py#L121-L168) | 固定 `Target`、`anchored`、`existence`、`witnessed`、`Record`、`chain`、已核查依赖与锚点、亲历权限。 | 权限标志和给定图的预检；逐字段结构、目标相等、排除与观测分支。 | 这些旗标由程序自动从现实证明，或已认证所有证据。 |

`Target` 将 subject、relation、scope、start/end、realm 固定在一条需要核验的事实路径中。`evaluate` 的 `existence=ok` 指**这条断言要求的事实条件**：年度阈值未满足并不表示苹果这种物品不存在。相符的一个正面实物实例可以排除“没有该物品”的全域断言；没有找到实例并不能反向证明没有。

- 普通存在查询若无明确时段，`parse` 使用当年截至参考日和前两个公历年；不能把这个默认窗口当作“此刻”。年度比较仅接受已结束的年份。程序拒绝某些复杂读法；先确认 `q.summary()`、`start`、`end` 与原句相符。
- `evaluate` 要求对象一致；指定国家与年度指标要求相符地点。一般全球存在查询可用局部实例，材料确属目标世界/对象及类别仍由适配器保证；`Observation` 没有单独的类别字段供 `evaluate` 复核 `q.kind`。事件区间必须包含于目标窗口；年度指标还须恰好覆盖该完整年度。
- `实际产量` 记录的非负有限 `Decimal` 数值可比较；一般存在句仅正产量支持实例，零产量不能排除进口、库存等。既有 `果品产销`、`物种观察` 路径根据其特定适配器的语义使用，不作通用证据类型。价格变化 `市场监测` 只成为 `hints`，不是判词。不要把用户自填的任意记录标为这些方法来跳过核阅。
- 判断数值用的是已提供的 `quantity`，不是独立重新读懂 `fact` 自由文本。`evaluate` 会检查必要字段与迹线 URL；进入 `decide` 的 `Record.usable` 进一步要求非空字符串、非空字符串元组迹线、完全相同的 `Target`。没有真实性认证、覆盖证明生成、迹线 URL 内容的独立抓取或量纲复核。
- 对符合年度/实例逻辑的反例，`evaluate` 按该有限规则生成 `coverage`、`sufficient=True` 并进入排除分支。这个标记是适配器审查的承诺，不是已验证原始材料真实性的证明。

## 二、可运行的四条证据路径

从仓库根执行 `python -B engine/v0.4/demo.py --json`。以下用公开演示的**合成记录**直接进入真正的 `parse → evaluate → decide` 路径，不取外部数据、不运行模型。所有产量都是虚构的。

在 `engine/v0.4/` 下执行：

```python
from datetime import date
from language import parse
from engine import evaluate
from demo import record

q = parse("2024年中国苹果产量超过5000万吨", date(2025, 1, 1))
a = record("A", date(2024, 6, 30), 48)
b = record("B", date(2024, 12, 31), 48)
c = record("C", date(2024, 12, 31), 52)

for name, records in [("A", [a]), ("B", [b]), ("C", [c]), ("B+C", [b, c])]:
    verdict, state, proofs, hints, ignored = evaluate(q, records)
    print(name, verdict, state, [p["reason_code"] for p in proofs], ignored)

absence = parse("地球上没有苹果", date(2025, 1, 1))
assert evaluate(absence, [c])[:2] == ("假", "已判定")
assert evaluate(absence, [])[:2] == (None, "存在检验未完成")
```

| 合成输入 | 适配器声明的材料 | `verdict` / `state` 与路径 | 证据边界 |
| --- | --- | --- | --- |
| A | 2024 上半年 4800 万吨 | `None` / 存在检验未完成；`ignored`：年度指标未完整覆盖目标年度。 | 不据半年度低值确认年产量不超过阈值。 |
| B | 2024 全年度 4800 万吨 | 假 / 已判定；`SCOPED_EXCLUSION`。 | 在材料充分的合成假设下排除指定年度的比较条件，而非苹果不存在。 |
| C | 2024 全年度 5200 万吨 | 真 / 已判定；`WITNESSED`。 | 支持这一年度、地区、指标和阈值下的断言。 |
| B+C | 两条完整但相反的记录 | `None` / 分列；保留两条真/假路径。 | 不自动多数表决、择一或合并为“假”。 |

返回值固定为五元组 `(verdict, state, proofs, hints, ignored)`。`proofs` 中每条含自己的判词、原因代码、来源、定位、上游迹线、事件时段和 `decision`；`hints` 是不进入判定的旁证。`ignored` 是部分被排除材料的提示，不保证覆盖每个被跳过的输入：例如 `quantity=None`、某些无效/不支持的方法会直接跳过，未必追加原因；合法市场旁证也不是“拒绝记录”。上层 `public_query()` 将 `ignored` 消息加入 `notes`，演示 JSON 单列 `ignored`。无合格证明时保持 `verdict=None`，不把缺资料写成零。相反路径仅在同一查询范围内列出；不解决输入材料的真实冲突。

## 三、直接判定接口：五种正式结果与待查步骤

[白皮书 §7.6 / A.5](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L1283-L1309) 规定固定读法、所指、界域、时间及路径的正式结果。接口还允许先停在待核查状态。下表是实现的输出，不把所有未完成的工作混称为“假”。`None` 表示未知或尚未审查，不是 `False`。

| 调用者提供的条件（同一 `Target`，预检查通过且有权限） | `state` | `verdict` / `reason_code` | 边界 |
| --- | --- | --- | --- |
| `anchored=False`（已核实无法建立所指） | 锚定失败型不可判定 | 锚定失败型不可判定 / `NO_REFERENT` | 正式结果，不能用检索空白代填。 |
| `anchored=None` | 锚定待核查 | `None` / `ANCHOR_UNCHECKED` | 所指尚未查明。 |
| 锚定成立，`existence=None` | 存在检验未完成 | `None` / `EXISTENCE_OPEN` | 有预期目标仍不能确认存在或排除。 |
| 锚定成立，存在/排除标记给出但记录缺失或不适用 | 存在检验未完成 | `None` / `MISSING_OR_MISMATCHED_BASIS` | 不迁移其他对象、关系、界域、范围、时段的证明。 |
| 排除依据充分：`existence=False`，适用记录、`sufficient is True` 与非空 `coverage`，且 `witnessed` 非 True | 假 | 假 / `SCOPED_EXCLUSION` | 不要求再提供正面观测；排除断言所要求的事实，覆盖能力须实际审查。 |
| 排除条件不完整、或排除同时却声称已正面观测 | 存在检验未完成／待复核 | `None` / `EXCLUSION_INCOMPLETE` 或 `INCONSISTENT_PATH` | 暂停，不输出假。 |
| 锚定、存在均成立，适用记录、`witnessed=True` 与非空 `record.observed` | 真 | 真 / `WITNESSED` | 观测已经核实的承诺来自调用者；并非靠填写时间自动认证。 |
| 存在成立，观测标志未知或观测时间缺失 | 观测待核查 | `None` / `WITNESS_UNCHECKED` 或 `WITNESS_TIME_MISSING` | 尚不能确认观测完成。 |
| 存在成立、`witnessed=False`、合法理推导链未查清（包括 `chain=None`） | 推导链待核查 | `None` / `CHAIN_UNCHECKED` | 未完成不能当作无链。 |
| 存在成立、`witnessed=False`、已核实合法理推导路径，`chain=(...)` 非空字符串元组 | 悬置型不可判定 | 悬置型不可判定 / `DERIVATION_PENDING_WITNESS` | 正式悬置要求锚定、存在已确认；不是“看起来可能”。 |
| 存在成立、`witnessed=False`、已核实没有推导链，`chain=()` | 未进入判定通道 | 未进入判定通道 / `NO_DERIVATION` | 与未知 (`None`) 或已观测状态不同。 |

在观测界且 `participant is not True` 时直接返回“无权判定”与 `EXPERIENCER_ONLY`，判词为空；调用时填写 `participant=True` 不是身份认证。接口按 [A.4](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L3312-L3318) 对调用者提供的 `dependencies`、`anchors` 检查从 `claim` 可达的环，确认无有效外部锚点的纯循环返回逻辑无效；锚点未核查的可能闭环返回待复核。某一循环有已核实外部路径可以继续检验，不证明这条路径已支持待判属性，也不证明不存在其他闭环。未提供依赖图默认没有提交的环供检查，不能据此声称“已认证无循环”。`lineage(origins)` 只按已提供的共同源头标识分组（空值列为未知）；不同标识的来源独立性仍一律为 `UNKNOWN`，不能数转引份数当观测次数。

## 四、时间与界域：屏幕北京下雪（仅理论解释）

见原文 [§6.3](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L823-L853)、[§7.3.3](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L1117-L1119)。这不是引擎已能自动分解的输入。狭义 `language.parse` 会拒绝这一类复合句。不能把模板失败直接当成现实所指无法锚定。

| 分开的待核对象 | 需要核对什么 | 时间 / 界域 | 不自动推出 |
| --- | --- | --- | --- |
| “我刚才看见……”的体验 | 由亲历者本人确认；旁观者最多核查报告是否作出。 | 观看时刻的观测界；报告的公开载体另属实体界。 | 不证明别人经历相同体验。 |
| 屏幕曾显示什么、内容表达什么 | 屏幕记录/图像及其出处；辨认具体文字或画面意义。 | 屏幕显示时间的实体界、释义对应的象征界。 | 文字/画面存在，不等于北京真实事件发生。 |
| 北京的真实雪事件 | 独立且匹配的气象或现场记录；具体区域、时段。 | 降雪实体界的目标事件窗口。 | 不等于全市下雪，也不等于此刻下雪。 |
| 屏幕内容和该事件的对应 | 核对来源、事件时段、位置、上传与观看之间的链路；排除旧画面、其他地点等竞争解释。 | 显示时间与事件时间分别固定。 | 无法核实对应关系，就不以显示直接认定该真实事件。 |

**实现中的时间字段：** 原文 [§5.2](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L625-L653) 区分 `T_exist`（考察时间窗）、`T_observe`（观测时刻）、`T_judge`（判定时刻/元数据）。当前路径：

- `decision.t_exist` 为 `Target.start/end`；`proof.start/end` 和 `observed_event_start/end` 是材料记载的事件/统计区间。
- `evaluate` 把 `Record.observed=stamp()` 标作材料核阅时刻，报告 `observation_kind="核阅公开材料"`。这个 `t_observe` 不等于事件发生或原始采集时刻。直接调用 `decide` 时由调用者提供 `record.observed`；观测真分支只检查该值为非空字符串，不验证时间格式、真实性或物理关联。排除分支可以没有正面观测时间。
- `t_judge=stamp()` 记录执行判定时刻，与上述两个窗口分开。真实来源的 `Source.trace()` 还提供获取时刻 `fetched`、取得方式/缓存状态、缓存文本摘要 `sha256`（`text.encode()` 的摘要）；这些元数据不认证上游报道真实或相互独立。合成 fixture 的 URL-only 迹线也不代表真实来源可用。

## English

**Scope:** this describes the implemented path in the public Engine 0.4.1 checkout at commit `9d7fb8885a68475526b78d6be473b29a7e002c37`, against the governing [Simplified Chinese 1.1.2](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md) and its fixed [English reading](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/en.md). The demo was added on main after the 0.4.1 archive. These are software checks on stipulated records, not a real-world truth certification.

### What is supplied, and what is checked

| Layer | Supplied by user, reviewer or adapter | Checked in this implementation | Not established |
| --- | --- | --- | --- |
| `language.parse(text, today)` | Sentence and reference date | Restricted Chinese patterns; item, area, time, polarity or annual comparison threshold | General sentence decomposition or independently established referent. `Unsupported`/ `NO_ADAPTER` is not a false verdict. |
| `Observation` | Validated item, area, event interval, method, source, locator, evidence description, trace, numeric value if needed, and limitations/origin | A structured input for the evaluator; specialised source adapters check selected registry/data fields | Authentication of the source or correctness of all source assertions |
| `engine.evaluate(q, observations)` | Applicable material and normalised numerical values; e.g. annual tonnes | Item/place/window matching, supported method, complete annual scope for annual comparisons, provenance-field requirements, numerical comparisons, per-path decision | General fact extraction or a new verification of `fact` prose, coverage, units or source independence |
| `determination.decide(target, ...)` | Scoped target, anchoring/existence/witness reviews, structured record, checked chain, dependency edges/anchors and experiencer permission | Structure and target equality, supplied graph precheck, reviewed exclusion and witnessing conditions | Authentication of those reviews, actual experiencer identity, independent observations or legal derivation content |

Use the Python example in the Chinese section or `python -B engine/v0.4/demo.py --json` from the repository root. The actual API returns `(verdict, state, proofs, hints, ignored)`. All rows below are synthetic, not claims about Chinese agriculture.

| Input | Supplied observation | Actual verdict/state and path | Boundary |
| --- | --- | --- | --- |
| A | 48 million tonnes, half of 2024 | `None` / `存在检验未完成`; incomplete annual coverage is in `ignored` | A partial-year low value does not refute an annual comparison. |
| B | 48 million tonnes for all 2024 | `假` / `已判定`; `SCOPED_EXCLUSION` | Refutes the stipulated comparison, not the item’s existence. |
| C | 52 million tonnes for all 2024 | `真` / `已判定`; `WITNESSED` | Supports the stipulated comparison within its scope. |
| B+C | Both contradictory complete-year rows | `None` / `分列`; retains both contrary paths | No majority vote, merged verdict or automatic dispute resolution. |

The numeric comparison uses the supplied finite nonnegative `Decimal` when the method and scope allow, not an independent extraction from `fact`. Positive production can support an existent instance; zero production cannot exclude all imports, stock or unrecorded items. Market-price changes stay in `hints`. The caller or adapter must justify coverage. For an applicable numeric or instance counterexample, `evaluate` sets scoped exclusion review fields from its limited rules. `Record.usable` checks shape and equality with the target, not documentary authenticity. A proof describes its own target, source, trace, reason code, event interval and judgment. `ignored` contains some rejection messages; unsupported methods and invalid/missing quantities can be skipped without an entry. `public_query` adds these messages to its notes. No qualifying proof leaves a null combined verdict.

### Formal outcomes versus unfinished checks

`anchored=False` means reviewed failure to establish the referent, giving final `锚定失败型不可判定` (`NO_REFERENT`). `anchored=None` instead leaves `锚定待核查` and a null verdict. Unknown existence or missing/mismatched record leaves `存在检验未完成`. A false result requires a usable record, explicit `existence=False`, `sufficient is True` and nonempty coverage; it must not simultaneously assert a positive witness. A true result needs anchoring and existence, a usable record, `witnessed=True` and a nonempty observed-time string. The existence parameter refers to the target’s required fact, not necessarily the physical existence of an object mentioned in the sentence.

With existence established but `witnessed=False`, a reviewed nonempty derivation tuple gives `悬置型不可判定`; a reviewed empty tuple gives `未进入判定通道`; `None` leaves `推导链待核查`. An unreviewed witness or missing witness time leaves `观测待核查`. These progress states are not final negative verdicts.

A non-participant receives `EXPERIENCER_ONLY` in the experiential domain. The graph precheck tests reachable cycles in the supplied dependency graph using externally reviewed anchor flags. A verified anchor permits further checking; an unreviewed anchor leaves a cycle under review, and a confirmed unanchored closed cycle is invalid. Neither an absent graph nor a passed precheck authenticates evidence. `lineage` groups equal known upstream identifiers and reports independence as `UNKNOWN`; several republications do not prove several independent observations.

### Screen, experience and event — a theoretical example

The composite sentence “I just saw it snowing in Beijing on my computer screen” is considered in [§7.3.3](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L1117-L1119), not claimed as an implemented parsing/evidence demo.

| Separate claim | Required review | Time and domain | Does not establish |
| --- | --- | --- | --- |
| The speaker had the stated viewing experience | First-person confirmation; a public utterance is a different record | Viewing time / experiential | Authenticity of another person's private experience |
| A screen displayed the image or words, and what they express | Display record and provenance; meaning of content | Display time / empirical and symbolic paths separately | A real snowfall |
| Snow fell at a place in Beijing | Applicable independent weather/site evidence | Specified event window / empirical | Citywide or current snowfall |
| The display depicts that event | Source, location, event and display-time correspondence; possible old/elsewhere footage | Separate event, upload/record and viewing times | A live stream by default |

The theoretical timestamps distinguish existence, observation and judgment. In the current evaluator, `t_exist` is the query interval; `observed_event_start/end` are the event or reporting interval claimed by a record. `Record.observed=stamp()` is the time of reviewing public material and appears as `t_observe`; it is **not** automatically an original observation/collection time. Direct `decide` accepts a supplied observed-time string and checks it for nonemptiness for witnessing, not validity. `t_judge` dates the judgment. A real source trace can contain `fetched`, `sha256` (digest of the stored text's UTF-8 bytes) and retrieval/cache mode; none certifies a source's independent observation or content truth.

The remaining research questions include autonomous referent/negation/domain analysis of unseen claims, evidence extraction and authenticity/coverage review, independent lineage, and finding a genuinely discriminating next observation. The offline cases and regression tests do not estimate performance on those tasks.

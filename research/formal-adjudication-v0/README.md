# VE 判定构造候选 v0 · Candidate adjudication contract (research draft)

> **研究草案，不是已批准的白皮书修订，也不是现有 VE 引擎的实现。** 本文提出针对 VE 1.1.2 五态输出与证据路径的最小、可复核的形式契约。权威基线是 [简中白皮书](https://github.com/PingWang-1984/ve-whitepaper/blob/e454db9ba9716404f3623f1f573217491d0b5be4/whitepaper/zh-CN.md)，提交 `e454db9ba9716404f3623f1f573217491d0b5be4`、文本 blob `7f8007b0628521bf9fe49a705c5a22a3aeccb189`。本草案不修改原白皮书。

## 一、分开世界、认识和记录

真实事态的成立条件与程序基于证据作出的报告不是同一个谓词。本体层的候选形式为 `True_meta(Q) ⇔ Defined_R(Q) ∧ Obtains_R(Q,M_R)`，其中 `M_R` 指相应界域的实际状况或指定系统的解释，而非程序已取得的记录。下面限定的是程序的操作性判定接口，并不将该接口的输出视为直接接触真实世界。

固定 `Q` 是断言要求检验的完整目标，而非单独的对象、词项或图谱节点。固定证据快照 `σ` 则限定本次审查的来源与路径。

```text
Q = {reading_id, domain, scope, T_target,
     logic_AST, TargetSpec, presupposition_ids,
     subject_or_symbol_system@version}

TargetSpec = EntityExists | RelationHolds | SymbolicContent | PrivateExperience

σ = {path_id, evidence_ids@versions, dependencies, SnapshotID, rules@version}
K = (Q, σ, observation_times, judgment_metadata)

Rev = {RID, issuer, parents[], Q, σ, SnapshotID,
       T_exist, T_observe, T_judge, result, evidence, coverage,
       engine@version, rule@version, policy@version}
```

读法、量词与否定范围从同一个 `logic_AST` 导出；关系目标同时绑定参与者角色与事件身份。即使猫和垫子都存在，也不能自动推出猫在垫子上。时间适用范围由关系类型决定，不把共同存在作为所有历史关系的统一前提。三界的判断不能互换。私人体验的判断须检查主体权限。

## 二、五态的候选互斥构造

固定 Q 和 σ 后，用前置审查变量 G、A、E、W、C 描述一次合法判定快照。

| 字段 | 候选状态 |
|---|---|
| G：前置门控 | OK / INVALID / UNAUTHORIZED / TYPE_MISMATCH / AMBIGUOUS / REVIEW_PENDING |
| A：所指锚定 | OK / FAILED / PENDING / NA |
| E：完整目标的存在检验 | SUPPORTED / EXCLUDED / PENDING / CONFLICT / NA |
| W：目标正面观测 | PASS / NOT_COMPLETE / UNKNOWN / NA |
| C：合法理链审查 | YES / NO / UNKNOWN / NA |

NA 表示该阶段不适用，并非未知。未经审查不得将缺记录填为 A 失败、E 排除、C 无。

| VE 正式输出 | 同一合法快照下的条件 |
|---|---|
| 锚定失败型不可判定 | G=OK ∧ A=FAILED |
| 假 | G=OK ∧ A=OK ∧ E=EXCLUDED |
| 真（观测真值） | G=OK ∧ A=OK ∧ E=SUPPORTED ∧ W=PASS |
| 未进入判定通道 | G=OK ∧ A=OK ∧ E=SUPPORTED ∧ W=NOT_COMPLETE ∧ C=NO |
| 悬置型不可判定 | G=OK ∧ A=OK ∧ E=SUPPORTED ∧ W=NOT_COMPLETE ∧ C=YES |

只有充分排除目标才可判假；不是搜索失败。等待、未审查、冲突与权限不通过是审查进度，并非新增第六种真值。单路径不可同时判真和假；不同独立路径的冲突保留为分列结果，不按多数强行合并。

状态依赖：G 不通过，下游均 NA；锚定尚未完成时 E/W/C 不进入；E 不为 SUPPORTED 时 W/C 为 NA；W 为 NOT_COMPLETE 时才检查 C。非法状态应拒绝，而非强制归至某个正式结果。

## 三、观测、推导、版本

- 锁定完整目标、时间窗、域、读法和证据路径，不能由节点存在替代关系证据。
- 合法推导链不得单独代填 E 或 W。已证实不完整与未审查是两种状态。
- 同源转载不增加独立观测数；签收、传播、缓存、经过30天均不增加证据。
- `Rev` 追加记录而不改写历史。撤回或新证据触发精确依赖的重审；不会自动使旧目标为假，也不影响其他独立路径。
- `as-run` 重现旧判定使用的快照；`reassess` 在新依据及规则下形成新记录。

## 四、实际可复算结果（限于给定前件）

在独立 V8 环境运行 [formal-checks.js](formal-checks.js)，得到：

| 检查 | 结果 |
|---|---:|
| 粗状态组合 | 648 |
| 正式判词重叠 / 决策树分歧 | 0 / 0 |
| 含 NA 的严格输入组合 | 1920 |
| 合法快照 | 15（5正式、10进度） |
| 拒绝非法快照 | 1905 |
| 非法快照输出正式判词 / 多判词 | 0 / 0 |
| 冻结合成案例 | 43/43 符合预期 |

```sh
node research/formal-adjudication-v0/formal-checks.js
node research/formal-adjudication-v0/verify-formal-checks.js
```

第一条输出完整 JSON；第二条检验冻结报告、枚举不变量和案例结果，不重写快照，失败时返回非零退出码。

原始复算结果：[formal-checks-result.json](formal-checks-result.json)。

以上枚举证明的是候选状态关系在所定义输入空间中的互斥、合法性及合成案例行为，**不证明现实现象链真实性、证据充分性、理论整体正确性、自然语言识别能力或真实工程准确率**。案例中的充分性、有效性、合法理链等审查状态是预先给定的模拟值。其合成量词语义仅为有限域测试，不替作者决定实际自然语言预设。新增四项输入反例：正、反证据充分性未给定，以及 null 与非布尔标志。旧模拟器错误接受这四项，更新后仅显式审查值 true 才进入模拟充分条件；未自行判断现实证据是否充分。在此基础上追加九项有效性、正面观测及观测审查标志的合成测试，旧版五项失败、四项对照通过；改为仅接受显式布尔 true，缺失的观测审查标志不视为已审查，43/43 通过。

## 五、尚待作者决断的理论问题

1. A.2 的本体满足与操作性证据接受如何明确区别。
2. E=SUPPORTED 而 W=NOT_COMPLETE 是否真有符合原理论的实质例子。如果前者必然蕴含 W=PASS，悬置及未进入在该解释下不可达。必须明确目标、存在依据和缺失的特定观测，不能通过标注凭空造出可达性。
3. 各界及否定、量词、存在预设的适用标准；合法理链“有/无”的审查范围。
4. 如何判断一条现象链不仅与候选理相容，而且能够在指定观察条件下区分竞争性解释。此处尚未建立充分判准。

该草案用于审阅和反证。作者确认语义后，再决定是否分批修改白皮书及引擎。

## English summary

This is a proposal, not the canonical VE specification or a production engine. It fixes a complete adjudication target Q and an evidence-path snapshot σ, distinguishes ontological satisfaction from evidence-based reports, and makes five existing outputs mutually exclusive over admissible snapshots. It also preserves incomplete evidence, conflict and authorization checks as review progress rather than additional truth values. The attached exhaustive enumeration and synthetic checks (648 coarse combinations, 1,920 strict combinations, 43/43 cases) validate only the specified state contract, not evidence sufficiency or the VE theory as a whole. The separate `verify-formal-checks.js` command checks the committed report and invariants, returning a nonzero status on failure without rewriting the snapshot. This is not a real-world evidence-sufficiency evaluator. The substantive reachability of the two incomplete-observation states and the identifiability of candidate relations remain open research questions.

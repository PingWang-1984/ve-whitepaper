# Can a second review catch evidence attached to the wrong event?

[中文](#中文) · [Project overview](README.md) · [Discuss research support](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot&body=Organization%20or%20research%20group%3A%20%0AProposed%20collaboration%3A%20%0APublic%20program%20link%20%28optional%29%3A%20%0A%0APlease%20keep%20confidential%20details%20out%20of%20this%20public%20issue.)

**Proposed pilot · No benchmark results yet.** We seek support for independent Chinese-language annotation, a capped inference run and external reproduction. The [current demo](engine/v0.4/demo.py) starts with structured records. This pilot tests whether an explicit review checklist helps a model establish the right evidential relationship in prose. It compares **two review prompts**, not the VE engine against another engine; a future component-level comparison would require actual, logged component calls and an appropriate control.

## A pair a reviewer can check

A fictional ledger lists **every** run for one day. Did any single run exceed both 80 °C and 10 bar?

| Ledger | Run 1 | Run 2 | Answer |
| --- | --- | --- | --- |
| A | 85 °C, 12 bar | 75 °C, 8 bar | Yes |
| B | 85 °C, 8 bar | 75 °C, 12 bar | No |

Both ledgers have the same marginal temperature and pressure values, and therefore the same two maxima, but different temperature–pressure pairings. A system that keeps only the two maxima gets identical input for opposite answers. Remove the completeness guarantee: A still has a witness, while B no longer rules out an unlisted run.

This is an illustration, not a scored item. The current engine does not parse these ledgers autonomously.

## 1. Cases and independent reference annotations

- Construct 100 Chinese minimal pairs (200 items): 25 pairs each for event identity, time coverage, attribution and negation. A pair changes a specified decisive condition while keeping other relevant details fixed. Group related templates and scenario variants into families; assign whole families to 20 development pairs and 80 held-out pairs (40 and 160 items respectively). Never split a pair or family; record each class count in both splits, following the predeclared family assignment.
- Two reviewers independently annotate each of the 200 items, producing 400 first-pass annotations before any reconciliation. Record verdict, decisive evidence locator(s) or explicitly identified missing condition, and whether material conflict remains unresolved. Preserve both originals, all disagreements, the adjudication rationale and accepted alternative evidence sets. Resolve the rubric/reference before freezing the splits and opening the held-out evaluation. If a defensible reference cannot be fixed, stop and revise/reannotate before evaluation; report the work separately, never drop a difficult item after examining model answers.
- Freeze case/family IDs, source-unit IDs, question text, reference labels, accepted locator sets and the split manifest (with hashes). Keep reference annotations out of both model inputs. Only the development split may be used for choosing prompts or scoring conventions.

## 2. Paired, equal-budget comparison

Every item receives one common initial answer and two independent second reviews. Both arms receive identical original material and the same initial answer; neither sees the other's review or the gold annotation.

| Ordinary review | Structured review |
| --- | --- |
| A general second review: check the answer and its support, revise if needed. | A second review with an explicit checklist: check subject/entity, event, date, scope, evidence path and conflicting evidence; revise if needed. |

Use the same model/version, context and sampling settings, one review per arm, equal input-context and completion-token limits, the same required output schema and no extra tools or retries for either arm. Randomize arm order by a frozen seed where applicable; isolate contexts. Record actual prompt lengths, input/output tokens, latency, failures and costs. Record the full prompts: their lengths may differ even with matched budgets.

Call budget: one initial answer + one ordinary review + one structured review = at most **600 calls** for all 200 items, of which at most **480 calls** are for the 160 held-out items. No inference starts without separate resource authorization. Set a cost cap before starting, and stop at the cap or the call limit. If the initial answer is absent or unusable, mark both arms as failed for that item without retrying; if a review fails, mark that arm failed. Record attempted calls and incomplete evaluation; do not replace failed items or remove them from denominators.

This is a checklist-prompt intervention inspired by VE, not an estimate of the VE engine's marginal effect. Do not claim a VE component gain unless the experiment explicitly invokes and logs the component in a controlled comparison.

## 3. Frozen scoring and reporting

Use a fixed, pilot-specific outcome vocabulary: `confirmed`, `excluded`, `undetermined`. This operational vocabulary does not equate an unanchored or unobserved proposition with falsity. An answer also contains the decisive evidence source-unit IDs (or the explicitly identified missing condition) and an unresolved-conflict flag.

For each item, a success requires all of the following:

1. The verdict matches the independently adjudicated reference.
2. The decisive locator set is one of the independently accepted evidence/gap sets; extra decisive citations are allowed only if admitted by the frozen rubric.
3. The material unresolved-conflict flag matches the reference.

Multiple admissible justifications may be registered before evaluation. A correct verdict with the wrong evidence, missing required evidence or concealed conflict is a failure. Fix an output/parser contract in advance: absent, malformed and otherwise unscorable answers count as item failures, not justified uncertainty. Report missing and malformed counts separately using all scheduled items. If the evaluation is incomplete because a cap is reached, report scored-to-date and the prespecified failed/missing counts; do not claim a completed benchmark.

**Primary measure:** a held-out pair succeeds only when both of its items succeed. The denominator is all **80 held-out pairs** per arm, including failed/missing items. Report this four-cell table, where each cell counts mutually exclusive pair outcomes:

| | Ordinary pair passes | Ordinary pair fails |
| --- | ---: | ---: |
| Structured pair passes | both pass | structured only |
| Structured pair fails | ordinary only | neither |

The paired accuracy difference is `(structured only − ordinary only) / 80`. Report the raw cells and percentage-point difference, not merely relative improvement. Treat both items in a pair as dependent; pairs sharing a scenario family may also depend on one another. If there are sufficient independent families for interval estimation, predeclare a family-cluster bootstrap (resample complete families, recompute pair-weighted differences, 10,000 draws with a fixed seed) and report its uncertainty. If family counts are too small for a reliable interval, report descriptive paired/family-level results and explicitly say so; never treat all 160 items as independent. Publish class and family breakdowns as well.

**Secondary measures:** report count, denominator and rate separately for each arm on the 160 held-out items. These diagnostics may overlap and do not replace the primary pair criterion.

| Diagnostic | Numerator | Fixed reference denominator |
| --- | --- | --- |
| False confirmation | valid answer says confirmed, reference does not | all reference excluded or undetermined items |
| False exclusion | valid answer says excluded, reference does not | all reference confirmed or undetermined items |
| Missed conflict | a valid answer fails to flag unresolved material conflict | all items with reference unresolved conflict |
| Justified uncertainty | reference undetermined and the verdict, evidence/gap and conflict flag all pass | all reference undetermined items |
| Abstention on a decidable item | valid undetermined answer to a decidable reference | all reference confirmed or excluded items |
| Missing / invalid output | absent / malformed answer (separate counts) | all 160 scheduled held-out items |

Failed or missing outputs are never removed from any applicable reference denominator. Invalid output is not a semantic conflict judgment or abstention; report it distinctly, and count it as a primary failure. Report a zero denominator as not applicable. Also report valid-answer coverage and compare corrections with introduced errors using the same initial answers and same item successes.

The standalone [synthetic scoring example](pilot/score_example.py) and its [micro-fixture](pilot/score_example_synthetic.json) demonstrate bookkeeping only. Run from the repository root:

```sh
python3 pilot/score_example.py --self-test
```

No formal held-out data, real model outputs, evaluation results or engine invocations are contained in that fixture/script.

## 4. Replication package and stopping rules

After scoring, release the cases, references (including disagreement record), frozen split and prompts, scorer, per-case outputs where redistribution terms permit, calls/usage and verdict changes. Include the baseline revision, dependency/model version, seed and hashes. Ask an independent evaluator to reproduce the scorer; publish negative findings too.

If paired accuracy fails to improve, or fewer errors come only from declining more decidable cases, revise the method before scaling. A failed run or incomplete evaluation cannot justify expansion. Any gain applies only to the tested model, prompt intervention and cases. It would establish neither general truth judgment nor a VE engine/component effect.

[Contact P. Wang through a public issue](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot&body=Organization%20or%20research%20group%3A%20%0AProposed%20collaboration%3A%20%0APublic%20program%20link%20%28optional%29%3A%20%0A%0APlease%20keep%20confidential%20details%20out%20of%20this%20public%20issue.). A public program link or brief description of proposed contribution is enough. Please omit private details.

## 中文

**拟议试验 · 尚无评测成绩。** 希望获得中文独立标注、有限推理额度和第三方复核方面的支持。要检验的是同一模型以相同预算再读材料时，显式核查证据归属的复审提示能否优于普通复审。试验是两种提示的对照，**不是 VE 引擎或组件对照**。

上表为虚构的完整日记录。问题是「是否有同一次运行，温度超过 80 °C 且压力超过 10 bar？」A 的两个峰值发生在同一次，B 的峰值分属两次。仅保留各自最大值便无法区分。去掉记录完整的保证后，A 仍有正面见证，B 只能说现有记录不足以排除。这是设计示例，不进入评分；现有引擎也不能自主读懂此类表格。

### 1. 独立审核的中文对照集

- 共 100 对（200 道单题），同一事件、时间覆盖、引述归属、否定范围各 25 对；每对改变明确的决定性条件，其他相关内容保持不变。按情景家族将完整的对分为开发集 20 对（40 题）和留出集 80 对（160 题）。同一对、同一家族不跨组，并记录两组各类数量。
- 两名评审对全部 200 题独立初标，各标注结论、决定性证据定位或缺失条件、未解决的实质冲突，共 400 份独立初标。保留原始标注、分歧、裁定理由及可接受的替代证据集合。在冻结题集、开启留出评估前完成裁定；如不能形成有根据的参考答案，应在评估前停止、修订和重新标注，单列额外工作，不能看过模型结果才排除困难题。
- 冻结题号、家族号、来源单元编号、题文、参考标注、可接受定位集合、划分及哈希；参考答案不进入模型输入，仅用开发集调整提示或评分规则。

### 2. 等预算的成对对照

每题共享同一次初答。两臂各独立复审一次：普通复审要求核对结论和依据；结构化复审额外明确核查主体/实体、事件、日期、范围、证据链及冲突。两臂看到相同原文和初答，不看到对方复审或参考答案。使用同一模型及版本、采样参数、上下文和输出格式，输入上下文及生成额度相同，无额外工具或重试。适用时以冻结随机种子安排顺序，隔离上下文。记录实际提示长度、输入输出词元、时延、失败和费用。

每题至多三次调用（一次初答＋两臂各一次复审），全部 200 题一轮至多 **600 次**，其中留出 160 题至多 **480 次**。资源使用须另行授权后方可启动；先设费用上限，到达费用或次数上限即停止。初答缺失/不可用，两臂该题均计失败，不重试；单臂复审失败则该臂计失败，保留原因；不替换条目或剔除分母。

这个对照仅能评价受 VE 启发的结构化复审提示。只有以后实际调用 VE 组件、记录调用并有合适的对照，才能讨论组件增益。

### 3. 冻结评分与结果

试验采用操作性标签 `confirmed`（确立）、`excluded`（排除）、`undetermined`（未定），不把锚定失败或未观测等同于假。每个回答还应提交决定性证据来源单元编号（或明确缺失条件）与实质冲突是否未解决的标记。

单题通过须同时满足：结论匹配独立裁定的参考，证据/缺口定位匹配冻结的任一可接受集合，冲突标记正确。结论正确但证据错误、缺失必要依据或抹去冲突，均失败。提前冻结输出及解析规则，缺答、格式错误和不可评分输出计失败，独立报告其数量，不当作合理未定。预算中途耗尽则报告已评分进度以及预设的缺答、失败，不声称完成整个评测。

主要指标是全部 **80 对留出题**中，一对两题的结论及关键证据/缺口定位（含冲突）均正确的比例。将两臂每对结果归入「均通过」「仅结构化通过」「仅普通通过」「均失败」四格表；差值为 `(仅结构化通过−仅普通通过)/80`，报告完整计数和百分点差值。按对及情景家族处理依赖；有足够独立情景家族时，预先指定按家族整体重抽样的 bootstrap（10,000 次，固定种子、每次按对重新加权）；家族太少时只报告描述性配对/家族结果，不伪称可靠区间，不将 160 个单题视为独立。另报告类别、家族结果。

次要指标分别报告计数、分母、比例（可重叠）：

| 指标 | 分子 | 固定参考分母 |
| --- | --- | --- |
| 错误确立 | 有效回答确立但参考非确立 | 全部参考排除或未定题 |
| 错误排除 | 有效回答排除但参考非排除 | 全部参考确立或未定题 |
| 遗漏冲突 | 有效回答未标记未解决的实质冲突 | 全部参考有未解决实质冲突题 |
| 合理未定 | 参考未定且单题完整通过 | 全部参考未定题 |
| 可决弃判 | 有效回答未定但参考可决 | 全部参考确立或排除题 |
| 缺答 / 无效 | 缺失 / 格式错误等不可评分输出，分别计数 | 全部 160 道留出题 |

无效答案不算作语义上的冲突判断或弃判，但在主要指标计失败。失败或缺答始终保留在适用的参考分母中；分母为零则标记不适用。报告有效回答覆盖率，基于同一初答比较纠错与新引入错误。

[微型评分器](pilot/score_example.py) 与 [纯合成示例](pilot/score_example_synthetic.json) 仅演示统计记账、结论正确但证据错、合理未定、可决弃判和遗漏冲突等边界。运行 `python3 pilot/score_example.py --self-test`。示例不是正式留出题，不含真实模型评测结果，也不调用引擎或模型。

### 4. 交付与停止条件

评分完成后公开合成题、初标分歧/裁定、固定提示和划分、评分脚本、逐题变化、实际运行记录；模型输出依再分发条款处理。保存基线版本、模型及依赖版本、随机种子和哈希，邀请独立评审复算，公开负结果。

若成对正确率未提高，或错误减少仅来自更多可决弃判，先修订方法，暂不扩大实验。未完成或失败的评估也不能支持扩展。任何改善仅适用于受测模型、提示和题集，不建立普遍真值判定能力或 VE 引擎/组件优势。

[发起研究合作讨论](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot&body=Organization%20or%20research%20group%3A%20%0AProposed%20collaboration%3A%20%0APublic%20program%20link%20%28optional%29%3A%20%0A%0APlease%20keep%20confidential%20details%20out%20of%20this%20public%20issue.)。这是公开渠道，只需提供公开项目链接或合作方向，请勿填写私密资料。

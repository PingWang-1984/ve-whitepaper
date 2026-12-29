# Can a second review catch evidence attached to the wrong event?

[中文](#中文) · [Project overview](README.md) · [Discuss research support](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot&body=Organization%20or%20research%20group%3A%20%0AProposed%20collaboration%3A%20%0APublic%20program%20link%20%28optional%29%3A%20%0A%0APlease%20keep%20confidential%20details%20out%20of%20this%20public%20issue.)

**Proposed pilot · No benchmark results yet.** We seek support for independent Chinese-language annotation, a capped inference run and an external reproduction. The [current demo](engine/v0.4/demo.py) starts with structured records. This study would test whether a model can extract the right relationship from prose before a decision is made.

## A pair a reviewer can check

A fictional ledger lists **every** run for one day. Did any single run exceed both 80 °C and 10 bar?

| Ledger | Run 1 | Run 2 | Answer |
| --- | --- | --- | --- |
| A | 85 °C, 12 bar | 75 °C, 8 bar | Yes |
| B | 85 °C, 8 bar | 75 °C, 12 bar | No |

Both ledgers have identical values in each column if the run identifiers are removed. A system that keeps only the two maxima gets identical input for opposite answers. Now remove the completeness guarantee. A still has a witness. B can no longer rule out an unlisted run.

This is a design example, outside the scored set. The current engine does not parse these ledgers autonomously.

## What support would buy

1. **An independently reviewed test set.** Write 100 pairs in Chinese, 25 each for event identity, time coverage, attribution and negation. Two reviewers label each item independently, identify the decisive evidence or missing condition, and publish the disagreements. Freeze 20 development pairs and 80 test pairs by scenario family before evaluation. Keep sibling variants together.
2. **A controlled comparison.** Use the same model, evidence, initial answer and output format. Compare an ordinary second review against a review that explicitly checks subject, event, date, scope and evidence path. Supply neither arm with the correct links. Freeze prompts, model version, scoring and equal token limits before opening the test split. Sharing the initial answer costs three calls per item, at most **600 calls** for one pass across 200 items. Record actual tokens, latency, failures and cost.
3. **A public replication package.** Release the synthetic cases, frozen prompts, scoring script, per-case outputs and changes of verdict after scoring, subject to model redistribution terms. Seek a second evaluator to rerun the scorer independently. Publish negative findings too.

## When to stop

The primary measure is the proportion of held-out pairs where **both** answers and their evidence justifications are correct. Score justified uncertainty separately from declining a decidable case. Report false confirmations, false exclusions, missed conflicts and abstentions on decidable items. Compare corrections against new errors on the same items.

If paired accuracy fails to improve, or fewer errors come only from declining more decidable cases, revise the method before scaling. A gain here would apply to the tested model and task. It would not establish general truth judgment.

[Contact P. Wang through a public issue](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot&body=Organization%20or%20research%20group%3A%20%0AProposed%20collaboration%3A%20%0APublic%20program%20link%20%28optional%29%3A%20%0A%0APlease%20keep%20confidential%20details%20out%20of%20this%20public%20issue.). A public program link or a short description of the proposed contribution is enough. Please omit private details.

## 中文

**拟议试验 · 尚无评测成绩。** 希望获得中文独立标注、有限推理额度和第三方复核方面的支持。要检验的是，同一模型用相同预算再读一遍材料，显式核对证据归属能否优于普通复审。

上表是虚构的完整日记录。问题是「是否有同一次运行，温度超过 80 °C 且压力超过 10 bar？」两份记录的温度和压力分别看完全相同。A 的两个峰值发生在同一次，B 的峰值分属两次。只留下各自的最大值，机器就无法区分。再去掉记录完整的保证，A 仍有正面见证，B 只能说现有记录不足以排除。这是设计示例，不进入评分，现有引擎也不能自主读懂这类表格。

### 拟交付的成果

1. **独立审核的中文对照集。** 同一事件、时间覆盖、引述归属、否定范围各 25 对。两名评审分别标注结论和决定性证据或缺失条件，保留分歧。按情景家族分出 20 对开发题和 80 对留出题，同一情景的变体不跨组。
2. **等预算对照。** 两组共享模型、材料、初答和输出格式。普通复审与逐项核对主体、事件、日期、范围、证据路径的复审各做一次，不预先告诉模型证据对应关系。测试前冻结模型版本、提示、评分与等额推理上限。200 道单题每题一次初答、两次复审，一轮至多 600 次调用。记录实际消耗、耗时、失败与费用。
3. **可复核的公开材料。** 评分完成后公开合成题、提示、评分脚本和逐题变化，模型输出依再分发条款处理。邀请独立评审复算，保留负结果。

主要指标是留出题中一对两题的判断和证据依据同时正确的比例。分别记录错误确立、错误排除、遗漏冲突和可判却放弃的情况。合理未定单独计分。若成对正确率没有提高，或错误减少只来自更多弃判，先修订方法，暂不扩大实验。

[发起研究合作讨论](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot&body=Organization%20or%20research%20group%3A%20%0AProposed%20collaboration%3A%20%0APublic%20program%20link%20%28optional%29%3A%20%0A%0APlease%20keep%20confidential%20details%20out%20of%20this%20public%20issue.)。这是公开渠道，只需提供公开项目链接或合作方向，请勿填写私密资料。

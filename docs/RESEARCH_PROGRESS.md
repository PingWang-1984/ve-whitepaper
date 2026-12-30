# VE · 研究进展与资产 / Research progress and assets

[English](#english) · [理论原型](THEORY_PROTOTYPE.md) · [工程蓝图](ENGINEERING_ROADMAP.md) · [理论入口](../whitepaper/) · [研究札记](../RESEARCH.md) · [项目参考](PROJECT_REFERENCE.md) · [首页](../README.zh-CN.md)

VE 的核心资产不是当前程序的成熟度，而是可逐条解释、提出反例并接受检验的理论原型，以及将理论转化为工程问题的研究路径。下面列出已经公开的成果、可复核的软件行为和尚未完成的工作；不把设计当实现、回归测试当实证、试验方案当结果，也不以虚构的完成百分比衡量理论研究。

核对范围：[已公开主分支基准 f9a73c7](https://github.com/PingWang-1984/ve-whitepaper/tree/f9a73c791f8c23aecfafd725a3f2779c8a0994aa) 与 [R3 内部AI辅助复核快照 1772efc](https://github.com/PingWang-1984/ve-whitepaper/tree/1772efc3819b49373fcd402b174d23d953c546de)，以及[已核查公开主分支 e454db9](https://github.com/PingWang-1984/ve-whitepaper/tree/e454db9ba9716404f3623f1f573217491d0b5be4)。R3 新增可运行的缺陷复现，当前公开快照已包含同一脚本，不能倒算为 f9 当时的能力；本展示资产仅记录明确的公开证据，不把未公开研究算作完成项。就该固定公开快照而言，没有供独立重算的真实模型对照或自然实证报告；本账本不评价未公开工作。

## 公开资产与状态

| 研究资产 | 状态与可核验依据 | 边界 |
| --- | --- | --- |
| **理论原型** | **已公开**：[白皮书1.1.2](../whitepaper/zh-CN.md)，涵盖四界、物—理映射、命题锚定、判定条件与系统边界；[阅读导览](../whitepaper/) | 理论文本和形式定义，不是已经证明的普遍认识论。 |
| 理论版本与存档 | **已公开**：[1.1.2校订说明](../whitepaper/releases/v1.1.2.md)、[五语PDF、Markdown及引擎ZIP](../whitepaper/releases/v1.1.2/)及[校验清单](../whitepaper/releases/v1.1.2/SHA256SUMS.txt) | 简中为依据；译本仍需语义审读。历史归档不等同当前main。 |
| 候选规则与反例 | **已公开的思想实验**：[从物到理](../RESEARCH.md)（左与西、举手请求等） | 明确可区分观测与同编码异结论的例子；不是自然实验、模型评估或已获自动发现能力。 |
| 实验性引擎 | **有限实现**：[Engine 0.4.1](../engine/v0.4/README.md)、[接口及输入责任](../engine/v0.4/docs/evidence.md) | 实现部分中文句式、结构化材料匹配、可达反循环预检与分路径判定；不独立认证所有来源、推导或任意命题。 |
| 实际离线执行 | **可复现的软件结果**：[演示](../engine/v0.4/demo.py)、[步骤和实际输出](../engine/v0.4/docs/demo-walkthrough.md) | 同一合成半年记录的四句结果为支持、排除、未完成检验、解析偏差且未完成检验；输入可信度为设定，非程序认证。 |
| 有限回归 | **已运行并有记录**：[b58d公开CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52528752995)、[f9公开CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52534698313)、[测试代码](../engine/v0.4/tests/test_determination.py) | 三节点图与锚状态13,824组合是给定输入的有限回归，不是现实判断准确率。b58d Windows Python3.10/3.12各57/57；Linux52/57，五项已知词义测试失败；历史套件19/19。f9 CI成功沿用兼容策略。[e454 CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52551295164) 同为 Windows 57/57、Linux 52/57（5项已知失败）、历史套件19/19，归档校验通过。 |
| 已知失败 | **已离线复核**：[公开说明](../engine/v0.4/docs/demo-walkthrough.md#已知失败路径离线合成复核)：否定丢失、时间/事实状态错配、遗骸被当活体 | 定向合成夹具；不是现实来源错误率或理论整体反证。[可运行离线复现](../engine/v0.4/docs/known_failure_repro.py) 出现在后续固定审查版本 R3，而非 f9 基准；e454 公开快照含同一脚本，路径修复尚未完成。脚本不是现有 CI 的测试步骤。 |
| 独立标注与评估 | **已公开方案，尚未运行**：[PILOT](../PILOT.md#中文)、[合成评分器自测](../pilot/score_example.py) | 比较普通与结构化复审提示；不是VE引擎的组件级对照或现成准确率。 |
| 共享真值库、超图谱、分布式节点、自动发现缺失条件 | **拟议工程架构/长期研究**：[白皮书原文](../whitepaper/zh-CN.md)、[原型边界](../engine/v0.4/README.md) | 尚无可公开核验的运行系统或跨领域评估，不标为已建成。 |

## 里程碑与引用

- 2026-12-17：GitHub正式发行 [v1.1.1 / Engine 0.4.0](https://github.com/PingWang-1984/ve-whitepaper/releases/tag/v1.1.1)，作者中文1.0.4为底本，15章及附录A–C。对应版本 DOI [10.5281/zenodo.25331081](https://doi.org/10.5281/zenodo.25331081)；[概念 DOI 10.5281/zenodo.22899298](https://doi.org/10.5281/zenodo.22899298)标识版本家族，不标识较新的main内容。

- 2026-12-18校订：白皮书1.1.2修订锚定、属性否定、观测与悬置判定，并提供五语档案及Engine 0.4.1快照。[修订依据与摘要](../whitepaper/releases/v1.1.2.md)。正式GitHub Latest仍是v1.1.1；新版主分支资料与历史发布标识须分开引用。

- 固定 b58d2505：当前有限软件演示、测试与已知缺陷可被复查；固定 f9a73c7：更新双语入口及公开失败说明，属于文档更新而非理论或引擎能力的新突破。

- 后续审查版本 1772efc 增加了阅读入口与可复现失败脚本，并通过[该固定候选的 CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52541415611)。该复核是AI协作者与独立程序的内部核验，不是外部同行评议；该证据单列，不作为上述 f9 快照已经有的能力。候选13条定向合成夹具中6条复现预期不符、7条对照符合；这不产生总体错误率。

引用请注明白皮书版本与章节；引用软件则记录提交、环境、命令和实际输出。[引用元数据](../CITATION.cff)。

## 下一步如何验收

1. **理论与语义审读。** 固定原文版本、命题读法、对象/关系/界域/时间和必要证据；以成对反例及明确的反证条件检查所声明的规则。审读译本的量词、否定、时间和理论术语，单列尚未解决分歧，不静默改稿。

2. **先复现边界，再扩展实现。** 每个已知失败写明最小输入、预期、实际、提交和环境；由独立程序或复核者复现。修复后既要失败夹具转为符合预期，也要先前对照继续通过；保留旧版本和失败记录。

3. **冻结独立标注。** [拟议试验](../PILOT.md#中文)计划100对（200题）中文最小对照，两名评审者各盲标一次（400条一审），保留分歧及裁定理由；按情景家族冻结20对开发和80对留出，保存案例、参考标注、分割、提示及哈希。如参考无法可靠确定，先停止修订，不能在看到模型答案后排除难题。

4. **有明确条件的有限对照。** 同模型、同一次初答、同证据、相同输入/输出额度；两臂独立复审，最多600次调用（留出480），费用上限及资源另行授权。按全部80对留出计算两题判词及关键证据/缺口和冲突同时正确的比例；公开四格成对结果、百分点差、覆盖率、引入错误/纠正及缺答失败数，按家族依赖谨慎估计不确定性。缺失计失败，不移出分母。若没有改善，或误判减少仅来自更多可决弃判，不扩大试验。

5. **独立复现与公布。** 在许可允许范围公开冻结数据、标注分歧、代码/评分器、模型与依赖版本、种子、哈希、调用/费用与结果；请独立评估者从冻结包重算。正负结果都保留，任何结论仅限实际检验的命题、模型和样本。若要主张VE组件有独立工程增益，须再做记录真实组件调用的对照，而非把提示试验当组件证据。

## English

[中文](#公开资产与状态) · [Theory prototype](THEORY_PROTOTYPE.md#english-guide) · [Engineering roadmap](ENGINEERING_ROADMAP.md#english) · [Whitepaper](../whitepaper/) · [Research notes](../RESEARCH.md#english) · [Project reference](PROJECT_REFERENCE.md#english) · [Home](../README.md)

VE's primary research asset is a theoretical prototype with explicit claims, counterexamples and possible engineering tests. Software maturity, theoretical validity and empirical support are distinct. No completion percentage is asserted. Evidence is scoped to the [public baseline f9a73c7](https://github.com/PingWang-1984/ve-whitepaper/tree/f9a73c791f8c23aecfafd725a3f2779c8a0994aa) and [internally reviewed snapshot R3 1772efc](https://github.com/PingWang-1984/ve-whitepaper/tree/1772efc3819b49373fcd402b174d23d953c546de), together with the audited [public main snapshot e454db9](https://github.com/PingWang-1984/ve-whitepaper/tree/e454db9ba9716404f3623f1f573217491d0b5be4). The runnable failure reproductions were not in the baseline but are present in e454. This public snapshot does not establish a reproducible empirical model comparison; unpublished work is outside this ledger.

| Asset | Status and evidence |
| --- | --- |
| Theory and formal conditions | Public [Whitepaper 1.1.2](../whitepaper/zh-CN.md), [revision notes](../whitepaper/releases/v1.1.2.md#english) and [five-language archives](../whitepaper/releases/v1.1.2/). Chinese governs; translations need semantic review. Not proof of a general epistemology. |
| Rule testing | Public [research notes](../RESEARCH.md#english): thought experiments and constructed counterexamples, not empirical or automated-discovery results. |
| Research software | [Engine 0.4.1](../engine/v0.4/README.md#english), limited Chinese parsing and structured evidence-path checks; [demo and exact results](../engine/v0.4/docs/demo-walkthrough.md#english). Synthetic records are stipulated, not authenticated. |
| Executed software regression | [b58d CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52528752995), [f9 CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52534698313). 13,824 finite graph/anchor combinations; Windows 57/57 on both tested Python versions, Linux 52/57 with known failures, historical suite 19/19 at b58d. [e454 CI](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52551295164) reports the same test counts and successful archive checksums. Not unseen-claim accuracy. |
| Reproduced failures | [Documented synthetic cases](../engine/v0.4/docs/demo-walkthrough.md#known-failure-paths-offline-synthetic-review): lost negation, event/factual-status mismatch, remains treated as living. A [focused runnable reproduction](../engine/v0.4/docs/known_failure_repro.py) is in the later reviewed snapshot, not f9; 6 mismatches and 7 matching controls in 13 directed fixtures do not estimate population error rates. |
| Independent evaluation | [Proposed pilot](../PILOT.md) and [synthetic scorer](../pilot/score_example.py): protocol and software self-test available, formal evaluation not run. |
| Shared truth repository, hypergraph and distributed nodes; autonomous identification of missing distinctions | Proposed architecture and open research. No operational public system or cross-domain evaluation is claimed. |

The formal GitHub Latest remains [v1.1.1 / Engine 0.4.0](https://github.com/PingWang-1984/ve-whitepaper/releases/tag/v1.1.1) (December 17, 2026), associated with [version DOI](https://doi.org/10.5281/zenodo.25331081). The [concept DOI](https://doi.org/10.5281/zenodo.22899298) identifies the version family, not the later main snapshot. Whitepaper 1.1.2 and Engine 0.4.1 are public main/archived assets; cite version, section, commit, environment and command precisely ([citation metadata](../CITATION.cff)).

**Next evidence gates:** independently audit theory/translation and minimal counterexamples; reproduce and preserve software failures before repair. Freeze 100 Chinese minimal pairs with two independent annotators and recorded disagreements, family-split 20 development/80 held-out pairs. Compare ordinary and structured review using identical initial answers and budgets; at most 600 calls, including at most 480 held-out calls, subject to separate resource authorization. Score all 80 pairs, report errors, abstentions, failure counts, four paired outcome cells and uncertainty accounting for family dependence. Publish reproducible materials where permitted, including negative results. Do not scale an incomplete/failed trial or one whose apparent gain merely increases abstention. A prompting intervention is not evidence of a VE component effect. External replication must recompute results from frozen artifacts.

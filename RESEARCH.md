# 从物到理，当全部候选都错了

[English](#english) · [白皮书第十一章 · 1.1.2 固定版](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L1487) · [返回首页](README.md) · [理论原型](docs/THEORY_PROTOTYPE.md) · [研究进度](docs/RESEARCH_PROGRESS.md)

这是一份关于认识如何形成、表达并接受现实检验的研究札记。若首次了解 VE 的理论问题，先读[中文首页](README.zh-CN.md)或[白皮书](whitepaper/zh-CN.md)。

下文的例子是思想实验和手工构造的对照，供读者复核。它们不进入真值库，也不代表引擎已经获得这些能力。

## 一次转身

设想一百万光年外有一个文明 B。它有自己的符号系统。我们得到一批记录，每次 B 的观测者面向北方，都会用同一个符号标记正西边的石头。我们猜这个符号表示“左”。另一位研究者猜它表示“西”。

只要观测者始终面向北方，两种解释就能一直相安无事。现在让观测者站在东西两块石头正中，原地转身面向南方。先把两种预期写下来。“左”预期标记移到东边的石头，“西”预期标记留在原处。接着才看下一条记录。

不必预设 B 拥有与我们一一对应的词汇。即使 B 选择了东边的石头，也可能还有第三种解释。我们只获得了一项有边界的进展。**在这次检验中，两条同样符合旧记录的规则，终于有了不同的后果。**

这就是第十一章“物—理映射”留给工程的一个问题。物可以先于命名而存在。有限的观测者可以借助已有象征系统捕获、表达并检验现象中的关系；已有结构还可以支持推导；当它不足以覆盖新现象时，则需要另行捕获新的候选理。这里检验的是一个意义尚未确定的既有符号，并不意味着每次观测都要创造新符号。要让另一位观测者检验这里的“理”，我们得保留石头的位置、人的朝向、符号指向谁，以及观测发生的时间。只留下译词“左”，恰好丢掉了最有用的材料。

## 四条规则为何会一起出错

考察一句具体的断言，“乙有意拒绝了甲的举手要求”。先给程序三个条件。

- A　现场有人要求另一人举手。
- B　现场有人没有举手。
- C　至少有一名没有举手的人正是被要求者。

表中每行都是独立的假设情景。意图由案例明确给出。真实场景中，旁观者仅凭姿势无权确认他人的内心体验。

| 情景 | A | B | C | 按情景设定，断言是否成立 |
| --- | --- | --- | --- | --- |
| 甲要求乙举手。乙听见后有意拒绝，手没有举起。 | 1 | 1 | 1 | 是 |
| 甲要求乙举手。乙举手了。丙没有接到要求，也没有举手。 | 1 | 1 | 0 | 否 |
| 甲要求乙举手。乙想遵从，但因伤无法举手。 | 1 | 1 | 1 | 否 |

请先遮住第三行。只允许从 A、B、C 中选取一个或多个条件，并要求所选条件同时满足。七种组合中，有四种符合前两行，分别是 `C`、`A ∧ C`、`B ∧ C`、`A ∧ B ∧ C`。最短的只剩一个条件。

揭开第三行。四种候选全错。第一行与第三行的编码完全相同，任何只读取这三位的确定性程序都会给出相同答案。换一个更强的分类器也无法从这三位中找回已经丢失的区别。

现实材料如果只记载了乙没举手，程序应说明还缺哪些依据。案例标签如果有误，应回到原件复核。若两行确实成立，就需要重新考察行动能力、是否收到要求以及哪些证据足以支持“有意拒绝”。把“乙拒绝了”直接加作第四个条件，只会把结论藏进输入。

## 一个词怎样误导一次检验

以“革命”为例。一个待检验的候选规则是“存在压迫，并且存在针对该压迫的反抗”。如果一起反抗立即被镇压，它仍然可以检验“成功是否必要”。如果有人夺取政权并自称革命者，宣言可以证明这个称谓被使用过。要判断事件是否符合候选规则，还需要独立辨认压迫、反抗以及两者的联系。

困难在于，若我们只挑选自称革命的事件，命名者就替我们挑了样本。若我们只挑选符合候选规则的事件，定义就替我们给出了答案。两条路都会让规则显得异常稳固。这里的“反抗”本身也有未解决的边界。研究应当允许这些问题继续敞开。

## 证据记录与判词，不是同一件事

VE 1.1.2 的 [§7.3.3](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L1117-L1119) 要求先保留“我刚才在电脑屏幕上看见了北京正在下雪”的观测报告语境。这里至少有四项待核查的事情：观看者的亲身体验、屏幕当时显示的内容、北京何处何时实际下雪，以及显示内容与该事件的对应关系。观看时刻不自动等于降雪时刻；一句话也未保证画面来自直播或覆盖全市。别人可以核查公开出现过这条报告，但不能替体验者确认其私人经验。屏幕上文字的存在、文字表达的命题和室外的降雪事件不能互相代证。

这一区分也适用于普通公开资料：词项有名称不等于复合断言的所指已锚定；锚定成立不等于目标时段的存在已确认。检索没有材料，应记录存在检验未完成，而不是确认不存在。只有在相应读法、关系、范围及时间内的充分排除依据才能支持“假”。同一通稿的多个转载也不是多次独立观察；依赖链没有封闭循环，仍不代表其来源和论证已经认证。参见 [§7.5–7.6](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L1231-L1299) 与 [A.5](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L3320-L3354)。

目前公开引擎能够对若干已结构化的证据路径施加这些有限检查。例如在 2024 年中国苹果产量的合成报告中，半年数据被拒作全年等量比较；同范围、同年度的两条充分但相反记录分列，合并判词留空。**这不意味着程序已自行找到原始证据、验证来源独立性或理解任意命题。** 人或适配器仍须核对材料并构造输入。见[证据接口、离线复核与边界](engine/v0.4/docs/evidence.md)。

## 什么结果值得相信

我们希望有一天，即使规则的提出者与模型意见一致，程序也能找到双方遗漏的情景，说明旧规则会作出什么预测，提出可以独立核对的检验，并保留被反例推翻的旧版本。另一位研究者应当能在不预先认同结论的情况下复核全过程。有限案例通过了检验，全称命题的证明责任仍在。

这项工作的潜在意义在于，把“从观察中获得知识，再让现实纠正它”的一部分过程交给可公开检验的程序。能否跨领域复现，仍是研究问题。

欢迎通过 [Issues](https://github.com/PingWang-1984/ve-whitepaper/issues) 提交一对有区分力的案例。请写明待检验的规则、两例改变了什么、预期为何不同，以及如何独立确认这个差异。请标明假设与实测，注明版本。涉及真人时只使用可公开材料。

## English

### When every candidate fails

This note develops the question of how understanding is formed, expressed and tested against the world. Start with the [English homepage](README.md) or the [whitepaper](whitepaper/en.md) for VE's theoretical framework.

This research note uses thought experiments and hand-built contrasts. They carry no evidential weight as observations of real events. The procedure below is a test for a research program, not a claim about the capabilities of the released software.

Imagine a civilization a million light-years away. In every record we have, an observer faces north and uses a sign for a stone to the west. One researcher translates the sign as *left*. Another translates it as *west*. Put the observer between two stones on an east–west line. Have them turn south without moving either stone. Before looking at the next record, write down the predictions. *Left* selects the eastern stone. *West* still selects the western one.

The test can separate these two readings even if no word in that civilization corresponds exactly to ours. A third interpretation may still fit. Chapter 11 asks how finite observers use symbolic systems to capture and test relations in physical phenomena. Existing signs and relations need not be reinvented for every observation. A translation alone would have erased the observer’s orientation, the stones’ positions, the sign’s target and the time of observation.

### A counterexample you can check by hand

Consider the claim “B deliberately refused A’s request to raise a hand.” Encode three features. **X** means someone requested a raised hand. **Y** means someone did not raise a hand. **Z** means at least one person who did not raise a hand was asked to do so. Each row is a separate synthetic case. The cases stipulate intent. Posture alone cannot establish someone else’s experience.

| Case | X | Y | Z | Claim under the stated assumptions |
| --- | --- | --- | --- | --- |
| A asks B. B hears and deliberately refuses. | 1 | 1 | 1 | Yes |
| A asks B. B complies. C was never asked and keeps a hand down. | 1 | 1 | 0 | No |
| A asks B. B wants to comply but cannot move the injured arm. | 1 | 1 | 1 | No |

Hide the last row. Of the seven nonempty conjunctions, four fit the first two cases. They are `Z`, `X ∧ Z`, `Y ∧ Z` and `X ∧ Y ∧ Z`. Reveal the last row. All four fail. Any deterministic rule that receives only those three bits must treat the first and third cases alike.

A reviewer can question the labels, the evidence or the choice of features. If the cases stand, examine capacity to act, receipt of the request and what would distinguish intent from inability. Adding “B refused” as a feature would put the conclusion into the input.

### When a name selects the evidence

Consider a proposed reading of *revolution* as resistance directed against oppression. A revolt suppressed immediately can challenge a requirement of success. A proclamation can establish that someone claimed the name. Evidence for the underlying relationship still has to identify the oppression, the resistance and their connection. Selecting examples by self-description lets the speaker choose the sample. Selecting only cases that fit the rule lets the rule choose its own verdict. The boundary of *resistance* remains open.

### An evidence record is not a certified verdict

[Section 7.3.3](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L1117-L1119) of the governing Chinese text (1.1.2) asks us to retain the experiential context of “I just saw that it was snowing in Beijing on my computer screen.” Separate the person's first-person experience, the content displayed, the actual place and time of the snowfall, and whether the display corresponds to that event. The time of viewing is not automatically the time of snowfall; the statement does not establish a live stream or snowfall throughout Beijing. A public record may establish that someone made the report without certifying the experience of its speaker. Nor does the existence of displayed words establish the event they describe.

The same distinction applies to ordinary records. Identifiable words do not settle the referent of a composite claim; successful anchoring does not establish existence in the target period. Failure to retrieve material leaves an existence check open. A false verdict needs sufficient exclusion within the specified reading, relation, scope and time. Republishing a single report does not create independent observations, and passing a circularity check does not authenticate a source or argument. See [§7.5–7.6](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L1231-L1299) and [A.5](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md#L3320-L3354).

The released engine performs limited checks on structured evidence paths. In its synthetic annual-production example, a half-year figure cannot settle an annual comparison, and contrary qualifying records remain separate without a combined verdict. This does not establish that the engine finds primary evidence autonomously, verifies source independence or understands arbitrary claims. See the [evidence interface and offline checks](engine/v0.4/docs/evidence.md) for the implemented boundary.

A demanding test of VE would be a program that finds a case overlooked by both the author and the model, predicts where competing accounts diverge and preserves the record of any revision. A third party should be able to check that revision without accepting the definition in advance. Success on a finite set still leaves a universal claim open.

The larger research question is how much of the work of learning from observation and correcting a mistaken rule can be made executable and independently reproducible. [Contribute a pair of cases](https://github.com/PingWang-1984/ve-whitepaper/issues) with a candidate rule, the changed condition, divergent predictions and a way to check the difference. Mark assumptions, observations and versions separately. Use public or synthetic material only.

[CC BY-SA 4.0](LICENSE) · [Whitepaper 1.1.2 · fixed English edition](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/en.md) · [Governing Simplified Chinese edition](https://github.com/PingWang-1984/ve-whitepaper/blob/9d7fb8885a68475526b78d6be473b29a7e002c37/whitepaper/zh-CN.md)

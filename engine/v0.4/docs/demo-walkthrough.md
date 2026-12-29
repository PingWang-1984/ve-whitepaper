# 离线演示详解 · Offline demo walkthrough

[English](#english) · [中文首页](../../../README.zh-CN.md) · [README](../../../README.md) · [接口与失效边界](evidence.md)

本页保存公开软件的可运行合成示例。它们是离线回归和教学，不是现实农业数据或机器真值判定准确率；不演示理论原型中的左右／东西思想实验。

## 同一份观察，能回答哪几个问题？

假设一份报告记录了 **2024 年 1 至 6 月，中国苹果实际产量 4800 万吨**。这是一条合成记录，不是真实农业统计。演示假定所提供的报告可信、数量单位一致。

- **支持** ·「2024年中国有苹果吗？」在记录时段内，至少存在过一个实物实例。
- **排除** ·「2024年中国没有苹果」。该时段内的一个实例，足以排除这个不存在的断言。
- **未定** ·「2024年中国苹果产量超过5000万吨」。记录只覆盖半年，全年可能为 4900 万吨，也可能为 5100 万吨。两者仅是人工构造的可能情况，不是额外证据。
- **读法待核 · 未定** ·「2024年中国苹果存在。」一种读法是「2024 年，中国境内存在苹果」；另一种把「中国苹果」视作名称或类别。解析器实际将对象读成「中国苹果」，范围读成「地球」。程序保留原解析与未定判词，不擅自改写为正确读法。

VE（Veritas Enuntiationis）是 [P. Wang](https://github.com/PingWang-1984) 发起的开放研究项目。它研究机器如何将命题锚定到对象、关系、范围与时间都相符的证据，并避免将证据不足当作反证。

## 运行演示

使用 Python 3.10 或更高版本及标准库。请克隆 **main** 主分支取得最新演示。离线运行无需模型、账号或 API 密钥。

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper
python -B -X utf8 engine/v0.4/demo.py --same-record
```

查看实际解析、判词、材料被排除的原因及证据路径：

```sh
python -B -X utf8 engine/v0.4/demo.py --same-record --json
```

同一条合成记录与四条命题均交给公开的[解析器](../language.py)和[判定程序](../engine.py)。读法待核是演示额外添加的警示，不是解析器自动识别歧义的能力。引擎实际判词留空，状态为存在检验未完成。

### 旧版覆盖示例：同一个数字，不同的证据

![合成示例。半年 4800 万吨，全年断言未定。全年 4800 万吨可排除，全年 5200 万吨可支持。两份全年记录抵触时，保留两条证据路径。](coverage-zh.svg)

```sh
python -B -X utf8 engine/v0.4/demo.py
```

```text
A    OPEN       no qualifying record
B    REFUTED    row B SCOPED_EXCLUSION
C    SUPPORTED  row C WITNESSED
B+C  CONFLICT   row B SCOPED_EXCLUSION | row C WITNESSED
```

A、B、C 均为虚构记录。同时给出 B 和 C 时，程序分别保留两条相互抵触的证据路径，总判词留空。加上 `--json` 可查看完整审计记录。


## 已知失败路径（离线合成复核）

在固定公开 0.4.1 [提交 b58d2505](https://github.com/PingWang-1984/ve-whitepaper/tree/b58d2505e139d062cfdbc3042747daf9439fa510) 上，下列三组材料曾由独立程序使用不同的合成输入复现。它们不代表真实网站的错误率或理论整体的反证。主程序尚未修复这些路径；以下是工程层的已知限制。

- 中文 “从未有” 与 “从未有过” 在同一正产量记录中可分别被读成存在与不存在。[解析器](../language.py) 先去掉“从未”，但仅转换“存在”及“有过”。这会把错误读法交给判定器。
- [果品产销适配器](../engine.py) 对整篇材料寻找年份与数值句。把同一合成产销数值标为旧年历史或纯假设，仍可能生成当前年观察记录。证据原件与所指事件的关系未充分核实。
- [物种记录适配器](../engine.py) 可接受相同物种、时间、地点、人工观察质量字段但备注为死亡遗骸的记录；[灭绝推理](../reasoning.py) 可能将其用作存活实例。这不是对现实物种数据库的统计评价。

读者可在已有 [离线测试](../tests/test_auto.py) 的内存信源夹具及上述入口上加入分别只改变否定、事发年份/事实状态、活体条件的正反对照。必须核对原句、原始材料、解析目标与实际判词，不以事后修正的读法代替程序输出。

### 三组失败的一键离线复现

为复现下述冻结结果，使用包含该脚本的固定提交（审阅期间 main 可能尚未包含新文件）：

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper
git checkout ae80291fda7a207ea00e18b6901425f76bc97dfe
python -B -X utf8 engine/v0.4/docs/known_failure_repro.py
```

[合成输入与脚本](known_failure_repro.py) 给出每条断言、预期证据状态、实际判词及原因码。已在同一公开引擎代码上实际运行：13 条定向夹具（不是独立自然样本），其中 6 条与预期不符、7 条对照符合。它们只用于复现已知缺陷，不估计现实错误率，也不检验 VE 整体理论。

| 路径（材料均为合成） | 预期 | 当前实际 |
|---|---|---|
| C1 · 日本从未有香蕉，另给同国2023年正产量 | 假 | 真（否定丢失） |
| C2 · 2025年猕猴桃公报数字被标为2024历史或纯假设 | 对2025年存在及不存在均留空 | 存在真、不存在假 |
| C3 · 虚构物种仅有2025年观察旧遗骸的记录，问2024年灭绝 | 留空 | 假（遗骸当作活体） |

脚本含当前实测、活体、普通否定等对照，缺少模拟应答时不会查询网络；输出的 `null` 是未完成检验，不是“假”。

## English

[中文首页](../../../README.zh-CN.md) · [README](../../../README.md) · [Evidence interface](evidence.md#english)

These are runnable synthetic software examples, not real agricultural statistics, a measure of truth-judgment accuracy, or the left/west thought experiment in the theory prototype.

## What can one observation establish?

Suppose a report records actual apple production in China: **48 million tonnes, January–June 2024**. This record is synthetic, not a real agricultural statistic. For this demo, assume the supplied report is reliable and the quantities use the same units.

- **SUPPORTED** · “Were there apples in China in 2024?” At least one physical instance existed during the recorded period.
- **REFUTED** · “There were no apples in China in 2024.” An instance in that period excludes the stated absence.
- **OPEN** · “China's 2024 apple production exceeded 50 million tonnes.” The record covers only half the year. Annual totals of 49 or 51 million tonnes both fit the record. These are invented possibilities, not evidence.
- **READING REVIEW · OPEN** · “2024年中国苹果存在。” One reading is “Apples existed in China in 2024”; another treats “Chinese apples” as a category or name. Actual parse: item `中国苹果`, area `地球` (“Earth”). The reading needs review; no verdict and no silent rewrite.

VE is an open research project by [P. Wang](https://github.com/PingWang-1984). It asks how a machine can connect a claim to evidence with the right object, relationship, scope and time, without turning insufficient evidence into a false verdict.

## Run the demo

Python 3.10+ and the standard library. Clone **main** to get the current demo; it runs offline without a model, account or API key.

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper
python -B -X utf8 engine/v0.4/demo.py --same-record
```

Inspect the actual parses, verdicts, rejected evidence and source paths:

```sh
python -B -X utf8 engine/v0.4/demo.py --same-record --json
```

The same synthetic record goes through the published [parser](../language.py) and [evaluator](../engine.py) for all four claims. The reading-review warning is added by the demo; it is not automatic ambiguity detection by the parser. The engine leaves the verdict unset and records the existence check as incomplete.

### Previous coverage example: one number, different evidence

![Synthetic example. A half-year figure of 48 million tonnes leaves the annual claim open. Full-year figures of 48 and 52 million refute and support it respectively. With both annual reports, VE keeps both paths.](coverage.svg)

```sh
python -B -X utf8 engine/v0.4/demo.py
```

```text
A    OPEN       no qualifying record
B    REFUTED    row B SCOPED_EXCLUSION
C    SUPPORTED  row C WITNESSED
B+C  CONFLICT   row B SCOPED_EXCLUSION | row C WITNESSED
```

A, B and C are invented reports. With B and C together, the engine retains both contradictory paths and leaves the combined verdict unset. Add `--json` for the complete audit trail.


## Known failure paths (offline synthetic review)

At the fixed public Engine 0.4.1 [commit b58d2505](https://github.com/PingWang-1984/ve-whitepaper/tree/b58d2505e139d062cfdbc3042747daf9439fa510), independent programs reproduced the following with different synthetic inputs. They are not estimates of real-world source error rates or refutations of the overall theory. These software paths remain unfixed.

- The Chinese forms “从未有” and “从未有过” (both expressing never having existed) can be interpreted with opposite polarity on the same positive production record. The [parser](../language.py) removes “从未” but converts only “存在” and “有过”, passing the wrong reading to the decision path.
- The [harvest adapter](../engine.py) matches a year's text and a number sentence anywhere in the report. A synthetic number explicitly presented as an older year's historical record or a hypothetical example can still be assigned to a current-year event.
- The [species adapter](../engine.py) may accept matching species, time, location and observation fields even when remarks describe dead remains; [extinction reasoning](../reasoning.py) may treat it as a living instance. This is not an assessment of the real-world species database.

To review, adapt the in-memory fixtures in the existing [offline tests](../tests/test_auto.py) to vary only negation, event year/factual status, or whether the individual is alive, while retaining positive controls. Compare the exact claim, supplied material, parsed target and actual verdict; never substitute an after-the-fact corrected reading for program output.


### Run the three known failures offline

Use the pinned commit that includes the script and the reproduced fixtures; main may not contain the new file during review:

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper
git checkout ae80291fda7a207ea00e18b6901425f76bc97dfe
python -B -X utf8 engine/v0.4/docs/known_failure_repro.py
```

The [synthetic fixtures and script](known_failure_repro.py) print the claim, expected evidential status, actual verdict and reason code. Running the same public engine code produced 6 mismatches and 7 matching controls out of 13 deliberately targeted fixtures. This is not a random real-world sample, error-rate estimate, or test of VE's overall theory.

| Path (all evidence synthetic) | Expected | Actual |
|---|---|---|
| C1 · a negative claim that bananas never existed in Japan, with positive 2023 production | false | true (negation lost) |
| C2 · a 2025 kiwifruit report whose figures are explicitly from 2024 or hypothetical | both 2025 existence and absence remain open | existence true, absence false |
| C3 · a fictional species, with only old remains observed in 2025, claimed extinct in 2024 | open | false (remains treated as living) |

Positive and negative controls are retained; missing mock responses are never retrieved from the network. A `null` verdict means an incomplete check, not false.


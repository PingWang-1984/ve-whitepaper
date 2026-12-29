# VE · 句式之真

[English](README.md) · [运行演示](#运行演示) · [检查证据与局限](#证据与局限) · [阅读白皮书](#论文与软件) · [支持研究](#支持研究)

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

同一条合成记录与四条命题均交给公开的[解析器](engine/v0.4/language.py)和[判定程序](engine/v0.4/engine.py)。读法待核标记仅指出实际解析发生偏差，不替换程序的判词。

### 旧版覆盖示例：同一个数字，不同的证据

![合成示例。半年 4800 万吨，全年断言未定。全年 4800 万吨可排除，全年 5200 万吨可支持。两份全年记录抵触时，保留两条证据路径。](engine/v0.4/docs/coverage-zh.svg)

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

## 证据与局限

[证据解释与失败案例](engine/v0.4/docs/evidence.md)详细说明程序检查了哪些问题，以及尚不能证明什么。

- **证据由外部提供。** 两个演示都以整理好的结构化记录为输入，假定来源可信。从任意文本中识别正确的日期、指标、事件和来源，仍是独立问题。评审者或来源适配器须核实证据及覆盖充分性、外部锚点等条件；引擎检查其适用性，不保证来源普遍真实或彼此独立。
- **形式回归。** [直接枚举对照测试](engine/v0.4/tests/test_determination.py)核对了固定起点的三节点有向图与锚点状态的全部 **13,824 种组合**。这是给定图上的有限软件回归，不是对现实论证的实证验证，也不是准确率。
- **尚待研究。** 引擎只覆盖部分中文句式，不能可靠列出任意复合句的全部读法，也不能找回输入已经丢失的区别。[研究札记中的两个情景](RESEARCH.md)编码完全相同，却要求相反答案。

从仓库根目录运行回归测试：

```sh
cd engine/v0.4
python -B -m unittest discover -s tests -v
```

**本次主分支更新的核验状态：** 演示测试 5/5、历史 Engine 0.1 测试 19/19 通过；译本同步结构检查通过（并非语言准确性评估）。干净 Linux 基线 49/54 通过，更新后 52/57 通过，仍是同样五项与 Windows 简繁转换相关的旧词义测试失败。更新后的 Windows 套件在 Python 3.10 和 3.12 上均通过 57 项测试（[GitHub Actions 验证记录](https://github.com/PingWang-1984/ve-whitepaper/actions/runs/52527835572)）。这些是软件测试数量，不是陌生命题的真值判断准确率。

在同目录运行 `python app.py` 可启动实验性中文界面。**联网核查可能将检索词发送给外部服务。** 请只使用公开或虚构材料，详见[操作指南与隐私边界](engine/v0.4/README.md)。

## 从物到理

想象一个始终面朝北方的观察者。他左边的石头总在西边。什么样的观测才能区分「左」与「西」？石头不动，人转身朝南。

VE 研究观察被压缩成词与规则时丢失了哪些区别，以及什么新观测可以区分现有证据仍允许的不同解释。长期目标是让系统在当前解释错误时也能发现遗漏的条件。这还要求分清记录中的陈述、它所指的实际事件和亲历者自身的体验。现有原型只实现了这些研究问题的一部分。

## 论文与软件

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22899298.svg)](https://doi.org/10.5281/zenodo.22899298)

[简体中文 · 原文](whitepaper/zh-CN.md) · [繁體中文](whitepaper/zh-TW.md) · [English](whitepaper/en.md) · [Français](whitepaper/fr.md) · [Español](whitepaper/es.md)

- **当前 main 主分支：** [白皮书 1.1.2](whitepaper/) · [修订说明](whitepaper/releases/v1.1.2.md) · [五语 PDF 与 Markdown](whitepaper/releases/v1.1.2/) · [Engine 0.4.1 源代码与指南](engine/v0.4/) · [译本同步](whitepaper/README.md#sync)。
- **历史归档：** [Engine 0.4.1 ZIP](whitepaper/releases/v1.1.2/VE-Engine-0.4.1.zip) 保持原样，不包含 `demo.py`；运行首页演示请使用 main。
- **GitHub Latest 正式发行：** [v1.1.1 / Engine 0.4.0](https://github.com/PingWang-1984/ve-whitepaper/releases/tag/v1.1.1)，已核实的[版本 DOI 10.5281/zenodo.25331081](https://doi.org/10.5281/zenodo.25331081) 对应该版本。[概念 DOI 10.5281/zenodo.22899298](https://doi.org/10.5281/zenodo.22899298) 对应版本家族；两者均不能标识 main 上较新的内容。
- [历史 Engine 0.1 桌面与批处理工具](engine/README.zh-CN.md) · [提交可复核反例](https://github.com/PingWang-1984/ve-whitepaper/issues)。

简体中文为原文，其他四种为译本。同步工具核查结构对齐，译义仍需人工审阅。参见[引用元数据](CITATION.cff)。引用白皮书时注明版本及章节，引用程序结果时附提交号、运行环境和测试命令。

## 支持研究

**正在寻求小额研究资助、算力及独立评审：** 用于中文标注、有限推理试验及第三方复核。

[拟议试验](PILOT.md#中文)检验一个允许失败的问题：同一模型、同一初答、同一材料及相同推理预算下，显式核对证据归属，能否比普通复审减少误判？结构化提示试验尚未运行。现有[合成评分自测](pilot/score_example.py)使用四对虚构题（八道单题），四种成对结果各一对，差值按设计为零。这是软件检查，不是模型评估。在仓库根目录运行：

```sh
python -B pilot/score_example.py --self-test
```

若结果不能复现，或误判减少仅来自对更多可判问题弃判，就应先修订方法、暂不扩大实验。负结果同样应该保存。

[查看试验计划](PILOT.md#中文) · [发起研究合作讨论](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot&body=Organization%20or%20research%20group%3A%20%0AProposed%20collaboration%3A%20%0APublic%20program%20link%20%28optional%29%3A%20%0A%0APlease%20keep%20confidential%20details%20out%20of%20this%20public%20issue.)。这是公开讨论渠道，请勿填写私密资料。资助支持的是实验本身，不是保证正结果。

## 许可

| 材料 | 许可 | 商业使用 |
| --- | --- | --- |
| [VE Engine](engine/)（含测试、示例和指南）；[试验评分软件](pilot/score_example.py)及其[合成示例](pilot/score_example_synthetic.json) | [GNU AGPL v3 only](engine/LICENSE) | 可按 AGPL 使用。在权利允许时，可通过独立书面协议约定[其他条款](engine/LICENSING.md)。 |
| [翻译工具](whitepaper/tools/)与启动器 | [GNU AGPL v3 only](engine/LICENSE) | 可按 AGPL 使用。 |
| 白皮书、术语表与理论附录 | [CC BY-SA 4.0](LICENSE) | 可按 CC BY-SA 使用。如需其他条款，见[文档商业许可说明](COMMERCIAL.md)。 |

[学术使用补充协议](Academic-Use-Agreement.md)为符合条件的理论文档学术使用提供额外许可。根许可与文档协议不适用于上表明确归入 AGPL 的软件与配套示例。另见[英文许可总览](README.md#licensing)。

# VE · 句式之真

[English](README.md) · [资助与合作计划](PILOT.md#中文) · [中文白皮书](whitepaper/zh-CN.md) · [五语下载](whitepaper/releases/v1.1.2/)

**机器凭什么说一句话是假的？**

一份报告写着「4800 万吨」。如果统计到六月，全年仍有可能超过 5000 万吨。如果统计到年底，同一个数字就足以排除这项断言。机器可能找对了原文、逐字引用了数字，仍然判错了这句话。

VE（Veritas Enuntiationis）是[P. Wang](https://github.com/PingWang-1984)发起的开放研究项目。我们希望机器从一句话出发，找到它所指的对象、事件和关系，说清什么观测足以支持或排除它，以及哪些问题依然没有答案。

![合成示例。半年 4800 万吨，全年断言未定。全年 4800 万吨可排除，全年 5200 万吨可支持。两份全年报告抵触时，保留两条证据路径。](engine/v0.4/docs/coverage-zh.svg)

A、B、C 是**为实验编写的合成记录**。同时给出 B 和 C 时，程序分别保留每条证据的来源与判词，总判词留空。

**正在寻求小额研究资助、推理算力和独立评审。** [资助能验证什么](PILOT.md#中文) · [联系项目发起人](https://github.com/PingWang-1984/ve-whitepaper/issues/new?title=Research%20partnership%20%7C%20VE%20pilot&body=Organization%20or%20research%20group%3A%20%0AProposed%20collaboration%3A%20%0APublic%20program%20link%20%28optional%29%3A%20%0A%0APlease%20keep%20confidential%20details%20out%20of%20this%20public%20issue.)

## 离线复核这个例子

使用 Python 3.10 或更高版本。下载仓库后只需标准库，无需模型、账号或 API 密钥。

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper
python engine/v0.4/demo.py
```

```text
A    OPEN       no qualifying record
B    REFUTED    row B SCOPED_EXCLUSION
C    SUPPORTED  row C WITNESSED
B+C  CONFLICT   row B SCOPED_EXCLUSION | row C WITNESSED
```

在命令末尾加上 `--json`，可以逐项查看原句解析、时间窗口、材料被排除的原因和每条判定路径。[演示脚本](engine/v0.4/demo.py)把中文原句交给[解析器](engine/v0.4/language.py)，把预先整理好的记录交给[判定程序](engine/v0.4/engine.py)。这里假设记录可信。从任意文本中自动识别统计口径，仍是研究问题。

## 做到了哪一步

| 可以复核的问题 | 公开依据 | 仍需解决 |
| --- | --- | --- |
| 材料缺失、年份错位时，程序会不会贸然判假？ | [存在检验与排除条件测试](engine/v0.4/tests/test_determination.py) | 证据是否足以覆盖目标范围，还需要来源适配器或人来审查。 |
| 一个论证环里有外部依据，另一个环就一定通过吗？ | [直接枚举对照](engine/v0.4/tests/test_determination.py#L139)核对[反循环预检](engine/v0.4/determination.py)。固定起点，穷尽三节点有向图与锚点状态的 **13,824 种组合**。 | 输入已给出依赖图和各节点的外部依据状态。程序还不能自动判断多篇报道是否出自同一次观察。 |
| 能否靠更强的推理恢复记录中丢失的区别？ | [研究札记里的两个情景](RESEARCH.md)有完全相同的三项编码，却要求相反答案。 | 仅凭这三项编码，任何确定性程序都至少会错一次。需要回到原件，寻找被遗漏的条件。 |

从仓库根目录运行主分支的 **54 项回归测试**。

```sh
cd engine/v0.4
python -m unittest discover -s tests -v
```

回归测试检验程序在给定样例上的行为。面对陌生自然语言时的准确率还需要独立评估。同目录运行 `python app.py` 可打开中文界面。**联网核查可能将检索词发送给外部服务**，请只用公开或虚构材料。详见[操作指南与隐私边界](engine/v0.4/README.md)。

## 从物到理

想象一个始终面朝北方的观察者。他左边的石头总在西边。重复一千次，两种解释仍然相容。**什么样的观测，才能让「左」与「西」给出不同的预期？** 石头不动，人转身朝南。

我们把物理过程中观察到的关系压缩成词与规则。再用这些词判断一个新命题时，原先省略的条件可能恰好决定答案。VE 希望程序能够发现这种差异，甚至在研究者和模型都想错时，主动提出足以区分解释的下一次观测。

这也要求分清符号表达、物理事件和亲历体验。一份记录可以证明有人报告了某件事。事件是否发生，要检查它所指向的事实。亲历者的感受，也不能由程序代为确认。

当前原型只覆盖部分中文句式，尚不能可靠拆解任意复合命题。我们的[下一轮对照](PILOT.md#中文)将检验一个更具体的问题。同一模型、相同推理预算，显式核对证据归属，能否比普通复审少犯错误？

## 论文与软件

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22899298.svg)](https://doi.org/10.5281/zenodo.22899298)

[简体中文](whitepaper/zh-CN.md) · [繁體中文](whitepaper/zh-TW.md) · [English](whitepaper/en.md) · [Français](whitepaper/fr.md) · [Español](whitepaper/es.md)

- [白皮书 1.1.2](whitepaper/) 以作者中文 1.0.4 为底本校订。[现任者与否定范围的修订](whitepaper/releases/v1.1.2.md) · [译本同步](whitepaper/README.md#sync)
- [Engine 0.4.1](engine/v0.4/) · [早期桌面与批处理工具](engine/README.zh-CN.md) · [提交可复核的反例](https://github.com/PingWang-1984/ve-whitepaper/issues)
- 引用理论时注明版本与章节，引用程序结果时附提交号与复跑命令。首页演示及两项配套测试在 0.4.1 发行后加入主分支，历史发行包保持原样。

## 许可

引擎及翻译工具使用 [AGPL-3.0-only](engine/LICENSE)。白皮书、术语表和理论附录使用 [CC BY-SA 4.0](LICENSE)。请按材料类型查阅[许可总览](README.md#licensing)、[软件许可说明](engine/LICENSING.md)、[文档商业许可说明](COMMERCIAL.md)及[学术使用补充协议](Academic-Use-Agreement.md)。

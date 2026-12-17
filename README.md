# VE · Veritas Enuntiationis · 句式之真

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22899298.svg)](https://doi.org/10.5281/zenodo.22899298)

[简体中文](whitepaper/zh-CN.md) · [繁體中文](whitepaper/zh-TW.md) · [English](whitepaper/en.md) · [Français](whitepaper/fr.md) · [Español](whitepaper/es.md)

[白皮书 1.1.2 / Whitepaper](whitepaper/) · [VE Engine 0.4.1](engine/v0.4/) · [Downloads](whitepaper/releases/v1.1.2/) · [版本说明 / Version notes](whitepaper/releases/v1.1.2.md)

**如果一个人和一台机器都相信同一条规则，什么样的观测能让双方改变判断？**

VE 研究有限的观测者如何从物理现象中抽离规则，再用可独立复核的观测检验这些规则。面对一句自然语言断言，判定者需要说明它指向什么、在哪个界域和时间窗口内成立、什么材料足以支持或排除它，以及检验停在了哪一步。

**What observation could change our minds if both the researcher and the model agreed on the wrong rule?**

VE studies how finite observers derive rules from physical phenomena and test them against independently checkable observations. A judgment identifies the claim, its domain and time window, the evidence for or against it, and any question the evidence leaves open.

## 从物到理 · From observation to a rule

假设每次观察时，你都面向北方，左手边的石头也恰好都在西边。“在左边”和“在西边”就能解释同一批记录。多看一千次也未必能区分它们。让石头留在原处，转身面向南方，两条规则才给出相反的预期。

我们希望程序能主动找出这样的检验。更难的一步，是让它发现提出者和模型共同遗漏的条件。即使所有候选规则给出同一答案，仍应允许一条来源独立、对象明确的反例迫使我们重审问题。第三个人应当能够沿着记录复核这次修订，无须先接受我们的定义。

Imagine that every observation was made facing north. A stone on your left was always to the west. A thousand more observations in the same orientation could still leave both rules intact. Leave the stone in place and turn south. The rules now make different predictions.

Our goal is a program that can propose such a test and discover conditions both the author and the model overlooked. An independent reviewer should be able to trace why a counterexample led to a revision, even if they disagree with the original definition.

[研究札记 · 当全部候选都错了](RESEARCH.md) · [Research note · When all the candidates fail](RESEARCH.md#english)

## 规则校订 · Revision 1.1.2

“当今法国国王是秃头”和“当今法国国王不是秃头”都要先找到在位者。若有充分记录确认当今没有在位者，两个断言均假。单凭检索无结果，检验仍未完成。见 [§7.3.2 和 §7.6](whitepaper/zh-CN.md) 及[校订记录](whitepaper/releases/v1.1.2.md)。

Both predicates in the present-king example require an incumbent. Sufficient evidence excluding that prerequisite makes both claims false. An unsuccessful search leaves existence open. See [the English text](whitepaper/en.md) and [revision notes](whitepaper/releases/v1.1.2.md#english).

| 项目 / Component | 范围 / Scope |
| --- | --- |
| [中文校订稿 1.1.2](whitepaper/zh-CN.md) | 以作者 1.0.4 为底本校订。引用时请注明版本及章节。 |
| [Whitepaper 1.1.2](whitepaper/) | This revision builds on [1.1.1](https://github.com/PingWang-1984/ve-whitepaper/tree/v1.1.1/whitepaper) and the author's clarifications. Translations are reading aids. |
| [Engine 0.4.1](engine/v0.4/) | 中文单句输入、有限的公开取证与分界域报告。Experimental Chinese interface with selected retrieval and reasoning paths. |
| [Engine 0.1](engine/README.md) | 旧版手工材料与批处理入口。The earlier desktop and batch tools remain available. |

通用规则发现、来源独立性的自动验证、可用的共享真值库和真值超图谱仍在研究中。当前原型无法普遍判定任意复合命题。

General rule discovery, automatic verification of source independence, a shared truth repository and a truth hypergraph remain research goals. The prototype has limited coverage of compound claims.

## 试运行 · Quick start

Use Python 3.10 or later. The interface is in Chinese. Public queries can send extracted terms to external services. Use synthetic or public material only. [运行说明与隐私边界 / Guide and limits](engine/v0.4/README.md)

```sh
git clone https://github.com/PingWang-1984/ve-whitepaper.git
cd ve-whitepaper/engine/v0.4
python -m unittest discover -s tests -v
python app.py
```

[五种语言 PDF 与 Markdown / Downloads](whitepaper/releases/v1.1.2/) · [本地同步译本 / Sync translations](whitepaper/README.md#sync) · [提交可复核的反例 / Submit a counterexample](https://github.com/PingWang-1984/ve-whitepaper/issues)

---

## Licensing

| Material | License | Commercial use |
| --- | --- | --- |
| [VE Engine](engine/) including its tests, examples and guides | [GNU AGPL v3 only](engine/LICENSE) | Permitted under the AGPL. [Alternative terms](engine/LICENSING.md) are available by separate written agreement where rights permit. |
| [Translation tools](whitepaper/tools/) and launcher | [GNU AGPL v3 only](engine/LICENSE) | Permitted under the AGPL. |
| Whitepaper, glossary and theoretical appendices | [CC BY-SA 4.0](LICENSE) | Permitted under CC BY-SA. See [commercial licensing for the documents](COMMERCIAL.md) if different terms are needed. |

The [Academic Use Agreement](Academic-Use-Agreement.md) provides an additional permission for qualifying academic uses of the theoretical documents. The root license and document agreements do not govern the software under `engine/`.

---

## 🔗 Contact

- **GitHub Issues**: [Open an issue](https://github.com/PingWang-1984/ve-whitepaper/issues)
- **Email**: 198914151+PingWang-1984@users.noreply.github.com
- **Author**: P. Wang

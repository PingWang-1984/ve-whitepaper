# VE · 句式之真 1.1.2

[简体中文原文](zh-CN.md) · [繁體中文](zh-TW.md) · [English](en.md) · [Français](fr.md) · [Español](es.md)

[理论原型](../docs/THEORY_PROTOTYPE.md) · [工程蓝图](../docs/ENGINEERING_ROADMAP.md) · [研究进度](../docs/RESEARCH_PROGRESS.md)

[版本说明](releases/v1.1.2.md) · [PDF 与离线包](releases/v1.1.2/) · [判定程序 0.4.1](../engine/v0.4/) · [研究札记](../RESEARCH.md)

本版以作者中文底本 1.0.4 为基础，校订了反循环、存在检验、属性否定、观测与悬置的判定条件。完整转换表见 §7.6。请从第 4 章、附录 A.5 和附录 C 核对判定规则。第 11 章讨论物与理，第 15.3 节讨论系统边界。

简体中文为本版依据。繁体中文以 OpenCC 转换。英、法、西语均为辅助阅读的机器译稿，其中英文经过部分校订，法语和西班牙语由英文中转。术语、否定、量词、例子和长句仍可能误译。涉及理论分歧时请核对简体中文。欢迎在 [Issues](https://github.com/PingWang-1984/ve-whitepaper/issues) 标注语种、章节、原句和建议译文。

Edition 1.1.2 revises the Chinese source 1.0.4. For the decision table see §7.6. The Simplified Chinese text governs this edition. The translations are working drafts. Check the Chinese wording before citing a rule. The English, French and Spanish versions have received partial checks only.

## 按研究问题阅读 · Reading by question

- **有限智慧如何认识一个无法穷尽的世界？** [第11章（物、理、观测者与物—理映射）](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L1487-L1621)。从世界中抽出认识，再返回现象链检验。
- **为什么同一句话在不同界域不能互相代证？** [第6章四界模型](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L659-L994)。
- **如何给出可复核的判定？** [第4章核心公理](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L243)、[§7.6 转换表](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L1249)、[附录 A.5](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L3320-L3354)。
- **怎样找到认识中遗漏的条件？** [从物到理：研究札记](../RESEARCH.md)。这些思想实验和当前软件实现须区分。

For English readers: start with [Chapter 11, English draft](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/en.md#L1487-L1621) alongside [the governing Chinese original](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L1487-L1621), then [Chapter 6](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/en.md#L659-L994) and [Appendix A.5, Chinese original](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L3320-L3354) and [English draft](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/en.md#L3320-L3354) (domains and determination).

**Translation note / 译文校读提示：** [中文原文第1499行](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/zh-CN.md#L1499) 的“物存在，是本体论事实”应读作 “The existence of physical things is an ontological fact.” 英文工作译稿 [同一段](https://github.com/PingWang-1984/ve-whitepaper/blob/f9a73c791f8c23aecfafd725a3f2779c8a0994aa/whitepaper/en.md#L1499) 中的 “introspective fact” 是语义错误，不代表 VE 将物的存在视为内省体验。此处仅为索引校读提示，未修改原文或译本。

**设计与实现 / Design versus implementation:** 摘要描述的共享真值库、真值超图谱及分布式节点是研究架构；请不要据此认定当前系统已运行。[Engine 0.4.1 指南](../engine/v0.4/README.md) 明确这些基础设施尚未建成。 The engine guide distinguishes this proposed architecture from the current limited implementation. [Research notes](../RESEARCH.md#english) explore missing distinctions and discriminating observations. The links above pin the governing Simplified Chinese passages. [Project reference](../docs/PROJECT_REFERENCE.md#english) lists software scope, versions, tests and licensing.

## Sync

**Windows 一键更新**　下载并解压完整仓库。修改 `whitepaper/zh-CN.md` 后保存，双击同目录的 [sync.cmd](sync.cmd)。推荐使用 64 位 Python 3.11–3.13。首次运行会在项目内创建独立的 .venv 并安装依赖。需要新翻译时才下载对应模型，三个压缩包共约 228 MB，校验 SHA-256 后缓存到用户目录 `.cache/ve-whitepaper`。可通过 VE_MODEL_DIR 自定义缓存目录。原文留在本机，不需要 API 密钥。依赖与所需模型齐备后可离线使用。

脚本更新四份 Markdown 和 `alignment.json`，不会自动提交、发布或覆盖旧版 PDF。修改前保留 Git 提交或备份。运行后查看差异，特别核对否定、量词、公式及译名。若自动翻译有误，直接改对应译本的文字，保持段落数量、顺序和表格结构不变。修改英文后再运行一次会同步法语和西班牙语。

**Command line** · From the repository root, in a Python 3.11–3.13 virtual environment:

```sh
python -m pip install -r whitepaper/tools/requirements.txt
python whitepaper/tools/sync.py
python whitepaper/tools/sync.py --check
git diff -- whitepaper
```

For a read-only check use just the third command. It needs only Python. It checks block alignment, table shape, protected formulas and link targets. It cannot check translation accuracy. English is the source for French and Spanish. Simplified Chinese drives English and Traditional Chinese. The tools use [Argos model packages](https://github.com/argosopentech/argospm-index) with [CTranslate2](https://github.com/OpenNMT/CTranslate2), SentencePiece and [OpenCC](https://github.com/yichen0831/opencc-python). Models are downloaded separately.

### 写作约定

- 只在中文母稿增删或移动内容块，块之间用空行分隔。一个标题、一段文字、一条引文或一张表各占一块。单独一行的公式用反引号包裹。表格用首尾竖线，不在单元格中嵌套竖线或换行。
- 脚本按内容指纹复用译文。改动过的块会整体重译，包括整张表。请用 Git 保留原来的人工修订。相同内容在不同语境可能有不同译法，移动后仍应复核。
- [terms.json](terms.json) 以完整短句或表格单元格为键，只对新译条目生效。已有译文可直接修订。若工具提示结构不符，请恢复对应的分段或表格后重试。不要删除 alignment.json。
- 文档及译文按 [CC BY-SA 4.0](../LICENSE) 发布。脚本采用 [AGPL-3.0-only](../engine/LICENSE)。译稿用于阅读和复核，涉及理论分歧请回到简体中文原文。

# VE · 句式之真 1.1.0

[简体中文原文](zh-CN.md) · [繁體中文](zh-TW.md) · [English](en.md) · [Français](fr.md) · [Español](es.md)

15 章，附录 A 至 C。[本版变更](releases/v1.1.0.md) · [判定程序](../engine/README.zh-CN.md)

以简体中文稿为准。繁体版由 OpenCC 转换，英文为 AI 辅助译文。法语和西班牙语使用英文中转，经本地 Argos 模型翻译，重点核对了判定表、公式、核心例子和术语，未经过母语专家逐句审校。欢迎在 [Issues](https://github.com/PingWang-1984/ve-whitepaper/issues) 报告漏译或歧义，请注明版本、语种、节号与建议译法。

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

# VE Engine 0.4.0 · 单句判定研究原型

[English](#english) · [白皮书 1.1.1](../../whitepaper/zh-CN.md) · [旧版 0.1 工作台](../README.zh-CN.md) · [源代码许可](../LICENSING.md)

在本地网页中输入一句中文，程序尝试辨认所指、区分读法和界域，并在已接入的范围内查询公开材料。白皮书版本与软件版本分别编号。0.4.0 实现的是部分检验路径。

## 运行

需要 Python 3.10 或更高版本。请先解压完整目录，在本目录运行以下命令。

```sh
python -m unittest discover -s tests -v
python app.py
```

Windows 也可双击 `启动 VE.cmd`。程序只监听本机回环地址，浏览器会打开一个带随机路径的本地页面。用页面上的“退出程序”关闭服务。若浏览器没有打开，请在终端运行 `python app.py`，访问它打印的本地地址。

## 如何读一份报告

| 输入示例 | 本版尝试核查什么 | 需要注意什么 |
| --- | --- | --- |
| 地球上有苹果吗？ | 查找与物品、时间、范围相符的正面记录 | 无时间限定时默认查当年和前两个公历年内截至判定日的记录。请先核对报告的解释。某年有过苹果，无法证明此刻仍有。 |
| 2024年中国苹果产量超过5000万吨 | 核对地区、年度、指标、单位和阈值 | 同条件下记录给出相反结论时，逐条列出判词。资料缺失不填成零。 |
| 死亡是歌曲 | 区分词义归类、同名作品等读法 | 目录中有同名歌曲只能支持题名读法。检索不到同名作品也不足以排除。 |
| 我感到疼痛 | 标明亲历者的权限 | 程序没有权限替当事人确认感受。 |
| 设定甲是乙，那么甲不是乙 | 检查局部符号约定内的否定关系 | 结论只适用于这条约定。这个例子可以离线运行。 |

如需明确限定时间，请把年份或日期写进句子。条件不明、材料不足、覆盖范围以外或拆分未完成时，保留报告中的限制。程序不能独立保证所有来源真实、相互独立、完整覆盖目标，也不能从少数样例确立全称规则。

## 联网与本地数据

- 网页服务在本机运行。公开查询会按需把词项、作品名、物种名等参数发给外部服务。可查阅 [来源清单与缓存逻辑](sources.py)。网络或来源变化会影响结果。请勿输入隐私、密钥或保密材料。
- 公开材料保存在程序目录的 `公开材料/`，可包含检索词与来源网址。导出 JSON 前请检查内容。识别为私人体验的报告禁用页面导出。自动分类可能漏判。
- 测试使用固定材料，无需模型或 API 密钥。网页在规则拆分失败时可尝试本机 Ollama 和已安装的 `qwen2.5-coder:7b-instruct-q4_K_M`。本机模型只提出供复核的候选，程序不会自动下载模型。
- 当前版本没有共享真值库或已运行的真值超图谱。0.1 的手工录入、SQLite 历史与批处理工具仍在上级目录，两个原型不自动迁移数据。

## English

VE Engine 0.4.0 is an experimental Chinese-language web interface. Run the two commands above from this directory with Python 3.10 or later. The first runs offline fixture tests. The second starts a loopback server and opens the browser. For a local check, paste `设定甲是乙，那么甲不是乙`. Under the stated convention, the expected verdict is false.

Public lookups can send extracted terms to external providers. Responses are cached in `公开材料/` and may include query terms. Use public or synthetic inputs. The optional local Ollama model proposes readings for review. A matching dictionary entry or work title establishes only that reading. An unspecified existence query uses the current calendar year to date and the preceding two calendar years. Review this window before interpreting a result.

The prototype cannot reliably decompose arbitrary compound claims, authenticate all evidence or establish that different publications represent independent observations. Test success is a software check and gives no estimate of real-world accuracy. The [0.1 batch and desktop tools](../README.md) remain available separately.

[GNU AGPL v3 only](../LICENSE) · [Source](https://github.com/PingWang-1984/ve-whitepaper/tree/v1.1.1/engine/v0.4)

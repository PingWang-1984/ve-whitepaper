# VE Engine 0.4.1 · 单句判定研究原型

[English](#english) · [白皮书 1.1.2](../../whitepaper/zh-CN.md) · [旧版 0.1 工作台](../README.zh-CN.md) · [源代码许可](../LICENSING.md)

在本地网页中输入一句中文，程序尝试辨认所指、区分读法和界域，并在已接入的范围内查询公开材料。白皮书版本与软件版本分别编号。0.4.1 实现的是部分检验路径。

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

## 0.4.1 的判定边界

[判定模块](determination.py) 对一条给定路径执行 §7.6。预检只检查可达的依赖。循环中的一个有效外部锚点允许该循环继续，其他循环仍单独检查。锚点是否有效、证据是否可靠、推导是否符合合法理，须由来源适配器或审查者另行核实。预检不会自动证明这些条件。

结构化接口中，anchored=False 表示已经确认所指无法建立。缺少材料时保留 None。存在检验排除对象时，记录须与目标、关系、时间和范围一致，列明出处、方法、路径、覆盖依据及限制，并通过充分性审查。存在成立而观测未完成时，chain=None 表示链待查，空元组表示已确认无链，非空元组用于已核实的推导步骤。

公开查询没有充分证据时，verdict 留空，state 报告进度。核阅材料的时间与材料记载的事件时段分别保存。来源分组只表示已知上游，独立性默认未知。相反的充分路径分列。其他旧版语言分析路径仍可返回通用的“不可判定”，请同时查看各原子断言和原因。

程序可拆解部分现任职位及其属性的否定范围。默认未接入各国在位记录，会显示条件推论并保留事实核查进度。可用以下命令重现 §7.3.2 的三种读法，测试使用明确标识的合成材料。

~~~sh
python -m unittest discover -s tests -p test_determination.py -v
~~~

## 联网与本地数据

- 网页服务在本机运行。公开查询会按需把词项、作品名、物种名等参数发给外部服务。可查阅 [来源清单与缓存逻辑](sources.py)。网络或来源变化会影响结果。请勿输入隐私、密钥或保密材料。
- 公开材料保存在程序目录的 `公开材料/`，可包含检索词与来源网址。导出 JSON 前请检查内容。识别为私人体验的报告禁用页面导出。自动分类可能漏判。
- 测试使用固定材料，无需模型或 API 密钥。网页在规则拆分失败时可尝试本机 Ollama 和已安装的 `qwen2.5-coder:7b-instruct-q4_K_M`。本机模型只提出供复核的候选，程序不会自动下载模型。
- 当前版本没有共享真值库或已运行的真值超图谱。0.1 的手工录入、SQLite 历史与批处理工具仍在上级目录，两个原型不自动迁移数据。

## English

VE Engine 0.4.1 is an experimental Chinese-language web interface. Run the two commands above from this directory with Python 3.10 or later. The first runs offline fixture tests. The second starts a loopback server and opens the browser. For a local check, paste `设定甲是乙，那么甲不是乙`. Under the stated convention, the expected verdict is false.

Public lookups can send extracted terms to external providers. Responses are cached in `公开材料/` and may include query terms. Use public or synthetic inputs. The optional local Ollama model proposes readings for review. A matching dictionary entry or work title establishes only that reading. An unspecified existence query uses the current calendar year to date and the preceding two calendar years. Review this window before interpreting a result.

The decision module implements the scoped transition table. Its evidence and anchor reviews are supplied by adapters or reviewers. A missing source cannot certify absence. Officeholder examples use synthetic evidence in tests. The standard interface provides conditional reasoning without a live office register.

The prototype cannot reliably decompose arbitrary compound claims, authenticate all evidence or establish that different publications represent independent observations. Test success is a software check and gives no estimate of real-world accuracy. The [0.1 batch and desktop tools](../README.md) remain available separately.

[GNU AGPL v3 only](../LICENSE) · [Source](https://github.com/PingWang-1984/ve-whitepaper/tree/main/engine/v0.4)

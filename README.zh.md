# 因子证伪：42 个预设单元，3 个初判通过，最终 0 个存活

[English](README.md) | **中文** | [日本語](README.ja.md)

![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue) ![verify](https://img.shields.io/badge/verify.py-passing-brightgreen) ![status](https://img.shields.io/badge/status-protocol--specific-orange)

这个仓库记录了一次十项检验（ten gates）的验证：14 个 A 股横截面因子 × 3 个持有期（5、10、20 个交易日；2016 年起的前复权日线）。42 个预设单元中，39 个可评，`analyst_rating` 三个持有期都没有可用样本。十项检验中初判有 3 个单元通过，随后在后续检查中全部未通过；最终可评的 39 个单元中存活 0 个。

## 三个初判通过的单元后来怎样
- `size` 在 h=10、h=20 初判通过，但它是小市值 β；加入退市/幸存者修正后，超额转负。
- `analyst_upside` 在 h=20 初判通过，随后因三项问题未通过后续检查：复权口径 bug（h20 test t 10.6 → 7.4，1.44×）、集中在 2016–2017 小市值动量期、零售不可执行（覆盖约 27%，零售净 t 0.62）。
- 矩阵里的 36 FAIL、3 PASS、3 无样本是**十项检验的标签**；最终存活是 0/39。Deflated Sharpe Ratio 依赖完整的试验次数 `T`；失败标签记录的是 `T=111`，统计的是累计候选搜索次数，不是 42 个单元，而且它的准确性取决于试验日志是否完整。
- 另一条 MC4 61 因子普查不是十项检验的判决：台账记“硬闸 0/61 通过”，但标为测量工具混淆、不引用（C11）；普查本身报的是 44 个弱/未决、6 个反向、6 个不可测、5 个候选待过十项检验和盲 holdout。两者不可比，也没有合并。

## 仓库里有什么
- `docs/validation-standard.md`、`docs/factor-graveyard.md`、`scripts/factor_library.py`（28 个原子定义，其中 14 个进入矩阵）、`scripts/factor_backtester.py`、`data/reverify_factors.json` 和重跑聚合 JSON。
- `docs/ERRATA.md` 记录了一处历史写法订正：旧文档写“约 2×”，实际 h20 test t 的比值是 1.44×（10.6→7.4）；约 2.6× 是 full-sample t。
- 包检查：`python -X utf8 verify.py`（Python 3.10+，只用标准库）检查 manifest 哈希、禁止的文件类型/路径、凭据与 PII 模式，并打印 JSON 结果（`ok: true`、文件数、字节数、errors）。它不重算检索指标或 judge 分数；绿色徽章只表示这个包完整，不代表科学结论已被独立复现。

仓库不含原始 A 股数据；回测器依赖 FinAgent 数据层和它的表结构，不能独立运行。代码 MIT，文档 CC BY 4.0。

## 能复用和不能复用的部分
可以复用十项检验标准、因子定义、源码和聚合判决，也可以检查包完整性。没有授权 A 股数据就无法重算矩阵。这是特定样本、特定时期、特定协议下的负结果，不是“横截面信号不存在”或“因子投资不可能”的证明。
相关：[RAG 评测](https://github.com/ON9z/rag-evaluation-release) · [FinAgent](https://github.com/ON9z/finagent-paper-release) · [PandaAI](https://github.com/ON9z/pandaai-mining-release)。

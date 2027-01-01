# 因子证伪：42 个预设单元，3 个初判通过，最终 0 个存活

[English](README.md) | 中文 | [日本語](README.ja.md)

[![License: MIT + CC BY 4.0](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue)](#许可)
[![Verify](https://github.com/ON9z/factor-falsification-release/actions/workflows/verify.yml/badge.svg)](https://github.com/ON9z/factor-falsification-release/actions/workflows/verify.yml)
![Release](https://img.shields.io/badge/release-v0.2.4-blue)
![Status](https://img.shields.io/badge/status-protocol--specific%20negative%20result-orange)

生命周期： 研究发布 v0.2.4（2027-01-01；日期口径 UTC+8）。已冻结，仅接受勘误。作者： Jiadong Lin（林嘉栋），独立研究者；勘误请走 GitHub issues。

> 认真执行一套预先定好的十道闸门，会发生什么？ 14 个 A 股横截面因子 × 3 个持有期（5、10、20 个交易日）= 42 个预设的“因子–持有期”单元。其中 39 个有可用样本，3 个初判通过十道闸门；随后这 3 个在后续检查中全部落败——可评的 39 个单元里最终存活 0 个。

这个仓库公开这次负结果背后的协议、因子定义、回测器源码和聚合判决。原始 A 股数据不在其中。

适合谁：想看一份完整的预设因子验证记录的研究者与从业者；对证伪协议来说，存活 0 个正是预期结果，价值在协议与审计记录本身。它不是可交易信号的来源。

![Factor Falsification 漏斗总览](assets/overview.svg)

## 先看结论

- **测了什么。** 14 个 A 股横截面因子 × 3 个持有期 = 42 个预设单元。39 个可评；3 个无样本（`analyst_rating` 三个持有期）。2016 年起的（前复权）日线数据；动态成本模型；训练段为前 60%，测试段为后 40%。
- **十道闸门的判决。** FAIL 36、PASS 3、无样本 3。最终存活：0/39。
- **三个看似存活的单元，以及它们为什么在后续检查中落败：**
  - `size`（h=10、h=20）——通过闸门，但它是小市值 β；加入退市/幸存者偏差修正后，超额转负。
  - `analyst_upside`（h=20）——通过闸门，随后在后续检查中因四件事不算数：复权口径 bug 抬高了 test t（h20 10.598 → 7.371，1.44 倍；修复后该单元仍通过十道闸门）；超额集中在 2016–2017 小市值动量期；成分口径与排序口径背离（full_membership −0.83% 对 full_ranking +3.59%）；散户不可执行（覆盖约 27%；top-5 散户可执行组合的净 t = 0.62）。
- **它不能说明什么。** 不能说明因子投资不可能，也不能说明任何地方都没有横截面信号。这是特定样本、特定因子库、特定成本模型、特定协议下的负结果；不与 MC4 的 61 因子普查（硬性闸门 0/61 通过，仪器混淆，不引用）或 PandaAI 的六份报告、五因子池探索合并——协议不同，计数不同。

## 42 个单元的矩阵全貌

| 阶段 | 单元数 |
|---|---:|
| 预设（14 因子 × 3 持有期） | 42 |
| 可评 | 39 |
| 无可用样本（`analyst_rating` h=5、10、20） | 3 |
| 十道闸门初判：PASS | 3 |
| 十道闸门初判：FAIL | 36 |
| 通过后续检查并存活 | 0 |

来源：`data/reverify_factors.json`（每个单元一条记录；36 个 `FAIL`、3 个 `PASS`、3 个 `error: 无样本`）。

### 3 个 PASS 单元，后来怎样了

| 因子（方向） | h | test 超额（t） | 净超额（t） | 为什么不算数 |
|---|---:|---|---|---|
| `size`（做多小市值） | 10 | +0.84%（7.94） | +0.35%（3.29） | 小市值 β，不是 alpha；退市/幸存者修正后超额转负 |
| `size`（做多小市值） | 20 | +1.80%（9.82） | +1.31%（7.14） | 同上 |
| `analyst_upside`（做多高值） | 20 | +0.77%（7.47） | +0.44%（4.34） | 复权 bug 虚高已订正（h20 test t 10.598 → 7.371，1.44 倍；仍过闸）；2016–2017 期集中；成员口径对排序口径；散户不可执行 |

表中数值取自矩阵文件 `data/reverify_factors.json`（test 段，样本外）。`size` 的“退市/幸存者修正后转负”写在 `docs/factor-graveyard.md` 与论文里；本仓库没有单独发布修正后的序列。

最接近“活下来”的 `analyst_upside`：完整落败记录（`data/combined_rerun_20260904.json`、`data/analyst_upside_*.json`、`docs/factor-graveyard.md`）：

1. 复权口径 bug（是虚高，不是否决项）。 h20 的 test t 修复前 10.598、修复后 7.371（1.44 倍）；full-sample t 从 18.629 → 7.083（2.63 倍）。`docs/ERRATA.md` 记录了这处订正：历史文档里的“约 2 倍”说的是 test t 的比值。矩阵文件 `data/reverify_factors.json` 的单元记录 7.465（矩阵重跑口径），7.371 来自 `data/combined_rerun_20260904.json`。修复后该单元仍通过全部十道闸门——它的落败来自下面几项检查。
2. 时期集中。 h20 的 `by_year_top_excess`：2016 年 +12.09%（t 8.91）、2017 年 +22.86%（t 12.02）；2021 年 −1.33%、2022 年 −1.57%、2023 年 −2.92%、2024 年 −3.47%（t −7.61）、2025 年 −0.71%。
3. 成员口径 vs 排序口径。 h20 的 `full_membership` 超额是 −0.83%（t −6.02），而 `full_ranking` 是 +3.59%（t 16.90）：信号来自排序的极值端，而不是“分析师看好的股票真的涨”。
4. 散户不可执行。 覆盖率 0.2685（约 27%）；top-5 散户可执行变体的净超额 +0.14%、净 t = 0.62（n = 1029）。其他组合构造方式见 `data/analyst_upside_retail_executable.json`。

### Deflated Sharpe Ratio 与 T = 111 的含义

第 7 道闸门用 Deflated Sharpe Ratio（Bailey & López de Prado），要求 `DSR ≥ 0.95`，其中 `T` 是跨会话累计的候选搜索次数——不是 42 个单元。失败标签中有 34 个（36 个 FAIL 里）记录 `T = 111`；它统计的是累计候选搜索次数，而且只有试验日志完整时才可靠。另有 2 个 FAIL 单元（`size` h=5、`analyst_upside` h=10）挂在别的闸门上，这一门是过的。

## 十道闸门

任一闸门不过即整体 FAIL。实现见 `scripts/factor_backtester.py`（`_verdict`）；文字说明见 `docs/validation-standard.md`。

| # | 闸门 | 通过判据 | 要防住的问题 |
|---|---|---|---|
| 1 | test 超额显著性 | test 超额 > 0 且 \|t\| ≥ 2 | 只看方向不看噪声 |
| 2 | 扣动态成本后的净超额 | `excess_net > 0` 且 `net_t ≥ 2` | 毛显著、扣费后不显著 |
| 3 | train/test 同号 | 样本外不反转 | 只在训练段成立 |
| 4 | 子区间符号一致 | `sign_consistent_frac ≥ 0.75` | 单段运气 |
| 5 | 置换检验 | `p < 0.05`（test t < 1.5 直接记 FAIL） | 横截面噪声 |
| 6 | 增量（仅组合） | 相对最强单分量 `increment > 0` | 组合只是单因子的马甲 |
| 7 | DSR 去膨胀 | `DSR ≥ 0.95`，`T` = 累计搜索次数 | 多重检验 / 搜索自欺 |
| 8 | 覆盖率哨兵 | 覆盖 ≥ 20% | 拿覆盖子集冒充全宇宙 alpha |
| 9 | 缺失机制审计 | 覆盖子集无市值/行业/ST 系统性偏倚 | 覆盖子集其实是“另一个因子” |
| 10 | 数据契约 | 时点宇宙、价格健全、因子有限；任一违反 = 数据 bug | 脏数据当信号 |

动态摩擦模型（`scripts/factor_backtester.py`）：`cost = BASE_COST + ILLIQ_COST × median_amount_day / amount_i`，封顶 `COST_CAP`；`BASE_COST = 0.001`、`ILLIQ_COST = 0.001`、`COST_CAP = 0.0075`（Amihud 式非流动性成本）。这组常量之前的算术错误在 2026-09-05 修正并重跑；重跑后 `size` 在 h=10 和 h=20 净正（h=5 为负）。

## 数据与执行口径

- **信号与成交：** 信号日在 `t` 日收盘，入场在下一交易日开盘 `open[t+1]`，出场在 `close[t+h]`；`fwd_ret = close[t+h] / open[t+1] − 1`。
- **基准：** 当日可交易全市场的等权均值（不是市值加权指数）。
- **时点宇宙：** 只算当时可交易的 A 股（剔除 ETF/基金）；退市股票按 `delist_date` 剔除。
- **可执行性：** 入场日一字/封死涨停买不进，该样本剔除；出场日跌停卖不出，顺延到首个可卖日收盘。
- **日历与泄露：** 前向收益按全局交易日历对齐；因子只用过去数据（rolling/shift 因果）；横截面排名只在当日内部做。
- **样本：** A 股前复权日线；训练段前 60%、测试段后 40%；默认选股比例 top/bottom 10%（当日有效股票 < 30 只的日子跳过）。
- **因子库：** `scripts/factor_library.py` 有 28 个原子因子定义；进入矩阵的 14 个是：`size`、`pe_ttm`、`pb`、`roe`、`roa`、`net_margin`、`revenue_growth`、`profit_growth`、`debt_to_asset`、`analyst_rating`、`analyst_upside`、`rating_upgrade`、`main_net_flow`、`super_large_flow`。

## 仓库里有什么

| 路径 | 内容 | 适合谁先看 |
|---|---|---|
| `docs/validation-standard.md` | 十道闸门、摩擦模型、DSR，以及标准背后的失败教训 | 想一次看懂协议的人 |
| `docs/factor-graveyard.md` | 每个因子的死因、三个 PASS 单元的落败记录，以及 42 组之外更早的证伪（ML、技术、事件、资金流） | 想看失败目录的人 |
| `docs/ERRATA.md` | 历史“约 2 倍”措辞的订正（h20 test t 之比 1.44 倍；full-sample t 约 2.6 倍） | 想确认订正后数字的人 |
| `scripts/factor_library.py` | 28 个原子因子定义与数据起始日期（进入矩阵的 14 因子见 `data/reverify_factors.json` 与 `docs/factor-graveyard.md`） | 想看公式的人 |
| `scripts/factor_backtester.py` | 十道闸门回测器（`_verdict`）、动态成本、DSR、试验计数器 | 想看实现的人 |
| `data/`（9 个 JSON） | 只有聚合判决：`reverify_factors.json`（42 单元）、`combined_rerun_20260904.json`（analyst_upside 的 bug/时期/成员/排序）、散户可执行与集中度文件 | 想复算表格的人 |
| `verify.py`、`MANIFEST.json` | 只用标准库的包检查、逐文件 SHA-256 清单 | 想一条命令自检的人 |
| `docs/`（其余） | `DATA_AVAILABILITY.md`、`EXCLUSIONS.md`、`PRIVACY.md`、`SECURITY.md`、`THIRD_PARTY.md`、`REDACTION_LOG.json` | 想看数据可用性与排除项的人 |

推荐阅读顺序：`docs/validation-standard.md` → `data/reverify_factors.json` → `docs/factor-graveyard.md` → `docs/ERRATA.md`。

## 快速开始

包检查只靠本仓库就能跑（Python 3.10+，只用标准库；CI 用 3.12）：

```bash
python -X utf8 verify.py
```

预期输出（实测）：

```json
{
  "ok": true,
  "package": "factor-falsification",
  "files": 31,
  "bytes": 252985,
  "errors": [],
  "error_count": 0
}
```

它检查什么：逐文件对照 `MANIFEST.json`（SHA-256）、禁止的路径片段与文件类型、凭据与 PII 文本模式。它不做什么：不重算因子统计、不重跑闸门判决或回测。检查通过只表示包完整，不代表科学结论被独立复现。

想从判决文件复算 36 / 3 / 3 的分布：

```bash
python -X utf8 -c "import json; from collections import Counter; d=json.load(open('data/reverify_factors.json', encoding='utf-8')); print(Counter((r.get('verdict') or 'no-sample') for r in d))"
# Counter({'FAIL': 36, 'no-sample': 3, 'PASS': 3})
```

## 你能复现什么、不能复现什么

| 可以 | 不可以 |
|---|---|
| 复用十道闸门标准、因子定义和回测器源码 | 单独运行回测器：它依赖 FinAgent 数据层（`src.agent.factor_library`、`src.analysis.limit_up`），要读 `system.data_root` 下的 SQLite `market_data.db` |
| 复算 36/3/3 的计数、查看全部聚合判决 | 没有授权 A 股数据就重算矩阵（原始数据已排除：供应商许可、版权、体量、隐私） |
| 阅读三个 PASS 单元的落败记录 | 在仓库现有聚合字段之外重跑 DSR 或试验计数 |
| 运行 `verify.py` 确认包完整性 | 把 `verify.py` 通过当作独立复现 |

三个通过十道闸门的单元及各自事后核查的落败依据，也以机读形式记录在 `data/post_protocol_checks.json`（3 个 PASS 单元，存活 0 个）。

## 范围与局限

- **特定样本、特定协议下的负结果。** 2016 年起的 A 股数据（注意：按 `scripts/factor_library.py`，部分输入起始更晚——基本面 2016-04-30；资金流字段 2024-01-02；部分估值字段 2025-08-01）、14 个因子、一个成本模型、一次训练/测试切分。它不能证明“横截面信号不存在”，也不能证明“因子投资不可能”。
- **阈值是协议选择。** 0.75 的子区间一致性、20% 覆盖率、DSR 0.95、|t| ≥ 2 都是事先声明的约定，不是普适常数。
- **“0/39”是协议裁决的结果**，不是 39 次相互独立的证伪。
- **DSR 实现没有被独立验证**，`T` 依赖试验日志的完整性。
- **不合并。** MC4 的 61 因子普查是另一套协议：台账记“硬性闸门 0/61 通过”，但标记为仪器混淆、不引用（C11）；普查自身报的是 44 个弱/未决、6 个反向、6 个不可测、5 个候选待过十道闸门和盲 holdout。PandaAI 的六份报告、五因子池探索属于平台特定结果，同样不合并。
- **不是投资建议。**

## 术语表

| 术语 | 含义 |
|---|---|
| 单元（cell） | 一个“因子 × 持有期”组合（如 `size` 的 h=20），分析的单位 |
| h = 5 / 10 / 20 | 持有期，单位为交易日 |
| test 超额 | 样本外（后 40% 日期）相对当日等权全市场的平均超额 |
| 净超额 | 经动态成本模型后的超额（第 2 门） |
| DSR | Deflated Sharpe Ratio；第 7 门要求在试验次数 `T` 下 ≥ 0.95 |
| `T = 111` | DSR 失败标签里记录的累计候选搜索计数（36 个 FAIL 中的 34 个），不是 42 个单元 |
| qfq | A 股前复权价格 |
| 时点宇宙（PIT） | 当时可交易、已剔除退市股票的股票池 |
| MC4 普查 | 另一条 61 因子预筛（C11，仪器混淆，不引用），不是十道闸门矩阵 |
| PASS（闸门标签） | 通过全部十道闸门的单元；后续检查仍可否决它 |
| beta / alpha | β 是由共同暴露（如市场或市值）解释的收益；α 是超出该暴露的收益。原始收益为正但 α 不显著的单元不算存活 |
| 预注册（prespecified） | 在看到任何结果之前就写死在协议里（这里 42 个单元 = 14 个因子 × 3 个持有期）；事后挑选的都标为探索性 |
| 退市 / 幸存者偏差订正 | 对退出样本的股票（退市）调整收益，避免只统计仍上市的幸存者；协议对收益序列做了这项订正 |
| 仪器混淆（instrument-confounded） | 结果与测量方式无法分离（可能是仪器/方法而不是因子造成的）；标记出来，不作为证据引用 |

## 常见问题

<details>
<summary><b>这是“因子投资不行”的证明吗？</b></summary>

不是。这是 2016 年以来、一个 A 股样本、一个因子库、一个成本模型、一套协议下的负结果。它不能证明横截面信号不存在，也不能说明这些因子在其他市场或样本里会失败。
</details>

<details>
<summary><b>我能重跑回测吗？</b></summary>

只靠本仓库不行。`scripts/factor_backtester.py` 依赖 FinAgent 数据层和授权后的 SQLite 行情库，原始 A 股数据没有随仓库发布。开箱即用的只有 `verify.py`。
</details>

<details>
<summary><b>绿色 CI 检查代表什么？</b></summary>

只代表这个包与 `MANIFEST.json` 一致、没有禁止的文件类型或路径、没有命中凭据/PII 模式。它是包完整性检查，不是科学复现。
</details>

<details>
<summary><b>为什么 size 的 h=10 和 h=20 过了闸门却没存活？</b></summary>

它们通过了十道闸门的合取，但 `size` 是小市值 β；退市/幸存者偏差修正后超额转负（`docs/factor-graveyard.md`；`docs/validation-standard.md` §4.6）。
</details>

<details>
<summary><b>为什么 analyst_upside 的 h=20 没过后续检查？</b></summary>

四个原因（复权 bug 是虚高，修复后该单元仍过闸）：复权口径 bug 抬高了 h20 test t（修复后 10.598 → 7.371，1.44 倍）；超额集中在 2016–2017（按年 +12.09%、+22.86%）；成员口径 −0.83% 对排序口径 +3.59%，说明信号只在排序极值端；散户覆盖约 27%，top-5 散户可执行组合净 t = 0.62。
</details>

<details>
<summary><b>T = 111 是什么？</b></summary>

回测器跨会话累计并写入 DSR 失败标签的候选搜索计数（36 个 FAIL 里有 34 个）。它不是 42 个单元，且只有试验日志完整时才准确。
</details>

<details>
<summary><b>0/39、MC4 的 0/61、PandaAI 的数字能加在一起吗？</b></summary>

不能。它们是不同的协议、不同的样本、不同的分母（论文 §3.4）。MC4 还标了仪器混淆（C11），不引用。
</details>

<details>
<summary><b>factor-graveyard 里的“约 2 倍”怎么理解？</b></summary>

那是历史写法。`docs/ERRATA.md` 已订正：h20 test t 之比是 1.44 倍（10.598 → 7.371）；约 2.6 倍是 full-sample t（18.629 → 7.083）。历史文本保留不改，引用时用 ERRATA 里的数值。出现该历史措辞的 2026-09-05 旧快照归档于[遗留快照仓库](https://github.com/ON9z/factor-falsification-legacy)。
</details>

## 引用

```bibtex
@software{lin_factor_falsification_2026,
  author  = {Lin, Jiadong},
  title   = {Factor Falsification: 42 Prespecified Cells, Three Apparent Survivors, Zero That Survive},
  year    = {2026},
  version = {0.2.4},
  url     = {https://github.com/ON9z/factor-falsification-release},
  note    = {Protocol-specific negative result; raw A-share data excluded}
}
```

论文标题为 *No Survivors in 42 Prespecified Factor Cells: Protocol-Specific Negative Results in A-Share Cross-Sectional Factor Research*（作者 Jiadong Lin，林嘉栋）。arXiv 投稿待定（需要 endorser），目前没有 arXiv 编号。机器可读的引用元数据在 `CITATION.cff`。

## 许可

代码采用 MIT License（`LICENSE`）；文档采用 CC BY 4.0（`LICENSE-CC-BY-4.0`）。适用范围、排除项与免责声明见 `LICENSING.md`。GitHub 会把根目录 `LICENSE` 识别为 MIT。

## 相关发布

这四个仓库是同一个研究计划的独立发布；数字不能跨仓库合并。

| 仓库 | 是什么 | 方向 |
|---|---|---|
| [FinAgent](https://github.com/ON9z/finagent-paper-release) | 中国金融市场的纸面交易研究原型 + 28 条主张台账 | LLM 智能体与评测治理 |
| [RAG 评测](https://github.com/ON9z/rag-evaluation-release) | 检索覆盖不等于答案正确：一次小型 RAG 评测 | LLM 评测与测量 |
| Factor Falsification（本仓库） | 42 个预设 A 股因子单元的十道闸门验证：0 个存活 | 因子研究 |
| [PandaAI Mining](https://github.com/ON9z/pandaai-mining-release) | PandaAI 因子挖掘探索：五因子池，不声称 alpha | 因子研究 |

`-release` 后缀表示本研究计划的脱敏、带版本的公开发布。Factor Falsification 的更早快照（2026-09-05）已归档于[遗留快照仓库](https://github.com/ON9z/factor-falsification-legacy)，已被 `-release` 仓库取代。同一作者的其他工作：[agent-lessons](https://github.com/ON9z/hoh-lun-ong-gow) —— 长程 AI Agent 协作的失效模式与工程准则（活跃维护）。

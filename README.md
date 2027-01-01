# Factor Falsification: 42 Prespecified Cells, Three Apparent Survivors, Zero That Survive

English | [中文](README.zh.md) | [日本語](README.ja.md)

[![License: MIT + CC BY 4.0](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue)](#license)
[![Verify](https://github.com/ON9z/factor-falsification-release/actions/workflows/verify.yml/badge.svg)](https://github.com/ON9z/factor-falsification-release/actions/workflows/verify.yml)
![Release](https://img.shields.io/badge/release-v0.2.4-blue)
![Status](https://img.shields.io/badge/status-protocol--specific%20negative%20result-orange)

Lifecycle: research release v0.2.4 (2027-01-01; dates in UTC+8). Frozen, errata only. Author: Jiadong Lin (林嘉栋), independent researcher; please use GitHub issues for corrections.

> What happens when you actually apply a pre-specified ten-gate standard to a factor library? Fourteen A-share cross-sectional factors are tested at three holding horizons (5, 10, and 20 trading days): 42 prespecified factor–horizon cells. Thirty-nine cells have usable samples. Three pass the ten-gate screen. Then each of those three collapses under post-protocol checks — leaving 0 of 39 evaluable cells.

This repository publishes the protocol, the factor definitions, the backtester source, and the aggregate verdicts behind that negative result. Raw A-share data are not included.

Who this is for: researchers and practitioners who want a worked record of pre-specified factor validation; 0 survivors is the intended result of a falsification protocol, and the value is the protocol and the audit trail. Not a source of tradable signals.

![Factor Falsification funnel overview](assets/overview.svg)

## TL;DR

- **What was tested.** 14 A-share cross-sectional factors × 3 horizons = 42 prespecified cells. 39 evaluable; 3 no-sample (`analyst_rating`, all horizons). Forward-adjusted daily data from 2016 onward; dynamic cost model; train = first 60% / test = last 40%.
- **What the ten-gate screen says.** 36 FAIL, 3 PASS, 3 no-sample. Final survivors: 0/39.
- **The three apparent survivors and why they fail the post-protocol checks:**
  - `size` at h=10 and h=20 — passes the gates, but it is a small-cap beta; after delisting/survivorship correction the excess turns negative.
  - `analyst_upside` at h=20 — passes, then fails post-protocol checks on four grounds: an adjustment bug inflated its test t (h20 10.598 → 7.371, 1.44×; even after the fix the cell still passes the gates); concentration in the 2016–2017 small-cap momentum regime; membership vs ranking (full_membership −0.83% vs full_ranking +3.59%); and retail executability (coverage ≈ 27%; top-5 retail-executable variant net t = 0.62).
- **What this does not show.** That factor investing is impossible or that no cross-sectional signal exists anywhere. This is a protocol-specific negative result on one A-share sample, one factor library, one cost model. It is not pooled with the MC4 61-factor sweep (0/61 hard-gate passes, instrument-confounded, not cited) or with PandaAI's six-report, five-factor-pool exploration — different protocols, different counts.

## The 42-cell matrix at a glance

| Stage | Cells |
|---|---:|
| Prespecified (14 factors × 3 horizons) | 42 |
| Evaluable | 39 |
| No usable sample (`analyst_rating` h=5, 10, 20) | 3 |
| Ten-gate screen: PASS | 3 |
| Ten-gate screen: FAIL | 36 |
| Survive the post-protocol checks | 0 |

Source: `data/reverify_factors.json` (one object per cell; 36 `FAIL`, 3 `PASS`, 3 `error: 无样本`).

### The three PASS cells, and what happened next

| Factor (direction) | h | Test excess (t) | Net excess (t) | Why it does not survive |
|---|---:|---|---|---|
| `size` (long small cap) | 10 | +0.84% (7.94) | +0.35% (3.29) | Small-cap beta, not alpha; excess turns negative after delisting/survivorship correction |
| `size` (long small cap) | 20 | +1.80% (9.82) | +1.31% (7.14) | Same |
| `analyst_upside` (long high) | 20 | +0.77% (7.47) | +0.44% (4.34) | Adjustment-bug inflation corrected (h20 test t 10.598 → 7.371, 1.44×; still passes gates); 2016–2017 regime concentration; membership vs ranking; retail not executable |

Values are from the matrix file `data/reverify_factors.json` (test segment, out-of-sample). For `size`, the delisting/survivorship-negative result is reported in `docs/factor-graveyard.md` and the paper; no separate corrected series is shipped in this repository.

`analyst_upside`, the closest thing to a survivor — the full collapse record (`data/combined_rerun_20260904.json`, `data/analyst_upside_*.json`, `docs/factor-graveyard.md`):

1. Adjustment bug (inflation, not a rejection check). h20 test t is 10.598 before the fix and 7.371 after (1.44×); the full-sample t goes 18.629 → 7.083 (2.63×). `docs/ERRATA.md` records this correction: the historical "~2×" wording refers to the test-t ratio. The matrix cell (`data/reverify_factors.json`) stores 7.465 from the matrix rerun; the 7.371 figure is from `data/combined_rerun_20260904.json`. Even after the fix the cell still passes all ten gates — the collapse comes from the checks below.
2. Regime concentration. h20 `by_year_top_excess`: 2016 +12.09% (t 8.91), 2017 +22.86% (t 12.02); 2021 −1.33%, 2022 −1.57%, 2023 −2.92%, 2024 −3.47% (t −7.61), 2025 −0.71%.
3. Membership vs ranking. h20 `full_membership` excess is −0.83% (t −6.02) while `full_ranking` is +3.59% (t 16.90): the signal lives in the ranking extreme, not in "stocks analysts like".
4. Retail not executable. Coverage is 0.2685 (≈ 27%); the top-5 retail-executable variant has net excess +0.14% with net t = 0.62 (n = 1029). Other portfolio cuts are shown in `data/analyst_upside_retail_executable.json`.

### Deflated Sharpe Ratio and the meaning of T = 111

Gate 7 uses the Deflated Sharpe Ratio (Bailey & López de Prado) with `DSR ≥ 0.95`, where `T` is the cumulative candidate-search count persisted across sessions — not the 42 cells. The gate labels record `T = 111` in 34 of the 36 FAIL cells; `T` counts cumulative candidate searches, and it is only as complete as the trial log. 2 FAIL cells (`size` h=5, `analyst_upside` h=10) failed other gates and passed this one.

## The ten gates

A cell passes only if all applicable gates pass; any failure gives FAIL. Coding: `scripts/factor_backtester.py` (`_verdict`); narrative: `docs/validation-standard.md`.

| # | Gate | Pass criterion | Guards against |
|---|---|---|---|
| 1 | Test excess significance | test excess > 0 and \|t\| ≥ 2 | direction + noise |
| 2 | Net-of-cost excess | `excess_net > 0` and `net_t ≥ 2` | gross-significant, net-insignificant factors |
| 3 | Train/test sign agreement | same sign out of sample | in-sample-only reversal |
| 4 | Sub-period sign consistency | `sign_consistent_frac ≥ 0.75` | single-period luck |
| 5 | Permutation test | `p < 0.05` (test t < 1.5 fails directly) | cross-sectional noise |
| 6 | Increment (composites only) | `increment > 0` vs the best single component | composite that is a re-labelled single factor |
| 7 | Deflated Sharpe Ratio | `DSR ≥ 0.95` with `T` = cumulative search count | multiple testing / search self-deception |
| 8 | Coverage sentinel | coverage ≥ 20% | coverage-subset masquerading as full-universe alpha |
| 9 | Missing-mechanism audit | no systematic size/industry/ST bias in the covered subset | covered subset being "another factor" |
| 10 | Data contract | point-in-time universe, sane prices, finite factor; any violation = data bug | dirty data as signal |

Dynamic friction model (`scripts/factor_backtester.py`): `cost = BASE_COST + ILLIQ_COST × median_amount_day / amount_i`, capped at `COST_CAP`, with `BASE_COST = 0.001`, `ILLIQ_COST = 0.001`, `COST_CAP = 0.0075` (Amihud-style illiquidity cost). An earlier arithmetic error in these constants was fixed on 2026-09-05; after the rerun, `size` is net-positive at h=10 and h=20 (negative at h=5).

## Data and execution conventions

- **Signal and fills:** signal at the close of day `t`; entry at the next trading day's open `open[t+1]`; exit at `close[t+h]`; `fwd_ret = close[t+h] / open[t+1] − 1`.
- **Benchmark:** equal-weight mean of the tradable universe on the same day (not a cap-weighted index).
- **Point-in-time universe:** tradable A-shares only (ETFs/funds excluded); delisted stocks removed by `delist_date`.
- **Executability:** entry-day one-word/closed limit-up is un-buyable and excluded; exit-day limit-down is deferred to the first sellable close.
- **Calendar and leakage:** forward returns aligned on a global trading calendar; factors use only past data (rolling/shift causal); cross-sectional ranks are within-day only.
- **Sample:** A-share daily qfq data; train = first 60% of dates, test = last 40%; default selection = top/bottom 10% (days with < 30 names skipped).
- **Factor library:** 28 atomic factor definitions in `scripts/factor_library.py`; 14 enter the matrix: `size`, `pe_ttm`, `pb`, `roe`, `roa`, `net_margin`, `revenue_growth`, `profit_growth`, `debt_to_asset`, `analyst_rating`, `analyst_upside`, `rating_upgrade`, `main_net_flow`, `super_large_flow`.

## What's inside

| Path | What it holds | Start here if you… |
|---|---|---|
| `docs/validation-standard.md` | The ten gates, the friction model, DSR, and the failure history behind the standard | want the protocol in one place |
| `docs/factor-graveyard.md` | Per-factor death causes, the collapse record of the three PASS cells, and earlier falsifications outside the 42-cell matrix (ML, technical, event, flow families) | want the failure catalogue |
| `docs/ERRATA.md` | Correction of the historical "~2×" wording (h20 test-t ratio 1.44×; full-sample t ~2.6×) | want the corrected numbers |
| `scripts/factor_library.py` | 28 atomic factor definitions and data availability dates (the 14 factors used in the matrix are listed in `data/reverify_factors.json` and `docs/factor-graveyard.md`) | want the formulas |
| `scripts/factor_backtester.py` | Ten-gate backtester (`_verdict`), dynamic cost, DSR, trial counter | want the implementation |
| `data/` (9 JSON files) | Aggregate verdicts only: `reverify_factors.json` (42 cells), `combined_rerun_20260904.json` (analyst_upside bug/regime/membership/ranking), retail and concentration files | want to re-derive the tables |
| `verify.py`, `MANIFEST.json` | Stdlib-only package integrity check and per-file SHA-256 manifest | want a one-command check |
| `docs/` (other) | `DATA_AVAILABILITY.md`, `EXCLUSIONS.md`, `PRIVACY.md`, `SECURITY.md`, `THIRD_PARTY.md`, `REDACTION_LOG.json` | want provenance and exclusions |

Suggested reading order: `docs/validation-standard.md` → `data/reverify_factors.json` → `docs/factor-graveyard.md` → `docs/ERRATA.md`.

## Quick start

The package check works from this repository alone (Python 3.10+, standard library only; CI uses 3.12):

```bash
python -X utf8 verify.py
```

Expected output:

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

What it checks: every file against `MANIFEST.json` (SHA-256), forbidden path fragments and file types, and credential/PII text patterns. What it does not do: it does not recompute factor statistics, gate verdicts, or backtests. A passing check means the package is intact, not that the science has been independently replicated.

To recompute the 36 / 3 / 3 split from the verdict file:

```bash
python -X utf8 -c "import json; from collections import Counter; d=json.load(open('data/reverify_factors.json', encoding='utf-8')); print(Counter((r.get('verdict') or 'no-sample') for r in d))"
# Counter({'FAIL': 36, 'no-sample': 3, 'PASS': 3})
```

## What you can and cannot reproduce

| You can… | You cannot… |
|---|---|
| Reuse the ten-gate standard, factor definitions, and backtester source | Run the backtester standalone: it imports the FinAgent data layer (`src.agent.factor_library`, `src.analysis.limit_up`) and reads a SQLite `market_data.db` from `system.data_root` |
| Re-derive the 36/3/3 counts and inspect every aggregate verdict | Recompute the matrix without licensed A-share data (raw data excluded; vendor-license, copyright, size, privacy) |
| Read the collapse record of the three PASS cells | Re-run the DSR or trial-log accounting beyond the shipped aggregate fields |
| Run `verify.py` to confirm package integrity | Treat `verify.py` passing as an independent replication |

The three ten-gate PASS cells and the post-protocol grounds on which each fails are also recorded machine-readably in `data/post_protocol_checks.json` (3 PASS cells, 0 survivors).

## Scope and limitations

- **A protocol-specific negative result on one sample.** A-share data from 2016 onward (note: per `scripts/factor_library.py`, some inputs start later — fundamentals 2016-04-30; money-flow fields 2024-01-02; some valuation fields 2025-08-01), 14 factors, one cost model, one train/test split. It does not prove that no cross-sectional signal exists or that factor investing is impossible.
- **Thresholds are protocol choices.** 0.75 sub-period consistency, 20% coverage, DSR 0.95, |t| ≥ 2 are declared choices, not universal constants.
- **"0/39" counts protocol adjudications**, not 39 independent falsifications.
- **The DSR implementation is not independently validated**, and `T` depends on a complete trial log.
- **Not pooled.** The MC4 61-factor sweep is a different protocol: the ledger records 0/61 hard-gate passes but marks it instrument-confounded and not cited (C11); the sweep itself reports 44 weak/undecided, 6 reverse, 6 unmeasurable, and 5 candidates pending the ten gates and a blind holdout. The PandaAI six-report, five-factor-pool exploration is platform-specific and also not pooled.
- **Not investment advice.**

## Glossary

| Term | Meaning |
|---|---|
| Cell | A factor–horizon pair (e.g., `size` at h=20); the unit of analysis |
| h = 5 / 10 / 20 | Holding horizon in trading days |
| Test excess | Out-of-sample (last 40% of dates) mean excess return over the equal-weight universe |
| Net excess | Excess return after the dynamic cost model (gate 2) |
| DSR | Deflated Sharpe Ratio; gate 7 requires ≥ 0.95 given trial count `T` |
| `T = 111` | Cumulative candidate-search counter recorded in the DSR gate labels (34 of 36 FAIL cells); not the 42 cells |
| qfq | Forward-adjusted A-share prices |
| PIT universe | Point-in-time tradable universe with delisted names removed |
| MC4 sweep | A separate 61-factor pre-screen (C11, instrument-confounded, not cited); not the ten-gate matrix |
| PASS (gate label) | A cell that passed all ten gates; post-protocol checks can still reject it |
| beta / alpha | Beta is return explained by a common exposure (e.g. market or size); alpha is return beyond that exposure. A cell with positive raw return but no significant alpha is not a survivor |
| Prespecified | Fixed in the protocol before any result was seen (here: 42 cells = 14 factors × 3 horizons); anything chosen after looking is labelled exploratory |
| Delisting / survivorship correction | Adjusting returns for stocks that leave the sample (delisting) so that currently listed survivors are not the only ones counted; the protocol applies it to the return series |
| Instrument-confounded | A result that cannot be separated from how it was measured (the instrument/method, not the factor, may explain it); flagged and not cited as evidence |

## FAQ

<details>
<summary><b>Is this proof that factor investing does not work?</b></summary>

No. It is a protocol-specific negative result on one A-share sample, one factor library, and one cost model, for the period from 2016 onward. It does not prove that no cross-sectional signal exists or that these factors fail in other markets or samples.
</details>

<details>
<summary><b>Can I rerun the backtest?</b></summary>

Not from this repository alone. `scripts/factor_backtester.py` depends on the FinAgent data layer and a licensed SQLite market database, and the raw A-share data are not included. Only `verify.py` runs out of the box.
</details>

<details>
<summary><b>What does the green CI check mean?</b></summary>

That the package matches `MANIFEST.json`, contains no forbidden file types or paths, and trips no credential/PII patterns. It is a package integrity check, not a scientific replication.
</details>

<details>
<summary><b>Why did size h=10 and h=20 pass the gates but not survive?</b></summary>

They passed the ten-gate conjunction, but `size` is a small-cap beta; after delisting/survivorship correction the excess turns negative (`docs/factor-graveyard.md`; `docs/validation-standard.md` §4.6).
</details>

<details>
<summary><b>Why did analyst_upside at h=20 fail post-protocol checks?</b></summary>

Four reasons: an adjustment bug inflated h20 test t (10.598 → 7.371 after the fix, 1.44×); the excess is concentrated in 2016–2017 (+12.09% and +22.86% by year); membership (-0.83%) vs ranking (+3.59%) shows the signal lives in the ranking extreme; and retail coverage is ≈ 27% with top-5 retail-executable net t = 0.62.
</details>

<details>
<summary><b>What is T = 111?</b></summary>

The cumulative candidate-search count persisted by the backtester and recorded in the DSR gate labels (34 of 36 FAIL cells). It is not the 42 cells, and it is only as complete as the trial log.
</details>

<details>
<summary><b>Can I add 0/39, MC4's 0/61, and PandaAI's counts together?</b></summary>

No. They are different protocols, different samples, and different denominators (paper §3.4). The MC4 sweep is also marked instrument-confounded (C11) and not cited.
</details>

<details>
<summary><b>What is the ~2× wording in the graveyard file?</b></summary>

A historical phrase. `docs/ERRATA.md` corrects it: the h20 test-t ratio is 1.44× (10.598 → 7.371); the ~2.6× ratio is the full-sample t (18.629 → 7.083). The historical text is left unchanged; use the ERRATA values. The older 2026-09-05 snapshot where that wording appears is archived at [the legacy snapshot repository](https://github.com/ON9z/factor-falsification-legacy).
</details>

## Citation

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

The manuscript is titled *No Survivors in 42 Prespecified Factor Cells: Protocol-Specific Negative Results in A-Share Cross-Sectional Factor Research* (Jiadong Lin, 林嘉栋). arXiv submission is pending (needs an endorser); no arXiv ID exists yet. Machine-readable citation metadata is in `CITATION.cff`.

## License

Code is released under the MIT License (`LICENSE`); documentation is released under CC BY 4.0 (`LICENSE-CC-BY-4.0`). Scope, exclusions and disclaimers are in `LICENSING.md`. GitHub detects the root `LICENSE` as MIT.

## Related releases

These four repositories are independent releases from one research programme. Counts are not pooled across them.

| Repository | What it is | Area |
|---|---|---|
| [FinAgent](https://github.com/ON9z/finagent-paper-release) | Paper-trading research prototype for Chinese markets + 28-claim ledger | LLM agents & evaluation governance |
| [RAG Evaluation](https://github.com/ON9z/rag-evaluation-release) | Coverage is not answer correctness: a small RAG evaluation | LLM evaluation & measurement |
| Factor Falsification (this repo) | Ten-gate validation of 42 prespecified A-share factor cells: 0 survivors | Factor research |
| [PandaAI Mining](https://github.com/ON9z/pandaai-mining-release) | PandaAI factor-mining exploration: five-factor pool, no alpha claim | Factor research |

The `-release` suffix marks sanitized, versioned public releases of this research programme. An earlier 2026-09-05 snapshot of Factor Falsification is archived at [the legacy snapshot repository](https://github.com/ON9z/factor-falsification-legacy) and is superseded by the `-release` repository. Other work by the same author: [agent-lessons](https://github.com/ON9z/hoh-lun-ong-gow) — failure modes and engineering guidelines for long-horizon AI agent collaboration (active).

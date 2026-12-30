# Factor Falsification: 42 Prespecified Cells, Three Apparent Survivors, Zero That Survive

**English** | [中文](README.zh.md) | [日本語](README.ja.md)

![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue) ![verify](https://img.shields.io/badge/verify.py-passing-brightgreen) ![status](https://img.shields.io/badge/status-protocol--specific-orange)

This repository documents a ten-gate validation of 14 A-share cross-sectional factors at three holding horizons (5, 10, and 20 trading days; forward-adjusted daily data from 2016 onward). There are 42 prespecified cells, 39 evaluable, and three with no usable sample (`analyst_rating`, all horizons). Three cells pass the ten-gate screen, then fail post-protocol checks. The final count is 0/39 evaluable cells surviving.

## What happened to the three apparent survivors
- `size` at h=10 and h=20 passes the gates, but it is a small-cap beta; after delisting/survivorship correction the excess turns negative.
- `analyst_upside` at h=20 passes, then fails on three counts: an adjustment bug (h20 test t 10.6 → 7.4, 1.44×), concentration in the 2016–2017 small-cap momentum regime, and retail executability (coverage about 27%, retail net t 0.62).
- The matrix labels are 36 FAIL, 3 PASS, and 3 no-sample **from the ten-gate screen**; final survivors are 0/39. The Deflated Sharpe Ratio depends on a complete trial count `T`; the failing-gate labels record `T=111`, which counts cumulative candidate searches, not the 42 cells, and it is only as complete as the trial log.
- A separate MC4 61-factor sweep is not a ten-gate verdict: the ledger records 0/61 hard-gate passes but marks it instrument-confounded and not cited (C11), while the sweep itself reports 44 weak/undecided, 6 reverse, 6 unmeasurable, and 5 candidates pending ten gates and a blind holdout. It is not comparable and is not pooled with this matrix.

## What is inside
- `docs/validation-standard.md`, `docs/factor-graveyard.md`, `scripts/factor_library.py` (28 atomic definitions; 14 enter the matrix), `scripts/factor_backtester.py`, `data/reverify_factors.json`, and aggregate rerun JSON.
- `docs/ERRATA.md` records a historical "~2×" wording correction: the h20 test-t ratio is 1.44× (10.6→7.4); ~2.6× is the full-sample t.
- Package check: `python -X utf8 verify.py` (Python 3.10+, standard library only) checks the manifest hashes, forbidden file types/paths, and secret/PII patterns. It prints a JSON result (`ok: true`, file count, byte count, errors). It does not recompute retrieval metrics or judge scores; the green badge means the package is intact, not that the science has been independently replicated.

Raw A-share data are not included; the backtester depends on the FinAgent data layer and its schema and does not run standalone. Code is MIT; documentation is CC BY 4.0.

## What you can and cannot reuse
You can reuse the ten-gate standard, factor definitions, source code, and aggregate verdicts, and check the package integrity. You cannot reproduce the matrix without licensed A-share data. This is a protocol-specific negative result on one sample and period; it does not prove that no cross-sectional signal exists or that factor investing is impossible.
Related: [RAG evaluation](https://github.com/ON9z/rag-evaluation-release) · [FinAgent](https://github.com/ON9z/finagent-paper-release) · [PandaAI](https://github.com/ON9z/pandaai-mining-release).

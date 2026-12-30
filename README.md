# Factor falsification (protocol and aggregate verdicts)

Documentation, factor definitions, backtester source, and aggregate verdict JSON for a 10-gate A-share cross-sectional factor study. Fourteen factors at three horizons give 42 prespecified cells; 39 are evaluable and three (`analyst_rating`, all horizons) have no sample. Three cells pass initially (`size` h10/h20, `analyst_upside` h20), all three collapse under deeper checks, and none of the 39 evaluable cells survives the full protocol.

## What this does not mean
This is not a universal falsification of factors or proof that no alpha exists. The 10 gates are protocol-specific; the Deflated Sharpe Ratio depends on a complete trial count `T`; raw A-share data are excluded. The backtester depends on the FinAgent data layer and does not run standalone.

Aggregate verdicts were recomputed on 2026-12-31: 42 rows, 36 FAIL, 3 PASS, 3 no-sample (`analyst_rating` all horizons). Erratum: the source README/graveyard describe the `analyst_upside` adjustment bug as "~2×"; on the h20 test t the ratio is 1.44× (10.6→7.4); ~2.6× is the full-sample t (18.6→7.1).

Verify with `python -X utf8 verify.py`.

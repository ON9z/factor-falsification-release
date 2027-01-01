# Errata to historical source notes (2026-12-31)

The historical text being corrected (the "~2×" wording) lives in the 2026-09-05 legacy snapshot, archived at https://github.com/ON9z/factor-falsification-legacy and superseded by this `-release` repository; it is kept unchanged there.


- The source README and `factor-graveyard.md` describe the `analyst_upside` adjustment bug as a "~2×" inflation of test t. In `data/combined_rerun_20260904.json`, h20 test t is 10.598 before and 7.371 after the fix (1.44×); the ~2.6× ratio is the full-sample t (18.629→7.083). The historical text is left unchanged; use the h20 ratio for the 42-cell matrix.
- Counts: 42 prespecified cells; 39 evaluable; 3 no-sample (`analyst_rating` all horizons); 3 PASS the ten-gate conjunction and then fail post-protocol checks; 0/39 evaluable survivors.

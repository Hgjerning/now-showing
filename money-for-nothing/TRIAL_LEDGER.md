# A11 trial ledger

Programme total before: 32 run.

| # | date | hypothesis | spec | outcome |
|---|---|---|---|---|
| A11-1 | 2026-09-25 | Buffer band beats monthly after 25bp costs | `PREREGISTRATION_A11_2026-09-25.md` | **failed, narrowly**: net Sharpe gain +0.062 [-0.016, +0.165], p 0.094 (gate 0.025). At 50 bp p 0.028, just above the gate (reported, not tested); on the corrected list p 0.007. Prediction (pass, about 50%) was a coin flip. |
| A11-2 | 2026-09-25 | Quarterly beats monthly after 25bp costs | `PREREGISTRATION_A11_2026-09-25.md` | **failed**: net Sharpe gain +0.039, p 0.238. Prediction (fail) held. |

**Programme total: 34 run, 1 registered (C31-3).**

**Universe-corrected re-run (2026-10-07; not a new trial, verdicts stand).** On the point-in-time S&P 500 (actual members at
each month-end, Sharadar add/remove history) instead of the top 500 among ever-members (`_shared/rerun_season1_pit.py`,
results in `results_pit/`; the published rule on today's data reproduces `results/`, see `rerun_comparison.csv`):
A11-1 net Sharpe gain +0.062 (p 0.094) -> **+0.097 [0.017, 0.207], p 0.036**, still above the 0.025 gate; A11-2 +0.039 (p 0.238)
-> +0.006 (p 0.455). Monthly momentum gross 22.0% -> 15.7% a year; momentum minus EW universe net 25 bp t 1.84 -> 0.26;
break-even cost 63 -> 26 bp. The survivor list flattered momentum, not the band. Article section 4 reports both.

**2026-10-23 (stress test): verdict of record = corrected list** (SEASON1_RERUN_SCOPE amendment, decided after the corrected numbers were known). A11-1 +0.097, p 0.036 -> failed; A11-2 +0.006, p 0.455 -> failed: 0 of 2, unchanged. Programme gate (PROGRAMME_GATE.csv, 300 all-in) now uses the record p: A11-1 q 0.25, A11-2 q 0.92. The 2026-10-23 audit also corrected two sentences: 25 bp is a cost per side (Σ|Δw| counts buys and sells), and the survivor-list bias was found after registration, not named in the pre-registration.

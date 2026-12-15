# A10 trial ledger

Programme total before: 40 run.

| # | date | hypothesis | spec | outcome |
|---|---|---|---|---|
| A10-1 | 2026-09-25 | Best of 1,000 rules beats B&H in-sample after White Reality Check | `PREREGISTRATION_A10_2026-09-25.md` | **PASSED**: best IS rule `MA50>MA200 AND RSI2>60` Sharpe 1.24 vs 0.30; Reality Check p 0.0005. Prediction (fail) was WRONG. One plausible source: short-term positive autocorrelation of the pre-1987 index (stale prices; daily lag-1 autocorrelation +0.02 before 1987, −0.07 after), which an investor could not have traded. |
| A10-2 | 2026-09-25 | IS-best rule beats B&H out of sample | `PREREGISTRATION_A10_2026-09-25.md` | **failed**: OOS Sharpe 0.56 vs 0.66, p 0.703; IS winner ranked 540 of 1,000 OOS; IS–OOS rank correlation -0.44. Prediction (fail) held. Deviation: the generator has 88 base rules (not 150), so 912 combinations make up the 1,000. |

**Programme total: 42 run, 1 registered (C31-3).**

## Revisited trials (signed 2026-10-08, `PREREGISTRATION_A10_R_2026-10-08.md`, sha256 37afef8df9ed5313…)

Entered at signing, before the run. These do not change any earlier trial. Family-wide gate across the six revisited trials (C31-4/5, A07-4/5, A10-3/4): 0.0083, reported alongside.

| # | date | hypothesis | spec | outcome |
|---|---|---|---|---|
| A10-3 | 2026-10-08 | IS-best Sharpe difference (0.942) exceeds what year-by-year AR(1) markets produce (500 paths); p < 0.025 | `PREREGISTRATION_A10_R_2026-10-08.md` | **PASSED.** None of 500 year-by-year AR(1) paths reached 0.942: p 0.002 (the smallest attainable). Simulated best-of-1,000 Sharpe difference: median 0.49, 97.5th percentile 0.76; best rule an RSI2 rule on 84% of paths. Prediction (fail) was WRONG. Autocorrelation (mean φ 0.09; 1970s 0.23) explains about half the in-sample edge, not all of it. Reported: with one constant φ the simulated median is 0.13, so the year-to-year variation in autocorrelation matters. Harness check before the run: real data reproduced 0.9417; one timing path (seed 1, max 0.41) was run and is not part of the 500. |
| A10-4 | 2026-10-08 | A10-1 Reality Check still passes at 10 bp one-way costs, T-bill cash, excess-return Sharpe; p < 0.025 | `PREREGISTRATION_A10_R_2026-10-08.md` | **failed.** At 10 bp one-way, T-bill cash, excess-return Sharpe: Reality Check p 0.117 (best rule `CH200/20 OR RSI2>60`, difference 0.37). Prediction (fail) held. Reported: 0 bp p 0.0005; 25 bp p 0.47; 50 bp p 0.67. The A10-1 winner breaks even at 15 bp; the top-10 IS rules switch 44–70 times a year. `results_a10r/`. |

Clarification 1 (2026-10-08, before any computation): T-bill from local Ken French copy (CRSP 202006, sha256 966aa3fd…); cost and simulation details; see prereg.

Revisited family (6 trials, 2026-10-08): 6 run, 2 pass (C31-4 p 0.0002 and A10-3 p 0.002, both below the family gate 0.0083). A07 harness note: the run used `run_distress.py` with the `/home/claude/lib10` path insert removed, because it shadowed the point-in-time library; the corrected run reproduced the 2026-10-01 numbers (A07-1 AUC 0.598) before A07-4/5 were run.

**Stress test, 23 October 2026 (clarification of reading, no trial changed).** The A10-3 note "explains about half the
in-sample edge" is withdrawn: an unregistered null with each year's mean and volatility but no autocorrelation already
gives a best-of-1,000 advantage of median 0.36 (97.5th percentile 0.62; `results/robustness_2026-10-23.json`), so the
search itself produces most of the simulated advantage, and autocorrelation mainly decides that an RSI2 rule wins (84% of
AR(1) paths vs 4%). The A10-1 note's stale-price story is a candidate explanation, reported, not tested. The
constant-φ variant is confounded (it also drops each year's mean and volatility). Programme gate (rebuilt 23 Oct): 300
trials all-in; A10-1 q 0.009, A10-3 q 0.030.

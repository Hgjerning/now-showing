# A09 trial ledger

Programme total before: 21 run.

| # | date | hypothesis | spec | outcome |
|---|---|---|---|---|
| A09-1 | 2026-09-25 | Santa Claus rally window beats placebo 7-day windows, 1972-2025 | `PREREGISTRATION_A09_2026-09-25.md` | **PASSED**: mean +1.15% vs placebo +0.22%, placebo p 0.0128; both halves positive (+1.46 / +0.40 pts, so weakening); hit rate 72%. Prediction (pass, about 60%) held. |
| A09-2 | 2026-09-25 | Turn-of-month window beats placebo 4-day windows, 1988-2026 | same | **failed, narrowly**: +0.33% vs +0.12%, p 0.0257 (gate 0.0167); both halves positive (+0.35 / +0.07). Prediction (fail but positive) held. |
| A09-3 | 2026-09-25 | FOMC day beats placebo days, 2012-2023 | same | **failed**: +0.12% vs +0.03%, p 0.233; second half excess +0.01 pts. In-sample 1994–2011 replicates strongly (+0.35%, p 0.0005). Prediction (fail) held. |

**Programme total: 24 run, 1 registered (C31-3).**

**Revision 2026-10-07 (after external review):** `code/decay_ci.py` adds bootstrap intervals for the publication decay (Santa 52% [-2%, 86%], turn of month 57% [7%, 96%], FOMC 73% [-50%, 158%]; average 61% [14%, 93%]), the decay path by sub-period, and Santa's economic size. **Reported, not gated, not a trial**; programme count unchanged.

- 2026-10-23 (stress test): verdict of record 1 of 3 as registered (index series; the corrected-list rule does not apply). Programme-wide: A09-1 q_BH 0.149 of 267 trials, survives no programme gate. The fade (halves, decades, decay) is reported, not tested; unregistered checks in results/robustness_2026-10-23.json. No trial added.

- 2026-12-02 (data vendor, reported rows only): Yahoo's terms forbid automated downloads, so published numbers must rest on licensed data. S&P 500: EODHD `GSPC.INDX` is identical to the Yahoo series on all 24,791 days since 1927, so no number changes. FTSE 100 (reported replication, not a trial): EODHD has no FTSE 100 index; the row now uses the iShares Core FTSE 100 ETF (`ISF.LSE`, EODHD adjusted close), 2000–2025, n 26: excess +1.63 pts, p 0.0016, hit 85% (was Yahoo ^FTSE 1984–2025, n 42: +1.50 pts, p 0.0002, hit 79%; Yahoo index on the same 2000–2025 years: +1.64 pts, p 0.0012). Code `code/santa_ftse_etf.py`. No trial outcome changes; spent count unchanged; signed pre-registration untouched.

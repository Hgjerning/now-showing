> **Note added 14 October 2026, not part of the signed text below.** The articles were renumbered to match the Now Showing feature numbers. This pre-registration keeps the codes it was signed with: A02 is now A15, A09 is now A11 (trial IDs follow, e.g. A02-1 is now A15-1). Full map: `Articles/RENUMBERING_2026-10-14.md`.

# Pre-registration: A09 "Money for Nothing": does trading less pay? (2026-09-25)

**Written before any number below was computed.**

## 1. Data and strategy (fixed)

- Point-in-time S&P master universe, top 500 by estimated market cap (A06 rule), monthly 2012-01 → 2026-08.
- Signal: 12-1 momentum. Long-only, equal weight.
- **M (monthly):** hold the top decile, fully rebalanced each month.
- **B (buffer band):** buy names entering the top 10%; hold until they fall out of the top 30%;
  equal-weight the holdings each month.
- **Q (quarterly):** as M, rebalanced only in Mar/Jun/Sep/Dec. Weights drift in between.
- Trading cost = c × Σ|w_target − w_drifted| each month. **Primary c = 25 bp** per unit traded.
  Reported: 10 and 50 bp.

## 2. Trials (two; one-sided gate p < 0.025)

| trial | hypothesis | statistic |
|---|---|---|
| **A09-1** | The buffer band beats monthly rebalancing after costs | net Sharpe(B) − net Sharpe(M) > 0; paired stationary bootstrap (mean block 6, 10,000 draws) |
| **A09-2** | Quarterly beats monthly after costs | net Sharpe(Q) − net Sharpe(M) > 0; same |

**Reported:** gross Sharpe, turnover, break-even cost, the equal-weighted top-500 benchmark, and
the band result measured on a live-style book in A02 (+0.160 Sharpe [0.137, 0.186]).

## 3. Expected outcomes

- **A09-1: pass (about 50%).** The band should cut turnover by more than half while keeping most of the signal.
- **A09-2: fail (about 35%).** A quarterly book holds stale signals.

## 4. Ledger

Two trials. Programme total before: 32. After: 34.

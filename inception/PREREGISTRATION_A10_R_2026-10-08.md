> **Note added 14 October 2026, not part of the signed text below.** The articles were renumbered to match the Now Showing feature numbers. This pre-registration keeps the codes it was signed with: A12 is now A10 (trial IDs follow, e.g. A12-1 is now A10-1). Full map: `Articles/RENUMBERING_2026-10-14.md`.

# Pre-registration: A12 revisited: was the 1929–1986 winner just autocorrelation, and could anyone trade it? (2026-10-08)

**SIGNED by Henrik Gjerning, 8 October 2026, before any number in it was computed.** The ledger rows were entered at signing, before the run. Follows
`PREREGISTRATION_A12_2026-09-25.md` and the v2 article. It does not change A12-1 or A12-2.

## 0. Why, and what is already known

A12-1 passed against my prediction:

- The best of 1,000 rules (`MA50>MA200 AND RSI2>60`) had an in-sample Sharpe of 1.24, against 0.30 for
  buy-and-hold, 1929–1986.
- White's Reality Check gave p 0.0005.
- All ten top rules contain a short RSI2 filter.

The ledger offers a guess, not a test: short-term positive autocorrelation in the pre-1987 index
(stale prices). The full-period lag-1 autocorrelation is only +0.02 before 1987, which looks too
small to produce a Sharpe of 1.24. The v2 article therefore calls the pass "unexplained".

**What is seen:** IS and OOS Sharpe ratios of all 1,000 rules, the two full-period
autocorrelations, and the top-10 list.

**What is not seen:**
- autocorrelation by year;
- any simulation;
- any result net of costs or with interest on cash.

## 1. Data (fixed)

- **Index.** S&P 500 `^GSPC` daily close, 1927-12-30 to 1986-12-31 (A12's in-sample period plus
  warm-up). Same 1,000 rules from `code/rules.py`, seed 42.
- **Cash rate.** One-month T-bill, Ken French data library (`F-F_Research_Data_Factors`, monthly
  RF), spread evenly over the trading days of each month. Downloaded once and saved with its sha256
  before any computation.

## 2. Trials (two; Bonferroni 2 → one-sided gate p < 0.025 each)

### A12-3: is the winner more than autocorrelation and volatility clustering?

**Null model.** Year by year, 1928–1986:

- Fit r_t = μ_y + φ_y·r_{t−1} + e_t by OLS on that calendar year's daily returns.
- Simulate r*_t = μ_y + φ_y·r*_{t−1} + e*_t, with e* drawn with replacement from that year's
  residuals.

This keeps each year's mean, volatility and lag-1 autocorrelation and nothing else. Each simulated
path is turned into a price index.

**Run.** 500 paths, seed 42. On each path, all 1,000 rules are run exactly as in A12-1: signal at
close t, position on t+1, monthly Sharpe ratios. Record the maximum over rules of the Sharpe
difference against the path's buy-and-hold.

**Test.** H1: the observed maximum (0.942) is larger than autocorrelation alone produces.
p = (1 + number of paths with maximum ≥ 0.942) / 501.

**Gate:** p < 0.025.

**Reading the result.**
- **A pass** means the RSI2 result is *not* explained by year-by-year linear autocorrelation.
- **A fail** means it can be.

### A12-4: does A12-1 survive costs and a cash rate?

**Method.** Same Reality Check as A12-1 (1,000 rules, IS 1929-01 to 1986-12, monthly Sharpe
differences, stationary bootstrap with mean block 6, 2,000 draws, seed 42), with two changes:

- **Costs.** Strategy returns are net of 10 bp per unit change in position, one way, charged on the
  day of the change.
- **Cash and Sharpe.** Cash earns the T-bill rate. Sharpe ratios of rules and buy-and-hold are
  computed on returns in excess of the T-bill rate.

**Gate:** Reality Check p < 0.025.

**Why 10 bp.** It favours the rules. Trading the 500 stocks of the index before futures (1982) cost
far more.

## 3. Reported, not gated

- **A12-3 variants and detail:**
  - a constant-φ variant (one AR(1) on the whole IS period);
  - the share of paths whose best rule is an RSI2 rule;
  - the simulated distribution of the `RSI2>60` rule's own Sharpe difference;
  - φ_y by year (figure).
- **A12-4 at other costs:** 0, 25 and 50 bp.
- **A12-4 detail:**
  - the cash-rate effect alone (0 bp);
  - turnover (position changes a year) of the top-10 IS rules;
  - the cost at which the best rule's IS Sharpe difference reaches zero.

## 4. Known weaknesses (stated now)

- **The null model is linear.** Stale prices give a specific, partly non-linear pattern (Lo &
  MacKinlay 1990; Boudoukh, Richardson & Whitelaw 1994). A fail of A12-3 shows only that linear
  autocorrelation is enough. A pass does not prove the edge was real or tradable.
- **500 paths.** This sets the smallest attainable p at 1/501 ≈ 0.002, well below the gate. The
  number was chosen for run time before anything was computed.
- **The in-sample period stays the same.** No out-of-sample claim is made here. A12-2 already
  answered that.

## 5. My expected outcomes (to be scored)

- **A12-3: fail (pass about 30%).** I expect φ_y to have been well above +0.02 in the 1940s–1970s,
  and year-by-year autocorrelation of that size to produce maximum Sharpe differences around 0.9 on
  typical paths.
- **A12-4: fail (pass about 20%).** RSI2 rules switch position many times a year. At 10 bp a side
  this should cost several percent a year, and earning T-bills on cash helps all rules but also
  raises the bar.

Henrik's expectation: not stated.

## 6. Ledger rows (entered in `TRIAL_LEDGER.md` at signing, before the run)

| # | date | hypothesis | spec | outcome |
|---|---|---|---|---|
| A12-3 | 2026-10-08 (signed …) | The IS-best Sharpe difference (0.942) exceeds what year-by-year AR(1) markets produce (500 paths) | `PREREGISTRATION_A12_R_2026-10-08.md` | *registered* |
| A12-4 | 2026-10-08 (signed …) | A12-1 Reality Check still passes at 10 bp one-way costs with T-bill cash and excess-return Sharpe | same | *registered* |

Family-wide gate across the three revisited pre-registrations (six trials): 0.0083, reported.

**Signed:** Henrik Gjerning, 2026-10-08. The sha256 of this file is recorded in `TRIAL_LEDGER.md`.

## Clarification 1 (2026-10-08, written after signing and before any computation)

1. **T-bill source.** The Ken French download is blocked from Claude's environment (HTTP 403). The
   T-bill rate is therefore taken from the local copy of the same file:
   - path: `T02_Cycles_Bubbles_Crashes/Case1_Manias_steadystate_Crashes/data/F-F_Research_Data_Factors.CSV`;
   - CRSP vintage 202006, monthly RF 1926-07 to 2020-06 (Ibbotson one-month T-bill);
   - sha256 966aa3fd….

   This covers the whole test period, 1929–1986. Daily cash return = monthly RF ÷ number of trading
   days in that month.
2. **Costs.** A cost of c × |position change| is charged on the first day the new position is held.
   Buy-and-hold pays no costs.
3. **Excess returns.** Each strategy's daily return = pos·r + (1 − pos)·rf − cost. Monthly returns are
   compounded as in A12-1. Sharpe ratios use monthly return minus monthly RF, for rules and for
   buy-and-hold.
4. **Simulated paths.**
   - Start: the real close of 1927-12-30. Simulated daily returns cover 1928-01-03 to 1986-12-31.
   - AR fit: OLS per calendar year y on that year's daily returns. The first day of each year uses the
     previous day's simulated return as its lag.
   - Rules and the in-sample window (1929-01 to 1986-12) are as in A12-1.

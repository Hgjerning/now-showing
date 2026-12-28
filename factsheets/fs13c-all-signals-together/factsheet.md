# FACTSHEET FS13c · All signals together

> **Correction of 28 December 2026.** One of the three signals in the US debt issuance composite, net financial asset growth, was calculated wrongly: the code took the year-ago figure from the wrong row, usually another company's. The error has been in the code since the first version of this sheet. Re-run with only this corrected, the debt issuance slope moves as follows (t-value, published → corrected): alone +2.40 → +2.15; with the ten price signals +1.98 → +1.34; with the price signals and the other fundamentals +2.16 → +1.61, or +3.9% → +2.6% a year. These regressions already used index members only, so there is no separate members-only version. **Debt issuance no longer keeps a significant return next to the other signals, and the claim that it is the fundamental that adds most is withdrawn:** it still has the highest t-value of the six, but only just (t 1.6, against 1.4 for accruals). The other US slopes and the averages across markets move by at most 0.12 in t. The momentum result and the programme-wide result do not change.

### Which signals still matter once the others are in the model?

*Henrik Gjerning · Rude Investment Consulting · Project 10 sidebar: strategy factsheets · data to 31 August 2026*

> **What changed on 2 October 2026.** Two corrections, both to the universe of stocks, and every number below is re-run on them.
> (1) **US:** the universe is now the actual S&P 500 members at each month-end. Until now it was the 500 largest of every
> company that was *ever* in the index 2012–2026, which includes later winners before they joined.
> (2) **UK and EU:** the price panels now include the index members that stopped trading (UK coverage of members 71% → 92%,
> EU 81% → 89%); before, most of them had no prices. SCANDI stays as registered (OMXC25 + OMXS30 + OMXH25).
> Registered verdicts are unchanged; where a corrected number crosses a gate, the text says so.
> Comparison and method: `FACTSHEETS_RERUN_2026-10-02.md`.

> **US, 1999–2012 (pre-registered second period, run 2 October 2026).** The same rules on Sharadar's point-in-time S&P
> 500 with delisted stocks, 1999–2012, a period this factsheet was not built on. 12-1 momentum's multivariate slope: t
> -0.65 (pass mark t > 2): **fail**. Pre-registration, method and every result: `PREREG_US_1999_2012.md`.


> **What changed on 3 October 2026.** The European price panels (UK, EU, SCANDI, DK) included 275 stocks priced only from EODHD, the source
> used for members that stopped trading. They now pass the vendor-glitch filter first (fake weekend prints, one-day spikes
> that reverse, pence/pound flips, mis-printed last prices); three series are dropped (TIFS.L, WTAN.L, SCV-B.ST).
> Every number below is re-run. Registered verdicts are unchanged. Momentum, World multivariate slope: t 2.76 (was 2.79), now just below the programme-wide BH bar.
> Comparison: `planning/RECHECK_2026-10-03_EODHD_CLEAN.md`.

| Key facts | |
|---|---|
| Method | Fama-MacBeth: every month, next-month stock returns regressed on all signals at once; slopes averaged over time, Newey–West t (6 lags) |
| Signals | one representative per FS13 cluster (10 price signals) in all markets; plus the six US fundamental composites from FS13b in the US |
| Scaling | each signal is a signed percentile rank from −0.5 to +0.5 (high = the literature's good end), so a slope reads as the top-minus-bottom return the signal adds with the others held fixed |
| Universe | the point-in-time universes of FS01–FS13, eligible stocks only, Feb 2013 – Aug 2026; Denmark (about 19 stocks) is too small for a joint regression and gets univariate slopes only |
| Returns | raw next-month returns in local currency (World in USD), no costs; this measures information, not an implementable book |

> **In one paragraph.** Put all signals into one regression and **12-1 momentum is the only price signal that keeps a clear marginal return**: +10.6% a year top-minus-bottom on average across the five markets with a joint regression (t 2.6), positive in 5 of 5. Its close cousins, residual momentum and near 52-week high, look useful alone but add nothing once momentum is in: they are the same bet. Low beta and low volatility have negative raw slopes: they lower risk but do not raise the return, which is why FS13 needed beta-neutral, leveraged books to make them pay. In the US, no fundamental keeps a significant return next to all price signals and the other fundamentals: **debt issuance** comes closest (t 1.6), and **profit growth** adds nothing (t -0.3 jointly, -0.0 with the price signals only). Programme-wide, 2 of the FS13c slopes survive the Benjamini–Hochberg correction: Momentum 12-1 (EU, t +3.8); Low volatility (252d) (UK, t -3.0).

![Fama-MacBeth](../figures/fs13c_fmb.png)

## 1. Price signals, all markets

| Signal | Alone: average t | Together: average t | Together: marginal return / yr, market average (t) | Markets positive | Effective markets |
|---|---|---|---|---|---|
| Momentum 12-1 | +1.4 | +2.2 | +10.6% (t +2.6) | 5 / 5 | 1.7 |
| Low MAX (1 day) | +0.1 | +0.9 | +3.4% (t +1.5) | 5 / 5 | 2.3 |
| Small size | +0.4 | +0.3 | +0.7% (t +0.4) | 3 / 5 | 2.3 |
| Near 52-week high | +0.7 | +0.1 | +1.0% (t +0.4) | 3 / 5 | 1.9 |
| Low skewness | +0.8 | -0.0 | +0.3% (t +0.1) | 4 / 5 | 2.5 |
| Short-term reversal | +0.2 | -0.1 | -0.1% (t -0.0) | 2 / 5 | 1.9 |
| Residual momentum | +1.9 | -0.1 | -0.5% (t -0.2) | 2 / 5 | 2.0 |
| Same-month seasonality | +0.3 | -0.3 | -0.7% (t -0.4) | 2 / 5 | 2.1 |
| Low beta | -0.6 | -0.6 | -3.7% (t -0.8) | 1 / 5 | 1.4 |
| Low volatility (252d) | -0.6 | -0.7 | -3.1% (t -1.2) | 2 / 5 | 2.2 |


*Averages over the markets with a joint regression (US, EU, UK, SCANDI, World). Market average = the mean of the monthly slopes across those markets. Effective markets = n² / sum of the correlation matrix of the slope series.*

**Reading it.**

1. **Momentum is the price signal to keep.** Its average t rises from 1.4 alone to 2.2 together: once the other signals soak up the parts of past returns that do not pay (short-term reversal, the low-risk tilt), what remains of momentum pays more clearly.
2. **Momentum's cousins are redundant.** Residual momentum and the 52-week high each earn a positive slope alone and about zero together. In FS14 the momentum block needs one representative, not three.
3. **Low risk does not raise returns.** Beta and volatility have negative raw slopes in most markets. Their value is lower risk at similar return, which a beta-neutral or leveraged construction turns into return (FS10, FS13); a raw-return regression cannot see that.
4. **Seasonality, reversal, tail direction and size** are unreliable: signs flip between markets.

## 2. US fundamentals

| Composite | Alone: t | With the 10 price signals: t | With price signals and the other fundamentals: t | Marginal return / yr (joint) | Momentum t in the same regression |
|---|---|---|---|---|---|
| Debt issuance (fund.) | +2.1 | +1.3 | +1.6 | +2.6% | +1.9 |
| Profit growth (fund.) | +0.1 | -0.0 | -0.3 | -0.4% | +2.1 |
| Value (fund.) | -0.1 | -0.2 | -0.2 | -0.6% | +1.6 |
| Profitability (fund.) | +0.3 | +1.1 | +0.9 | +2.2% | +1.8 |
| Investment (fund.) | +0.1 | -0.2 | -1.0 | -1.5% | +2.0 |
| Accruals (fund.) | +1.0 | +1.3 | +1.4 | +2.5% | +2.1 |


**No fundamental adds a significant return next to the other signals.** Debt issuance has the highest t-value (1.6, +2.6% a year), only just ahead of accruals (1.4, +2.5% a year). **Profit growth** is weaker here than in FS13b: most of its linear information overlaps with momentum (firms whose earnings rise also see their prices rise), while its extremes (the top and bottom deciles FS13b trades) kept an edge as published. The two tests measure different things; FS14 will test profit growth as a decile book, where it worked as published. Value and investment stay negative; accruals and profitability are positive but weak.

## 3. What goes into the multifactor model (FS14)

- **Momentum block:** 12-1 momentum as the representative (residual momentum and the 52-week high as alternatives, never all three).
- **Low-risk block:** low beta, but only as a beta-neutral, financed book; it is a risk reducer, not a return source in raw terms.
- **US fundamentals:** debt issuance and profit growth were chosen for FS14 on the results published at the time. With the corrections, neither has significant support here or in FS13b with index members only.
- **Out:** seasonality, reversal, tail direction, size, and the redundant momentum cousins.

## 4. Caveats

- Raw returns, no costs, no borrow or financing: slopes show information, not what a book would earn (the factsheets' books do that).
- Linear in ranks: a signal that works only in the extremes (profit growth) is understated.
- Collinearity: value, investment and profit growth are strongly correlated in the US (FS13b), so their joint slopes are imprecise.
- Denmark is too small for a joint regression; its univariate slopes are in `results/fmb.json`.
- Multiple testing: the multivariate slopes add 66 trials to the factsheet ledger (`planning/FACTSHEET_TRIAL_LEDGER.md`), now 825 in all.

## 5. References

- Fama, E. F. & MacBeth, J. D. (1973). Risk, return, and equilibrium: empirical tests. *Journal of Political Economy* 81(3), 607–636.
- Newey, W. K. & West, K. D. (1987). A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. *Econometrica* 55(3), 703–708.
- Green, J., Hand, J. R. M. & Zhang, X. F. (2017). The characteristics that provide independent information about average U.S. monthly stock returns. *Review of Financial Studies* 30(12), 4389–4436.
- Lewellen, J. (2015). The cross-section of expected stock returns. *Critical Finance Review* 4(1), 1–44.
- Jensen, T. I., Kelly, B. & Pedersen, L. H. (2023). Is there a replication crisis in finance? *Journal of Finance* 78(5), 2465–2518.

## 6. Reproduce

`code/fmb.py` (regressions → `results/fmb.json`, slope series in `results/fmb.pkl`) → `code/build_fs13c.py`. The corrected results are in `results/fmb_corrected.json`; `results/fmb.json` keeps the registered ones.

# FACTSHEET FS18 · The portfolio I would actually run

> **Correction of 11 December 2026.** The two US fundamental books in the overlay (profit growth and debt issuance) were not restricted to the S&P 500 members of each month: they could also hold companies outside the index at that time. This is the error corrected on FS13b on 5 October 2026; FS18 was not re-run then. Re-run today on the same data, without and with members only: US profit growth book +6.9% → +1.2% a year (Sharpe 0.61 → 0.11); US debt issuance book +1.2% → +1.2%; US overlay at $50m +3.6% (t 2.67) → +2.4% (t 1.84); pooled overlay +1.62% (t 1.43) → +1.38% (t 1.23). **The verdict is unchanged (gate not passed), but the US overlay no longer clears t 2 and the profit growth book loses most of its return.** Numbers below are as published and should be read with this box: the US row of the market table (+3.4% a year, t 2.7), the US profit growth book (+6.5%) and the closing statement that fundamentals add something in the US stock by stock all rest on the uncorrected books. With members only, the stock-level evidence for US fundamentals is weak (FS13b, correction of 5 October 2026: no composite clears t 2). Method: `fs18_member_mask_check.py`, `results_usmask/fs18_member_mask_check_2026-12-11.md`; `fs18.py` applies the members-only mask from this date.


### Everything that survived the series, net of realistic costs, next to a plain market portfolio

*Henrik Gjerning · Rude Investment Consulting · Project 10 sidebar: strategy factsheets · February 2014 – 2026*

> **What changed on 2 October 2026.** Two corrections, both to the universe of stocks, and every number below is re-run on them.
> (1) **US:** the universe is now the actual S&P 500 members at each month-end. Until now it was the 500 largest of every
> company that was *ever* in the index 2012–2026, which includes later winners before they joined.
> (2) **UK and EU:** the price panels now include the index members that stopped trading (UK coverage of members 71% → 92%,
> EU 81% → 89%); before, most of them had no prices. SCANDI stays as registered (OMXC25 + OMXS30 + OMXH25).
> Registered verdicts are unchanged; where a corrected number crosses a gate, the text says so.
> Comparison and method: `FACTSHEETS_RERUN_2026-10-02.md`. **FS18 on the corrected universe: t 1.72 (published 1.85), still below the gate.**

> **US, 1999–2012 (pre-registered second period, run 2 October 2026).** The same rules on Sharadar's point-in-time S&P
> 500 with delisted stocks, 1999–2012, a period this factsheet was not built on. US overlay at $50m: -1.3% a year, t
> -0.72: **fail**, as in 2013–2026. Pre-registration, method and every result: `PREREG_US_1999_2012.md`.


> **What changed on 3 October 2026.** The European price panels (UK, EU, SCANDI, DK) included 275 stocks priced only from EODHD, the source
> used for members that stopped trading. They now pass the vendor-glitch filter first (fake weekend prints, one-day spikes
> that reverse, pence/pound flips, mis-printed last prices); three series are dropped (TIFS.L, WTAN.L, SCV-B.ST).
> Every number below is re-run. Registered verdicts are unchanged.
> Comparison: `planning/RECHECK_2026-10-03_EODHD_CLEAN.md`.

| Key facts | |
|---|---|
| Pre-registration | `planning/PREREG_FS18.md`, saved to the Factsheets folder before any FS18 number was computed; no deviations |
| Portfolio | 100% size-weighted market (long-only) + an overlay scaled to 5% annual volatility |
| Overlay books | low beta and 12-1 momentum (all markets); plus profit growth and debt issuance composites (US only, FS13b); all beta-neutral with the turnover buffer |
| Costs | FS16 model: liquidity-dependent spread + square-root impact (Y = 0.7) at **$50m per book**, plus size-tiered borrow and financing; sensitivity at $250m |
| Weights | inverse 36-month volatility per book (equal weights before 36 months); overlay scaled by its trailing 12-month volatility, cap 3× |
| First month | February 2014: the 12-month volatility estimate needs a year of overlay history |
| Primary test | mean monthly overlay return pooled over US, EU, UK, Denmark and SCANDI: Newey–West t > 2 and positive in 2013–19 and 2020–26 |

> **In one paragraph.** **Not passed, narrowly.** Pooled over the five markets the overlay adds **+1.6% a year (t 1.57)**, positive in both halves (+2.8% in 2014–19, +0.6% in 2020–26) but short of the pre-registered t > 2. Market by market the picture splits cleanly. In the **US, EU, UK and World** the overlay has a Sharpe ratio near 0.5–0.6, is uncorrelated with the market and lifts the portfolio's Sharpe ratio by 0.15–0.21 at $50m per book. In **Denmark and SCANDI** it adds nothing, as FS13 and FS16 predicted. At **$250m per book** the gain shrinks sharply outside the US and turns negative in the UK, Denmark and SCANDI (pooled -0.4%, t -0.4). The honest verdict: a small, cheap-to-run overlay in large, liquid markets is worth having; it is not a strategy that scales, and it is not a reason to trade the Nordics.

![Market vs market + overlay](../figures/fs18_portfolio.png)

## 1. Market by market

| Market | Books | Overlay return (t) | Overlay Sharpe | Correlation with market | Market Sharpe | Market + overlay Sharpe | Gain at $50m | Gain at $250m |
|---|---|---|---|---|---|---|---|---|
| US | low beta, 12-1 momentum, profit growth, debt issuance | +3.4% (t +2.7) | 0.61 | -0.13 | 0.87 | 1.08 | +0.21 | +0.19 |
| EU | low beta, 12-1 momentum | +4.1% (t +2.3) | 0.65 | -0.09 | 0.61 | 0.85 | +0.24 | +0.07 |
| UK | low beta, 12-1 momentum | -0.5% (t -0.3) | -0.08 | +0.03 | 0.50 | 0.42 | -0.08 | -0.36 |
| Denmark | low beta, 12-1 momentum | +0.6% (t +0.4) | 0.11 | +0.00 | 0.46 | 0.47 | +0.01 | -0.10 |
| SCANDI | low beta, 12-1 momentum | +0.4% (t +0.3) | 0.08 | +0.03 | 0.68 | 0.65 | -0.03 | -0.11 |
| World | low beta, 12-1 momentum | +2.5% (t +1.7) | 0.42 | +0.04 | 0.58 | 0.69 | +0.10 | -0.02 |


*Sharpe ratios of excess returns over the US T-bill rate (French data); market in USD for World, local currency elsewhere; overlay returns are self-financing and net of every cost in the model. Gain = Sharpe of market + overlay minus Sharpe of the market alone.*

## 2. Drawdowns and sizing

| Market | Market max drawdown | Market + overlay max drawdown | Overlay max drawdown | Average overlay scale |
|---|---|---|---|---|
| US | -24% | -21% | -8% | 0.72 |
| EU | -25% | -30% | -13% | 0.49 |
| UK | -28% | -33% | -23% | 0.44 |
| Denmark | -40% | -41% | -24% | 0.52 |
| SCANDI | -26% | -28% | -20% | 0.63 |
| World | -28% | -30% | -10% | 0.50 |


The overlay reduces the worst drawdown only in the US (by about 3 points); elsewhere it leaves it unchanged or slightly deeper. Its value is return per unit of risk, not protection. The average scale well below 1 means the raw book mix ran above 5% volatility; at 5% target volatility the overlay is small next to a market leg with 15–20% volatility.

## 3. The books inside the overlay ($50m per book)

| Market | Book | Net return a year | Sharpe | Monthly turnover | Weight, last month |
|---|---|---|---|---|---|
| US | low beta | +5.2% | 0.20 | 15% | 0.12 |
| US | 12-1 momentum | +1.5% | 0.10 | 28% | 0.24 |
| US | profit growth | +6.5% | 0.59 | 28% | 0.28 |
| US | debt issuance | +1.2% | 0.15 | 14% | 0.36 |
| EU | low beta | +5.4% | 0.28 | 17% | 0.37 |
| EU | 12-1 momentum | +3.8% | 0.27 | 28% | 0.63 |
| UK | low beta | +0.1% | 0.00 | 21% | 0.40 |
| UK | 12-1 momentum | -6.0% | -0.36 | 28% | 0.60 |
| Denmark | low beta | +2.1% | 0.14 | 13% | 0.48 |
| Denmark | 12-1 momentum | -0.2% | -0.01 | 27% | 0.52 |
| SCANDI | low beta | +1.3% | 0.09 | 11% | 0.52 |
| SCANDI | 12-1 momentum | -0.3% | -0.02 | 24% | 0.48 |
| World | low beta | +3.6% | 0.17 | 18% | 0.32 |
| World | 12-1 momentum | +3.5% | 0.28 | 27% | 0.68 |


## 4. What the whole series leaves standing

| Question | Answer | Where |
|---|---|---|
| Do the famous trading rules work as sold? | Mostly not after costs, borrow and multiple testing | FS01–FS12, FS00 |
| Which price signals survive across markets? | Low beta (beta-neutral) and 12-1 momentum are the most consistent; none survives the correction on its own | FS13, FS13c |
| Do fundamentals add anything? | Yes: profit growth and issuance, in the US stock by stock and outside the US at factor level | FS13b, FS17 |
| Does a clever multifactor selection rule beat equal weights? | No, in 2013–26 or in 1999–2013 | FS14, FS15 |
| Does the shortlist hold up before 2013? | Yes, out of sample (Sharpe 0.8, 1999–2013) | FS15 |
| How big can it get? | US about $1bn; Europe and the UK tens of millions; the Nordics never | FS16 |
| Does it improve a market portfolio? | A little, in large markets, at small size; not significantly when pooled | FS18 |

## 5. Caveats

- Not out of sample for the US fundamental legs, which were chosen from 2013–26 results (FS13b). FS15 is the out-of-sample evidence for the price legs.
- Cost model parameters (spread law, Y = 0.7) are literature values, not calibrated to our own fills.
- The overlay is scaled on its own trailing volatility; a sharp volatility regime change can leave it over- or under-sized for months.
- Market portfolios are our point-in-time universes, not investable indices; no fees are charged on the market leg.
- FS18 adds 14 trials to the ledger (now 825).

## 6. References

- Frazzini, A. & Pedersen, L. H. (2014). Betting against beta. *Journal of Financial Economics* 111(1), 1–25.
- Jegadeesh, N. & Titman, S. (1993). Returns to buying winners and selling losers. *Journal of Finance* 48(1), 65–91.
- Moreira, A. & Muir, T. (2017). Volatility-managed portfolios. *Journal of Finance* 72(4), 1611–1644.
- Frazzini, A., Israel, R. & Moskowitz, T. J. (2018). Trading costs. SSRN working paper 3229719.
- DeMiguel, V., Garlappi, L. & Uppal, R. (2009). Optimal versus naive diversification. *Review of Financial Studies* 22(5), 1915–1953.

## 7. Reproduce

`planning/PREREG_FS18.md` → `code/fs18.py` (→ `results/fs18.json`) → `code/build_fs18.py`. Reuses `impact.py` (FS16) and `fundamentals.py` (FS13b).

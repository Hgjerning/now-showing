# FACTSHEET FS16 · Costs that grow with size

### How much money can these strategies hold before trading costs eat them?

*Henrik Gjerning · Rude Investment Consulting · Project 10 sidebar: strategy factsheets · data to 31 August 2026*

> **What changed on 2 October 2026.** Two corrections, both to the universe of stocks, and every number below is re-run on them.
> (1) **US:** the universe is now the actual S&P 500 members at each month-end. Until now it was the 500 largest of every
> company that was *ever* in the index 2012–2026, which includes later winners before they joined.
> (2) **UK and EU:** the price panels now include the index members that stopped trading (UK coverage of members 71% → 92%,
> EU 81% → 89%); before, most of them had no prices. SCANDI stays as registered (OMXC25 + OMXS30 + OMXH25).
> Registered verdicts are unchanged; where a corrected number crosses a gate, the text says so.
> Comparison and method: `FACTSHEETS_RERUN_2026-10-02.md`.

> **What changed on 3 October 2026.** The European price panels (UK, EU, SCANDI, DK) included 275 stocks priced only from EODHD, the source
> used for members that stopped trading. They now pass the vendor-glitch filter first (fake weekend prints, one-day spikes
> that reverse, pence/pound flips, mis-printed last prices); three series are dropped (TIFS.L, WTAN.L, SCV-B.ST).
> Every number below is re-run. Registered verdicts are unchanged.
> Comparison: `planning/RECHECK_2026-10-03_EODHD_CLEAN.md`.

| Key facts | |
|---|---|
| Rules | `planning/PREREG_FS16.md`, written in the build environment before the run (10:13) and copied to the Factsheets folder right after it (the run finished 10:16); no changes |
| Cost per trade | half-spread 5 bp × (ADV / $50m)^−0.3, 2–50 bp, plus square-root impact 0.7 × daily volatility × √(trade / ADV); sensitivity 1.0 |
| ADV | 63-day average traded value in USD per stock (US: price × volume where the Project1 cache has it; otherwise market cap × the size-quintile median ratio) |
| Sizes | $1m, $10m, $100m, $1bn, $10bn of capital per book |
| Books | the shortlist (low beta + 12-1 momentum, beta-neutral) and four raw long/short books, six markets, 2013–2026; borrow fees and financing as before |
| Replaces | the flat 10 bp per side used in FS01–FS15 |

> **In one paragraph.** Capacity is the binding constraint for these books, far more than the flat-cost results suggested. The shortlist keeps a positive Sharpe ratio up to about **$1.0bn in the US** and **$26m across World**, but only **$18m in the EU, $3m in the UK and $16m in Denmark**, and nothing in Scandinavia. The UK and EU books look best at small size because their low-beta legs sit in thinly traded stocks, which is also why they fill up first. The fast signals are uninvestable: short-term reversal has a Sharpe ratio of -2.33 to -0.29 already at $10m. Two exploratory fixes help: a turnover buffer (hold a stock until it leaves the top 30%) halves turnover and raises the size at which the Sharpe ratio halves 1–17 times with little loss at small size; a liquidity screen raises capacity in the EU and World but removes most of the UK result.

![Capacity](../figures/fs16_capacity.png)

## 1. The shortlist, as pre-registered

| Market | $1m | $10m | $100m | $1bn | $10bn | Sharpe halves at | Net return reaches zero at |
|---|---|---|---|---|---|---|---|
| US | +0.26 | +0.24 | +0.18 | +0.01 | -0.53 | $207m | $1.0bn |
| EU | +0.59 | +0.26 | -0.74 | -2.30 | -2.93 | $8m | $18m |
| UK | +0.44 | -0.51 | -1.37 | -1.61 | -1.67 | $2m | $3m |
| DK | +0.23 | +0.09 | -0.35 | -1.66 | -4.13 | $7m | $16m |
| SCANDI | +0.17 | +0.03 | -0.41 | -1.75 | -4.69 | $4m | $12m |
| World | +0.42 | +0.24 | -0.34 | -1.66 | -2.53 | $11m | $26m |


*Sharpe ratio, net of spread, impact (Y = 0.7), borrow fees and financing, 2013–2026. Capital per book; the combined shortlist puts half in each leg.*

## 2. Every book, every market

| Book | Market | Flat 10 bp | $1m | $100m | $1bn | $100m, Y = 1.0 | Spread cost / yr | All-in cost / yr at $100m | Monthly turnover | Net return reaches zero at |
|---|---|---|---|---|---|---|---|---|---|---|
| low beta (beta-neutral) | US | +0.19 | +0.21 | +0.17 | +0.08 | +0.15 | 0.3% | 1.8% | 0.41 | $1.8bn |
|  | EU | +0.46 | +0.36 | -0.52 | -1.60 | -0.85 | 1.0% | 31.2% | 0.46 | $16m |
|  | UK | +0.86 | +0.38 | -0.96 | -1.13 | -1.04 | 1.5% | 122.1% | 0.52 | $3m |
|  | DK | +0.08 | +0.06 | -0.22 | -0.87 | -0.36 | 0.3% | 5.6% | 0.20 | $7m |
|  | SCANDI | +0.25 | +0.23 | -0.04 | -0.70 | -0.17 | 0.4% | 5.8% | 0.28 | $64m |
|  | World | +0.30 | +0.25 | -0.28 | -1.19 | -0.52 | 0.8% | 18.6% | 0.48 | $20m |
| 12-1 momentum (beta-neutral) | US | +0.15 | +0.19 | +0.10 | -0.14 | +0.05 | 0.5% | 2.3% | 0.57 | $262m |
|  | EU | +0.70 | +0.59 | -0.55 | -1.57 | -0.92 | 1.0% | 22.9% | 0.57 | $22m |
|  | UK | +0.67 | +0.31 | -1.55 | -2.07 | -1.79 | 1.3% | 61.9% | 0.55 | $3m |
|  | DK | +0.33 | +0.28 | -0.30 | -1.63 | -0.58 | 0.7% | 11.1% | 0.41 | $21m |
|  | SCANDI | +0.03 | -0.01 | -0.65 | -2.10 | -0.95 | 0.8% | 10.5% | 0.54 | — |
|  | World | +0.52 | +0.48 | -0.22 | -1.54 | -0.53 | 0.8% | 12.2% | 0.56 | $38m |
| 12-1 momentum (L/S) | US | +0.08 | +0.11 | +0.02 | -0.17 | -0.02 | 0.5% | 2.5% | 0.55 | $132m |
|  | EU | +0.52 | +0.41 | -0.59 | -1.61 | -0.94 | 1.0% | 24.7% | 0.54 | $16m |
|  | UK | +0.36 | +0.07 | -1.44 | -1.90 | -1.65 | 1.3% | 66.2% | 0.53 | $1m |
|  | DK | +0.34 | +0.30 | -0.23 | -1.41 | -0.47 | 0.6% | 10.8% | 0.36 | $27m |
|  | SCANDI | -0.09 | -0.12 | -0.68 | -1.96 | -0.94 | 0.8% | 10.1% | 0.48 | — |
|  | World | +0.31 | +0.27 | -0.32 | -1.47 | -0.58 | 0.8% | 13.6% | 0.54 | $20m |
| low volatility (L/S) | US | -0.34 | -0.33 | -0.35 | -0.41 | -0.36 | 0.2% | 0.9% | 0.19 | — |
|  | EU | +0.06 | +0.04 | -0.19 | -0.70 | -0.30 | 0.3% | 5.6% | 0.20 | $6m |
|  | UK | -0.26 | -0.33 | -0.78 | -1.21 | -0.92 | 0.5% | 14.1% | 0.17 | — |
|  | DK | -0.06 | -0.08 | -0.31 | -0.85 | -0.42 | 0.3% | 5.0% | 0.17 | — |
|  | SCANDI | -0.22 | -0.23 | -0.41 | -0.82 | -0.49 | 0.3% | 3.7% | 0.18 | — |
|  | World | -0.29 | -0.29 | -0.43 | -0.72 | -0.49 | 0.3% | 3.5% | 0.19 | — |
| short-term reversal (L/S) | US | -0.31 | -0.21 | -0.56 | -1.42 | -0.73 | 1.4% | 8.8% | 1.74 | — |
|  | EU | -0.88 | -1.22 | -3.80 | -5.04 | -4.35 | 3.0% | 67.9% | 1.71 | — |
|  | UK | -0.29 | -1.37 | -2.64 | -2.66 | -2.66 | 4.1% | 225.0% | 1.70 | — |
|  | DK | -0.42 | -0.63 | -3.09 | -7.37 | -4.15 | 2.1% | 44.7% | 1.34 | — |
|  | SCANDI | +0.05 | -0.12 | -2.45 | -6.96 | -3.50 | 2.5% | 37.7% | 1.59 | — |
|  | World | -0.52 | -0.70 | -2.66 | -3.97 | -3.20 | 2.6% | 45.2% | 1.73 | — |
| low MAX (L/S) | US | -0.58 | -0.47 | -0.73 | -1.36 | -0.86 | 1.2% | 6.4% | 1.50 | — |
|  | EU | +0.15 | -0.10 | -2.30 | -3.76 | -2.88 | 2.6% | 50.3% | 1.48 | — |
|  | UK | -0.28 | -1.29 | -2.73 | -2.78 | -2.76 | 3.7% | 170.4% | 1.38 | — |
|  | DK | -0.23 | -0.38 | -2.16 | -5.51 | -2.93 | 1.7% | 34.9% | 1.11 | — |
|  | SCANDI | -0.19 | -0.30 | -2.12 | -6.00 | -2.96 | 2.1% | 29.1% | 1.39 | — |
|  | World | -0.44 | -0.59 | -2.29 | -3.67 | -2.79 | 2.4% | 36.9% | 1.48 | — |


**Reading it.**

1. **At $1m the model is close to the flat 10 bp in large-cap markets and harsher in small ones**: the spread alone costs more than 10 bp per side in the UK, EU and Scandinavian small caps.
2. **Impact grows with the square root of size**, so costs rise about three times for every tenfold increase in capital, and far faster in markets where the traded stocks are thin.
3. **Slow signals scale; fast ones do not.** Low volatility and low beta change little from month to month; reversal and low MAX replace most of the book every month and collapse even at $10m.
4. **Beta-neutral books pay twice**: their low-beta leg is levered up (about 2× in most markets), so its trades are twice as large as the capital suggests.

## 3. Exploratory fix 1 · A turnover buffer (not pre-registered)

| Market | Monthly turnover (was about 0.5) | $1m | $10m | $100m | $1bn | Sharpe halves at | Net return reaches zero at |
|---|---|---|---|---|---|---|---|
| US | 0.22 | +0.23 | +0.22 | +0.20 | +0.12 | $1.0bn | $3.0bn |
| EU | 0.23 | +0.62 | +0.54 | +0.28 | -0.49 | $79m | $233m |
| UK | 0.24 | +0.91 | +0.73 | +0.14 | -0.86 | $29m | $138m |
| DK | 0.20 | +0.27 | +0.19 | -0.05 | -0.77 | $17m | $62m |
| SCANDI | 0.18 | +0.07 | +0.01 | -0.16 | -0.68 | $4m | $12m |
| World | 0.23 | +0.49 | +0.45 | +0.34 | -0.00 | $193m | $978m |


*The FS03–FS12 fix ladder's buffer: a stock enters in the top decile (quintile, tercile) and is sold only when it leaves the top 30%.*

## 4. Exploratory fix 2 · A liquidity screen (not pre-registered)

| Market | Stocks left (median) | $1m | $10m | $100m | $1bn | Sharpe halves at | Net return reaches zero at |
|---|---|---|---|---|---|---|---|
| US | 652 | +0.27 | +0.26 | +0.20 | +0.01 | $208m | $1.0bn |
| EU | 298 | +0.45 | +0.37 | +0.12 | -0.67 | $38m | $141m |
| UK | 149 | +0.24 | +0.10 | -0.37 | -1.83 | $7m | $16m |
| DK | 24 | +0.25 | +0.11 | -0.33 | -1.60 | $8m | $18m |
| SCANDI | 79 | +0.00 | -0.12 | -0.52 | -1.75 | $1m | $1m |
| World | 1095 | +0.36 | +0.33 | +0.24 | -0.06 | $155m | $627m |


*Stocks with less than $5m average daily traded value removed before sorting.*

## 5. What it means

1. **The factsheet results are small-fund results.** Outside the US and World, the shortlist's edge disappears somewhere between $10m and $100m per book with monthly rebalancing.
2. **A buffer is the cheapest capacity there is**: it keeps most of the small-size Sharpe ratio and multiplies capacity.
3. **The UK low-beta premium lives in thin stocks.** Screened for liquidity, it largely goes away: a warning for anyone reading FS10's UK result as investable at scale.
4. **For the multifactor model**, cost-aware construction (buffers, trading towards targets over several days, liquidity-weighted positions) matters more than the choice of signals.

## 6. Caveats

- One cost model with textbook parameters; real costs depend on execution skill, venue and timing. Y = 1.0 is shown as the harsher case.
- US volume data are missing for about a third of the stocks ever in the US universe (mostly delisted names); their ADV comes from market cap, a proxy.
- Trades are costed as if done in one day; spreading large trades over several days lowers impact but adds tracking error.
- The exploratory sections were decided after seeing the pre-registered results and are not tests.

## 7. References

- Almgren, R., Thum, C., Hauptmann, E. & Li, H. (2005). Direct estimation of equity market impact. *Risk* 18(7), 58–62.
- Frazzini, A., Israel, R. & Moskowitz, T. J. (2018). Trading costs. Working paper, AQR Capital Management.
- Novy-Marx, R. & Velikov, M. (2016). A taxonomy of anomalies and their trading costs. *Review of Financial Studies* 29(1), 104–147.
- Korajczyk, R. A. & Sadka, R. (2004). Are momentum profits robust to trading costs? *Journal of Finance* 59(3), 1039–1082.
- Bouchaud, J.-P., Bonart, J., Donier, J. & Gould, M. (2018). *Trades, Quotes and Prices*. Cambridge University Press.

## 8. Reproduce

`planning/PREREG_FS16.md` → `code/impact.py` (`run`, and the exploratory `run_buffer`, `run_liquid`) → `code/build_fs16.py`. US volume from the Project1 price cache (`_data_private/pit/US_tradedvalue.parquet`, private).

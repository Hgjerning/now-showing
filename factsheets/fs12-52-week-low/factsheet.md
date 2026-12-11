# FACTSHEET FS12 · Buy at the 52-week low

### Should you buy stocks at their yearly low?

*Henrik Gjerning · Rude Investment Consulting · Project 10 sidebar: strategy factsheets · data to 31 August 2026*

> **What changed on 2 October 2026.** Two corrections, both to the universe of stocks, and every number below is re-run on them.
> (1) **US:** the universe is now the actual S&P 500 members at each month-end. Until now it was the 500 largest of every
> company that was *ever* in the index 2012–2026, which includes later winners before they joined.
> (2) **UK and EU:** the price panels now include the index members that stopped trading (UK coverage of members 71% → 92%,
> EU 81% → 89%); before, most of them had no prices. SCANDI stays as registered (OMXC25 + OMXS30 + OMXH25).
> Registered verdicts are unchanged; where a corrected number crosses a gate, the text says so.
> Comparison and method: `FACTSHEETS_RERUN_2026-10-02.md`.

> **US, 1999–2012 (pre-registered second period, run 2 October 2026).** The same rules on Sharadar's point-in-time S&P
> 500 with delisted stocks, 1999–2012, a period this factsheet was not built on. L/S net: t -0.27 (2013–2026: -3.07),
> same sign, weaker. Long-only alpha vs the equal-weight universe: +1.1% a year, t +0.43 (2013–2026: -2.94), reversed.
> The 2013–2026 US losses did not repeat; they read as specific to that period. Registered verdicts are unchanged.
> Pre-registration, method and every result: `PREREG_US_1999_2012.md`.


> **What changed on 3 October 2026.** The European price panels (UK, EU, SCANDI, DK) included 275 stocks priced only from EODHD, the source
> used for members that stopped trading. They now pass the vendor-glitch filter first (fake weekend prints, one-day spikes
> that reverse, pence/pound flips, mis-printed last prices); three series are dropped (TIFS.L, WTAN.L, SCV-B.ST).
> Every number below is re-run. Registered verdicts are unchanged.
> Comparison: `planning/RECHECK_2026-10-03_EODHD_CLEAN.md`.

<div class="kf" markdown="0">
<div><b>Strategy</b>Contrarian / bottom-fishing</div>
<div><b>Origin</b>Market folklore (bottom-fishing); tested against George & Hwang (2004)</div>
<div><b>Family</b>Reversal & bottom-fishing</div>
<div><b>Universes</b>US · EU · UK · DK · SCANDI · World (point-in-time)</div>
<div><b>Backtest</b>Feb 2013 – Aug 2026, monthly, net of costs</div>
<div><b>Books</b>Long/short and long-only (stocks closest to their 52-week low)</div>
<div><b>Rebalance</b>Monthly</div>
<div><b>Status</b>Registered gate |t| &gt; 2.87 over 12 cells; every cell in the programme trial ledger</div>
</div>

> **The claim.** Folklore says stocks at their yearly low are bargains: 'buy low'. The academic evidence points the other way: stocks near their lows tend to keep underperforming (George & Hwang 2004), and in the series A14 Free Fallin' found knives rebound only in market-wide crashes. **What we find, 2013–2026, point-in-time universes, after costs:** the long/short earned -16.1% to -6.3% a year and was positive in none of the six; no universe passes the 2.87 gate (significantly negative in US, EU, World). The long-only book (stocks closest to their 52-week low) had a higher Sharpe than the equal-weight universe in none of the six, with alphas of -11.0% to -2.5%, none past the gate. **What goes wrong (§9):** no single dominant drag. None of the pre-declared fixes passes the gate in both windows. **Classification (appendix C):** Reversal & bottom-fishing; its returns sit closest to the momentum cluster of the signal library. **360° view (appendix D):** nearest neighbours Momentum 12-1, Residual momentum; after those neighbours and the market, nothing is left (alpha |t| < 2 everywhere): the signal is redundant.

*Layout revised 2 October 2026 (verdict and scorecard, Sharpe anatomy, fit with the other strategies; detail moved to the appendix). No number changed.*

## 1. Verdict and scorecard

> **Verdict.** Of the 12 registered cells (two books × six universes), **0 pass** the |t| > 2.87 gate and **6 are significantly negative** (L/S US, L/S EU, L/S World, long-only US, long-only EU, long-only World). Programme-wide (825 trials, |t| > 4.01): long-only alpha vs EW, EU t -5.65; long-only alpha vs EW, World t -4.37. US 1999–2012, a period the factsheet was not built on: L/S t -0.27, long-only alpha t +0.43.

| Universe | L/S t | L/S Sharpe | Long-only alpha t | Long-only Sharpe vs equal-weight | Long-only max DD |
|---|---|---|---|---|---|
| US | -3.07 ✖ (neg.) | -0.62 | -2.94 ✖ (neg.) | 0.47 vs 0.85 | -34% |
| EU | -3.88 ✖ (neg.) | -1.05 | -5.65 ✖ (neg.) | 0.03 vs 0.74 | -41% |
| UK | -2.66 | -0.63 | -1.56 | 0.42 vs 0.67 | -35% |
| DK | -1.96 | -0.51 | -1.22 | 0.60 vs 0.83 | -31% |
| SCANDI | -1.75 | -0.44 | -2.35 | 0.51 vs 0.89 | -29% |
| World | -3.39 ✖ (neg.) | -0.79 | -4.37 ✖ (neg.) | 0.31 vs 0.70 | -36% |
| US 1999–2012 | -0.27 | -0.06 | +0.43 | 0.46 vs 0.49 | – |
*✔ passes the 2.87 gate (Bonferroni over 12 cells); ✖ significantly negative. 2013–2026 unless stated.*

## 2. Headline performance

| Universe | Names / groups | L/S return / yr | L/S t | L/S CAPM alpha (t) | L/S beta | Long-only CAGR | Long-only Sharpe | Long-only max DD | EW CAGR | EW Sharpe | Size-weighted CAGR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| US | 502 / 10 | -10.8% | -3.07 | -12.4% (-3.9) | 0.13 | +7.5% | 0.47 | -34% | +12.6% | 0.85 | +14.9% |
| EU | 272 / 10 | -16.1% | -3.88 | -17.4% (-4.0) | 0.12 | -0.9% | 0.03 | -41% | +10.1% | 0.74 | +10.2% |
| UK | 329 / 10 | -10.1% | -2.66 | -12.9% (-3.6) | 0.30 | +6.3% | 0.42 | -35% | +8.8% | 0.67 | +7.9% |
| DK | 20 / 3 | -7.9% | -1.96 | -9.0% (-2.2) | 0.09 | +9.7% | 0.60 | -31% | +12.0% | 0.83 | +10.2% |
| SCANDI | 72 / 5 | -6.3% | -1.75 | -7.6% (-2.1) | 0.10 | +7.5% | 0.51 | -29% | +12.2% | 0.89 | +11.0% |
| World | 1098 / 10 | -11.1% | -3.39 | -13.2% (-4.4) | 0.19 | +4.3% | 0.31 | -36% | +10.4% | 0.70 | +10.4% |

*Monthly, local currency (World in USD). L/S = equal-weighted stocks closest to their 52-week low minus stocks furthest above it, net of 10 bp per side on turnover, a size-tiered borrow fee on the short leg and, where the book is net long cash, financing at the USD risk-free rate + 0.5%. Newey-West t (6 lags). CAPM vs the equal-weight universe. Size-weighted universe = market-cap weights in the US, traded-value weights elsewhere (a proxy for the index).*

![Growth](../figures/xs_FS12_growth.png)

**Read with care.** A long/short book with a negative beta shows a large CAPM alpha in a rising market. The factor-model alpha in section 7, after momentum, value and the other themes, is the better guide: here the L/S CAPM alpha ranges -17.4% to -7.6% and the factor alpha -9.8% to +1.2%.

## 3. Where the Sharpe comes from

Sharpe = annual return ÷ annual volatility. The return splits into the part the market explains (beta × market return) and the rest (alpha, net of costs); the volatility into the market's share and the strategy's own. The last column is the Sharpe the book would have with its market exposure hedged out (before hedging costs).

| Universe | Book | Return / yr | = market part | + alpha | Costs / yr (inside the return) | Volatility | of which market | Sharpe | Sharpe, market hedged |
|---|---|---|---|---|---|---|---|---|---|
| US | L/S | -10.8% | +1.7% | -12.4% | -2.4% | 17.3% | 2.0% | -0.62 | -0.72 |
| US | Long-only | +9.2% | +14.9% | -5.7% | – | 19.4% | 17.6% | 0.47 | -0.70 |
| EU | L/S | -14.7% | +1.1% | -15.8% | -2.5% | 15.3% | 1.4% | -0.96 | -1.04 |
| EU | Long-only | +1.8% | +11.5% | -9.7% | – | 17.3% | 15.4% | 0.11 | -1.25 |
| UK | L/S | -10.4% | +2.9% | -13.2% | -2.4% | 16.2% | 4.2% | -0.64 | -0.84 |
| UK | Long-only | +8.3% | +11.3% | -3.0% | – | 18.9% | 16.7% | 0.44 | -0.35 |
| DK | L/S | -7.9% | +1.1% | -9.0% | -1.6% | 15.5% | 1.3% | -0.51 | -0.58 |
| DK | Long-only | +10.9% | +13.4% | -2.5% | – | 18.2% | 16.2% | 0.60 | -0.30 |
| SCANDI | L/S | -5.8% | +1.5% | -7.3% | -2.2% | 14.1% | 1.7% | -0.41 | -0.52 |
| SCANDI | Long-only | +8.7% | +13.5% | -4.8% | – | 17.0% | 15.2% | 0.51 | -0.63 |
| World | L/S | -11.0% | +2.0% | -13.0% | -2.5% | 14.2% | 2.9% | -0.78 | -0.94 |
| World | Long-only | +6.5% | +13.0% | -6.5% | – | 19.7% | 18.4% | 0.33 | -0.94 |
*Monthly, 2013–2026, market = equal-weight universe. Interactive version: the Strategy Cockpit.*

![Growth, drawdown and rolling Sharpe](../figures/xs_FS12_panel.png)

## 4. How it fits next to the market and the other strategies

A long/short book improves a market portfolio when its own Sharpe beats the hurdle: its correlation with the market × the market's Sharpe. A negative correlation makes the hurdle negative, so even a book with a small positive Sharpe diversifies; the size of the gain still depends on that Sharpe.

| Universe | Corr. with market | Avg corr. with the other strategies | Most similar strategy | Market Sharpe | Hurdle Sharpe | This L/S Sharpe | Verdict | L/S in the worst 10% of market months | Market in those months |
|---|---|---|---|---|---|---|---|---|---|
| US | +0.11 | -0.07 | Momentum (-0.66) | 0.85 | +0.10 | -0.62 | dilutes | -0.6% | -7.3% |
| EU | +0.09 | -0.09 | Momentum (-0.57) | 0.75 | +0.07 | -0.96 | dilutes | -1.8% | -6.5% |
| UK | +0.26 | -0.21 | Momentum (-0.59) | 0.68 | +0.18 | -0.64 | dilutes | -2.2% | -6.6% |
| DK | +0.08 | -0.05 | Momentum (-0.64) | 0.83 | +0.07 | -0.51 | dilutes | -1.7% | -7.2% |
| SCANDI | +0.12 | -0.09 | Momentum (-0.55) | 0.89 | +0.11 | -0.41 | dilutes | -1.5% | -6.9% |
| World | +0.20 | -0.10 | Momentum (-0.63) | 0.71 | +0.14 | -0.78 | dilutes | -1.1% | -7.5% |
*Long/short (net), monthly, 2013–2026; market = equal-weight universe; other strategies = the long/short books of FS01–FS12. The Strategy Cockpit lets you build books of several strategies.*

## 5. Strategy description

Folklore says stocks at their yearly low are bargains: 'buy low'. The academic evidence points the other way: stocks near their lows tend to keep underperforming (George & Hwang 2004), and in the series A14 Free Fallin' found knives rebound only in market-wide crashes.

**Why it might work.** Folklore: mean reversion and value. Evidence: momentum and anchoring (George & Hwang 2004) predict continued weakness; losers carry high beta and volatility.

| Rule | Original (Market folklore (bottom-fishing); tested against George & Hwang (2004)) | This factsheet |
|---|---|---|
| Signal | Folklore: buy at or near the 52-week low | Total-return price / 252-day low; lowest = at the low |
| Portfolio | No standard rule | Extreme quantile L/S (at the low minus far above), one month |
| Weighting | — | Equal weighted |

## 6. Method: data, signal and portfolio

### Data load

| Universe | Prices | Membership | Names eligible (median) | Currency |
|---|---|---|---|---|
| US | Sharadar SEP `closeadj` (total return), 805 tickers incl. delisted | **Point-in-time**: the S&P 500 members at each month-end (Sharadar add/remove history; corrected 2 Oct 2026) | ~503 | USD |
| EU | Project1 yfinance cache, Adj Close (TR) | **Point-in-time**: union of 11 national blue-chip indices (CAC 40, DAX, AEX, IBEX 35, FTSE MIB, OMXS30, OMXC25, OMXH25, BEL 20, PSI-20, WIG20), quarterly Wikipedia snapshots 2012–2026; 83% of member-quarters priced | ~238 | local (EUR, SEK, DKK, PLN) |
| UK | Project1 cache, Close + pence dividends (Yahoo under-adjusts LSE ~100×) | **Point-in-time**: FTSE 100 + FTSE 250, quarterly snapshots; 75% priced | ~242 | GBP |
| DK | Project1 cache, Adj Close | **Point-in-time**: OMX Copenhagen 25, quarterly snapshots; 91% priced | ~19 | DKK |
| SCANDI | Project1 cache, Adj Close | **Point-in-time**: OMXC25 + OMXS30 + OMXH25 (Oslo has no snapshot history); 88% priced | ~62 | local (DKK, SEK, EUR) |
| World | US Sharadar + UK + EU above | **Point-in-time** union of the three; local-currency returns summed, not converted | ~963 | mixed |

*Membership comes from Project2's cache of dated Wikipedia index pages (the same parsing as `run_wiki_pit.py` / `run_eu_pit.py`), with a short list of verified ticker renames (e.g. NZYM-B → NSIS-B, WDH → DEMANT, DAI → MBG). A name is eligible from the day after the snapshot that lists it, once it has 60 days of prices. Member-quarters without a price are mostly delisted names that Yahoo no longer serves, so some survivorship remains; see §13.*


### Signal creation

LO52<sub>i,t</sub> = P<sub>i,t</sub> / min(P<sub>i,t−251..t</sub>); the long leg holds the stocks with the lowest value (at the low). Signals use only information up to month-end t and are traded in month t+1. Eligibility: in the point-in-time universe on any of the last five trading days of month t.

### Model build

- Sort eligible stocks into equal-count groups (deciles ≥ 100 names, quintiles 50–99, terciles < 50; fixed per universe).
- **Long/short** = stocks closest to their 52-week low minus stocks furthest above it; **long-only** = stocks closest to their 52-week low; benchmarks: equal-weight universe and size-weighted universe.
- Equal weights within each leg, rebalanced monthly.
- Costs: 10 bp per side on the one-way turnover of each leg; short-leg borrow fee 0.25% / 0.75% / 2% a year by size tier (largest 50% / next 30% / smallest 20% of the universe, `code/borrow.py`); net long cash financed at the USD risk-free rate + 0.5%. Code: `code/xs.py` (engine), `code/analyse_xs.py`, `code/build_xs.py`.

## 7. Risk and factor attribution

JKP 7 themes (US, UK, DK, World) or French Europe 5F + WML (EU, SCANDI); Newey-West t, 6 lags.

**Long/short**

| Universe | Factor model | Alpha / yr | t(alpha) | R² | Loadings with &#124;t&#124; ≥ 2 (t) |
|---|---|---|---|---|---|
| US | JKP USA 7 themes | -5.6% | -2.32 | 0.64 | momentum -1.35 (-11.2), low_risk +0.65 (+5.9), short_term_reversal +0.68 (+2.6) |
| EU | French Europe 5F + WML | -7.0% | -1.87 | 0.33 | RMW +0.72 (+2.2), CMA +0.67 (+2.3), WML -0.94 (-6.4) |
| UK | JKP GBR 7 themes | -7.1% | -2.18 | 0.55 | mkt +0.19 (+3.6), momentum -1.13 (-7.2), low_risk +0.69 (+3.6), short_term_reversal +0.76 (+6.2) |
| DK | JKP DNK 7 themes | +1.2% | 0.34 | 0.48 | momentum -1.02 (-8.7), low_risk +0.63 (+5.8) |
| SCANDI | French Europe 5F + WML | +0.3% | 0.08 | 0.14 | WML -0.59 (-3.5) |
| World | JKP World 7 themes | -9.8% | -2.77 | 0.35 | mkt +0.18 (+3.3), momentum -0.83 (-6.6), low_risk +0.43 (+2.3) |

**Long-only**

| Universe | Factor model | Alpha / yr | t(alpha) | R² | Loadings with &#124;t&#124; ≥ 2 (t) |
|---|---|---|---|---|---|
| US | JKP USA 7 themes | +1.0% | 0.61 | 0.92 | mkt +0.95 (+19.2), size -0.24 (-3.1), value +0.33 (+3.8), momentum -0.57 (-7.8), short_term_reversal +0.54 (+3.6) |
| EU | French Europe 5F + WML | -0.8% | -0.28 | 0.75 | Mkt-RF +0.75 (+8.9), WML -0.54 (-7.4) |
| UK | JKP GBR 7 themes | +3.9% | 1.45 | 0.77 | mkt +0.64 (+14.7), momentum -0.48 (-3.2), low_risk -0.41 (-2.1), short_term_reversal +0.75 (+4.8) |
| DK | JKP DNK 7 themes | +7.2% | 2.45 | 0.68 | mkt +0.74 (+11.1), momentum -0.56 (-5.7) |
| SCANDI | French Europe 5F + WML | +7.9% | 2.58 | 0.58 | Mkt-RF +0.68 (+7.4), WML -0.43 (-3.6) |
| World | JKP World 7 themes | -0.3% | -0.11 | 0.82 | mkt +0.82 (+15.9), value +0.29 (+2.4), momentum -0.38 (-4.6) |

## 8. Statistical detail

- **Gate:** |t| > 2.87 (2 books × 6 universes, Bonferroni 0.05/12, two-sided).
- **L/S mean:** positive in none of the six; passes in 0 of 6.
- **L/S CAPM alpha:** -17.4% to -7.6%, |t| past the gate in 4 of 6.
- **Long-only:** Sharpe above the equal-weight universe in none of the six; alpha -11.0% to -2.5%, passing in 0 of 6.
- **Probabilistic Sharpe** of the L/S, P(true Sharpe > 0): US 0.01, EU 0.00, UK 0.02, DK 0.03, SCANDI 0.05, World 0.01.
- **Publication decay:** gross L/S -12.3% to -3.8% a year in 2013–19 against -17.4% to -1.6% in 2020–26.

## 9. What goes wrong, and how to fix it

**Method.** Diagnose on the design window (2013–2019); apply the same pre-declared fix ladder used for every sort strategy in FS03–FS12; judge on the holdout (Jan 2020 – Aug 2026) with a pooled six-universe paired bootstrap of the Sharpe difference against the previous step. 25 fix trials across FS03–FS12, gate p < 0.0020.

### 9.1 Diagnosis (design window 2013–2019)

| Universe | L/S gross / yr | Beta | Beta drag / yr | CAPM alpha (gross) | Costs / yr | Long leg vs EW / yr | EW vs short leg / yr | Turnover / month | Worst months |
|---|---|---|---|---|---|---|---|---|---|
| US | -3.8% | 0.27 | +3.5% | -7.4% | -1.7% | -1.9% | -2.0% | 70% | 2017-10 -8%, 2017-05 -8%, 2019-08 -7% |
| EU | -10.0% | -0.00 | -0.0% | -10.0% | -1.7% | -6.6% | -3.4% | 73% | 2016-11 -9%, 2016-09 -8%, 2013-10 -7% |
| UK | -12.3% | 0.18 | +2.0% | -14.3% | -1.7% | -1.9% | -10.3% | 71% | 2016-04 -16%, 2016-06 -10%, 2017-01 -9% |
| DK | -10.9% | -0.10 | -1.5% | -9.4% | -0.9% | -4.2% | -6.7% | 37% | 2013-05 -14%, 2018-06 -9%, 2015-12 -8% |
| SCANDI | -5.1% | 0.00 | +0.0% | -5.1% | -1.3% | -2.2% | -2.9% | 54% | 2013-09 -16%, 2016-11 -11%, 2013-10 -8% |
| World | -7.2% | 0.22 | +2.4% | -9.6% | -1.8% | -4.0% | -3.2% | 74% | 2016-04 -8%, 2017-08 -7%, 2016-06 -7% |

On average across the six universes the gross spread was -8.2% a year, of which the market exposure (beta +0.09) contributed +1.1%; the beta-adjusted spread (CAPM alpha) was -9.3%. Costs took 1.5% a year at 63% monthly turnover across both legs. The long leg beat the universe by -3.5% and the short leg lagged it by -4.7% a year, so most of the spread comes from the long side. Holding longer does not change the picture much: the gross spread 2, 3 and 6 months after formation averages +9.9%, +9.8%, +8.9% a year.

### 9.2 The fix ladder

X0 baseline → X1 **beta-neutral legs** (each leg scaled by 1/its ex-ante beta) → X2 **+ turnover buffer** (enter the extreme 1/q, keep a name until it leaves the extreme 3/q) → X3 **+ volatility targeting** (scale the L/S to 10% a year using its trailing 6-month volatility, lagged; Barroso & Santa-Clara 2015; Moreira & Muir 2017).

| Step | Design Sharpe (avg) | Δ design (p) | Holdout Sharpe (book) | Δ holdout (p) | Universes improved | Holdout return / yr | Holdout max DD | Holdout alpha vs EW (t) | Costs / yr |
|---|---|---|---|---|---|---|---|---|---|
| X0 baseline | -0.75 | – | -0.79 | – | – | -10.3% | -58% | -12.5% (-2.6) | 1.6% |
| X1 beta-neutral legs | -0.62 | +0.16 (p 0.100) | -0.46 | +0.34 (p 0.071) | 6 of 6 | -6.2% | -52% | -9.5% (-2.0) | 1.7% |
| X2 + turnover buffer | -0.69 | -0.11 (p 0.852) | -0.47 | -0.01 (p 0.518) | 3 of 6 | -5.2% | -41% | -8.1% (-2.0) | 0.8% |
| X3 + volatility targeting | -0.56 | +0.20 (p 0.328) | -0.59 | -0.12 (p 0.962) | 3 of 6 | -6.1% | -43% | -8.8% (-2.4) | 0.8% |

*✔ = passes the gate in the holdout. Design Sharpe = average across universes; tests and holdout columns use the six-universe equal-weighted book.*

![Ladder](../figures/xs_FS12_ladder.png)

- **X1 beta-neutral legs:** +0.16 design, +0.34 holdout; helps in both windows but does not pass the gate.
- **X2 + turnover buffer:** -0.11 design, -0.01 holdout; hurts in both windows.
- **X3 + volatility targeting:** +0.20 design, -0.12 holdout; helps in one window and hurts in the other: not reliable.

**Where it ends:** holdout Sharpe -0.79 → -0.59, return -10.3% → -6.1% a year (six-universe book).

## 10. Caveats

1. **Residual survivorship.** Point-in-time membership everywhere, but 9–25% of member-quarters outside the US have no price (mostly delisted names); long books are flattered and short books penalised by an unknown amount.
2. **Currency.** Local currency; World sums local-currency returns without conversion.
3. **Equal weighting and flat trading costs.** 10 bp per side for every stock and a size-tiered borrow fee, but no market impact; blue-chip universes only.
4. **Trials.** Every gated cell is in the factsheet trial ledger; the fix ladder is counted inside FS03–FS12 (25 trials).

## 11. Academic references

- George, T. & Hwang, C.-Y. (2004). The 52-week high and momentum investing. *Journal of Finance*, 59(5), 2145–2176.
- Jegadeesh, N. & Titman, S. (1993). Returns to buying winners and selling losers. *Journal of Finance*, 48(1), 65–91.
- Newey, W. & West, K. (1987). A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. *Econometrica*, 55(3), 703–708.
- Politis, D. & Romano, J. (1994). The stationary bootstrap. *Journal of the American Statistical Association*, 89(428), 1303–1313.
- Bailey, D. & López de Prado, M. (2012). The Sharpe ratio efficient frontier. *Journal of Risk*, 15(2), 3–44.
- Jensen, T. I., Kelly, B. & Pedersen, L. H. (2023). Is there a replication crisis in finance? *Journal of Finance*, 78(5), 2465–2518.
- Fama, E. & French, K. (2015). A five-factor asset pricing model. *Journal of Financial Economics*, 116(1), 1–22.
- McLean, R. D. & Pontiff, J. (2016). Does academic research destroy stock return predictability? *Journal of Finance*, 71(1), 5–32.
- Novy-Marx, R. & Velikov, M. (2016). A taxonomy of anomalies and their trading costs. *Review of Financial Studies*, 29(1), 104–147.
- Barroso, P. & Santa-Clara, P. (2015). Momentum has its moments. *Journal of Financial Economics*, 116(1), 111–120.
- Moreira, A. & Muir, T. (2017). Volatility-managed portfolios. *Journal of Finance*, 72(4), 1611–1644.
- Treynor, J. & Mazuy, K. (1966). Can mutual funds outguess the market? *Harvard Business Review*, 44(4), 131–136.

## 12. Reproduce

`code/data.py` → `signals.py`, `signals2.py`, `library.py` → `xs.py` + `analyse_xs.py FS12` → `build_xs.py FS12`. Metrics use Project1 `InvestmentLibrary`. Licensed and cached prices are not included.

## Appendix

### A. Performance in detail

**US (S&P 500 members, point-in-time)**, median 502 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -10.8% | -11.6% | 17.3% | -0.62 [-1.03, -0.21] | -0.84 | -84% | 42% | -3.07 | 0.13 | -12.4% (-3.9) | 11.8% |
| Long-only (net) | +9.2% | +7.5% | 19.4% | 0.47 [0.10, 0.92] | 0.61 | -34% | 60% | 2.54 | 1.14 | -5.7% (-2.9) | 11.3% |
| Stocks closest to their 52-week low (gross) | +10.3% | +8.7% | 19.5% | 0.53 [0.16, 0.98] | 0.71 | -33% | 60% | 2.87 | 1.14 | -4.6% (-2.4) | 11.1% |
| Stocks furthest above it (gross) | +18.6% | +18.2% | 19.2% | 0.97 [0.56, 1.41] | 1.72 | -23% | 61% | 4.85 | 1.01 | +5.4% (2.6) | 10.1% |
| EW universe | +13.1% | +12.6% | 15.5% | 0.85 [0.41, 1.42] | 1.29 | -28% | 67% | 4.20 | 1.00 | – | 9.2% |
| Size-weighted universe | +14.9% | +14.9% | 14.2% | 1.05 [0.60, 1.61] | 1.73 | -24% | 69% | 5.29 | 0.86 | +3.7% (2.4) | 8.3% |

**EU (11 national blue-chip indices, point-in-time)**, median 272 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -16.1% | -16.0% | 15.4% | -1.05 [-1.66, -0.52] | -1.19 | -93% | 38% | -3.88 | 0.12 | -17.4% (-4.0) | 9.7% |
| Long-only (net) | +0.6% | -0.9% | 17.4% | 0.03 [-0.41, 0.50] | -0.08 | -41% | 51% | 0.14 | 1.09 | -11.0% (-5.6) | 10.6% |
| Stocks closest to their 52-week low (gross) | +1.7% | +0.2% | 17.4% | 0.10 [-0.34, 0.56] | 0.02 | -37% | 51% | 0.42 | 1.09 | -9.9% (-5.0) | 10.5% |
| Stocks furthest above it (gross) | +15.3% | +14.8% | 17.1% | 0.90 [0.37, 1.48] | 1.50 | -33% | 65% | 3.29 | 0.97 | +5.0% (1.7) | 8.6% |
| EW universe | +10.7% | +10.1% | 14.3% | 0.74 [0.28, 1.30] | 1.13 | -26% | 61% | 3.14 | 1.00 | – | 8.4% |
| Size-weighted universe | +10.7% | +10.2% | 13.8% | 0.77 [0.32, 1.30] | 1.21 | -25% | 58% | 3.37 | 0.92 | +0.9% (0.7) | 7.9% |

**UK (FTSE 350, point-in-time)**, median 329 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -10.1% | -10.8% | 16.0% | -0.63 [-1.14, -0.16] | -0.89 | -82% | 37% | -2.66 | 0.30 | -12.9% (-3.6) | 9.6% |
| Long-only (net) | +7.8% | +6.3% | 18.7% | 0.42 [-0.02, 0.88] | 0.55 | -35% | 53% | 1.79 | 1.17 | -3.3% (-1.6) | 10.6% |
| Stocks closest to their 52-week low (gross) | +9.0% | +7.5% | 18.7% | 0.48 [0.05, 0.94] | 0.67 | -34% | 55% | 2.07 | 1.17 | -2.1% (-1.0) | 10.5% |
| Stocks furthest above it (gross) | +16.7% | +16.6% | 16.0% | 1.05 [0.55, 1.62] | 1.77 | -23% | 64% | 4.22 | 0.88 | +8.4% (3.3) | 8.9% |
| EW universe | +9.5% | +8.8% | 14.2% | 0.67 [0.19, 1.26] | 0.94 | -30% | 58% | 2.84 | 1.00 | – | 8.8% |
| Size-weighted universe | +8.5% | +7.9% | 12.9% | 0.66 [0.17, 1.26] | 0.92 | -28% | 62% | 2.74 | 0.84 | +0.6% (0.3) | 7.9% |

**DK (OMXC25, point-in-time)**, median 20 names, 3 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -7.9% | -8.7% | 15.5% | -0.51 [-1.02, 0.02] | -0.71 | -75% | 46% | -1.96 | 0.09 | -9.0% (-2.2) | 10.0% |
| Long-only (net) | +10.9% | +9.7% | 18.2% | 0.60 [0.16, 1.08] | 0.84 | -31% | 61% | 2.70 | 1.07 | -2.5% (-1.2) | 10.7% |
| Stocks closest to their 52-week low (gross) | +11.5% | +10.2% | 18.2% | 0.63 [0.19, 1.11] | 0.89 | -30% | 61% | 2.83 | 1.07 | -2.0% (-1.0) | 10.7% |
| Stocks furthest above it (gross) | +17.7% | +17.5% | 17.5% | 1.01 [0.41, 1.67] | 1.82 | -35% | 65% | 3.49 | 0.98 | +5.4% (2.2) | 9.0% |
| EW universe | +12.6% | +12.0% | 15.2% | 0.83 [0.31, 1.44] | 1.27 | -33% | 66% | 3.31 | 1.00 | – | 8.8% |
| Size-weighted universe | +11.1% | +10.2% | 16.4% | 0.68 [0.11, 1.33] | 0.94 | -40% | 62% | 2.55 | 0.93 | -0.6% (-0.2) | 10.7% |

**SCANDI (OMXC25 + OMXS30 + OMXH25, point-in-time)**, median 72 names, 5 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -6.3% | -7.1% | 14.5% | -0.44 [-0.89, 0.04] | -0.62 | -68% | 44% | -1.75 | 0.10 | -7.6% (-2.1) | 10.0% |
| Long-only (net) | +8.7% | +7.5% | 16.9% | 0.51 [0.07, 1.00] | 0.71 | -29% | 56% | 2.36 | 1.07 | -4.7% (-2.3) | 9.7% |
| Stocks closest to their 52-week low (gross) | +9.5% | +8.3% | 17.0% | 0.56 [0.11, 1.04] | 0.79 | -28% | 57% | 2.58 | 1.07 | -3.9% (-1.9) | 9.6% |
| Stocks furthest above it (gross) | +13.6% | +13.1% | 16.3% | 0.84 [0.27, 1.43] | 1.38 | -33% | 60% | 3.11 | 0.97 | +1.5% (0.7) | 8.5% |
| EW universe | +12.5% | +12.2% | 14.2% | 0.89 [0.37, 1.51] | 1.38 | -29% | 66% | 3.61 | 1.00 | – | 8.4% |
| Size-weighted universe | +11.4% | +11.0% | 13.5% | 0.84 [0.37, 1.41] | 1.32 | -26% | 63% | 3.59 | 0.90 | +0.1% (0.0) | 8.1% |

**World (US + UK + EU, point-in-time)**, median 1098 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -11.1% | -11.5% | 14.2% | -0.79 [-1.33, -0.32] | -1.04 | -84% | 38% | -3.39 | 0.19 | -13.2% (-4.4) | 8.5% |
| Long-only (net) | +6.1% | +4.3% | 19.7% | 0.31 [-0.11, 0.75] | 0.34 | -36% | 57% | 1.42 | 1.16 | -6.8% (-4.4) | 11.2% |
| Stocks closest to their 52-week low (gross) | +7.3% | +5.5% | 19.7% | 0.37 [-0.05, 0.81] | 0.44 | -36% | 58% | 1.70 | 1.16 | -5.6% (-3.6) | 11.1% |
| Stocks furthest above it (gross) | +16.0% | +15.4% | 17.6% | 0.91 [0.42, 1.47] | 1.49 | -27% | 60% | 3.74 | 0.97 | +5.1% (2.7) | 9.9% |
| EW universe | +11.2% | +10.4% | 16.0% | 0.70 [0.24, 1.27] | 1.01 | -30% | 63% | 3.04 | 1.00 | – | 9.7% |
| Size-weighted universe | +11.1% | +10.4% | 14.8% | 0.75 [0.28, 1.32] | 1.12 | -28% | 61% | 3.22 | 0.91 | +0.9% (1.0) | 8.9% |

*Sharpe CI: stationary bootstrap (mean block 6 months, 5,000 draws). Max drawdown on monthly returns.*

**Calendar-year returns, L/S (net)**

| Year | US | EU | UK | DK | SCANDI | World |
|---|---|---|---|---|---|---|
| 2013 | -16.8% | -16.5% | -25.5% | -28.2% | -26.3% | -16.4% |
| 2014 | -2.1% | -10.8% | -12.8% | -17.8% | -13.9% | -10.5% |
| 2015 | -16.4% | -19.6% | -4.6% | -27.4% | +4.0% | -6.3% |
| 2016 | -2.8% | -21.0% | -21.5% | +1.3% | -16.0% | -15.4% |
| 2017 | -8.2% | -12.0% | -26.4% | -2.0% | -3.1% | -16.4% |
| 2018 | -15.1% | -8.7% | -2.3% | -14.4% | -16.5% | -9.7% |
| 2019 | +18.3% | +3.2% | -5.4% | +8.2% | +24.9% | +8.6% |
| 2020 | -12.0% | -32.6% | -3.7% | -25.3% | -12.8% | -6.3% |
| 2021 | -8.4% | -0.3% | +4.7% | -13.1% | +3.7% | -1.3% |
| 2022 | -1.1% | +2.8% | -15.4% | +23.7% | +0.6% | -7.1% |
| 2023 | -9.6% | -14.8% | +1.1% | +12.7% | +4.6% | -11.7% |
| 2024 | -18.7% | -16.3% | -3.2% | +12.2% | +0.8% | -11.6% |
| 2025 | -26.4% | -46.0% | -21.4% | -18.5% | -22.5% | -30.7% |
| 2026 | -29.0% | -10.0% | -2.1% | -11.4% | -12.1% | -15.4% |

**Calendar-year returns, long-only (net)**

| Year | US | EU | UK | DK | SCANDI | World |
|---|---|---|---|---|---|---|
| 2013 | +20.5% | +11.6% | -0.1% | +24.3% | +12.5% | +14.7% |
| 2014 | +14.6% | -10.9% | -2.7% | +4.8% | +1.2% | -5.1% |
| 2015 | -10.1% | -9.1% | +18.1% | +14.4% | +24.9% | -5.0% |
| 2016 | +18.6% | +9.1% | +20.6% | +5.6% | +14.8% | +3.6% |
| 2017 | +8.8% | +4.1% | +9.0% | +19.7% | +16.1% | +13.8% |
| 2018 | -17.1% | -14.8% | -8.6% | -20.1% | -20.3% | -14.9% |
| 2019 | +38.2% | +28.0% | +20.6% | +29.3% | +42.0% | +31.1% |
| 2020 | +11.2% | -17.9% | +8.3% | +18.5% | +8.8% | +7.0% |
| 2021 | +22.2% | +16.0% | +16.8% | +8.9% | +14.6% | +16.1% |
| 2022 | -3.6% | -13.2% | -23.1% | -5.4% | -18.5% | -18.4% |
| 2023 | +5.7% | -2.6% | +7.8% | +23.9% | +7.2% | +8.4% |
| 2024 | +4.0% | -6.2% | +7.6% | +8.4% | +5.2% | +1.6% |
| 2025 | -3.1% | -3.6% | +3.8% | +1.0% | +1.2% | +5.4% |
| 2026 | +4.6% | +8.0% | +17.6% | +8.5% | +7.7% | +10.7% |

### B. Trading record and current book

The rebalance log per universe is in `results/xs_FS12_record_<universe>.csv` (names per leg, turnover, leg returns, gross and net L/S).

| Universe | Rebalances | Names long / short | Turnover long leg / month | Turnover short leg / month | L/S months positive | Worst L/S month | When |
|---|---|---|---|---|---|---|---|
| US | 163 | 51 / 50 | 47% | 25% | 42% | -21.1% | 2026-04 |
| EU | 163 | 28 / 27 | 48% | 25% | 38% | -13.3% | 2022-03 |
| UK | 163 | 33 / 32 | 50% | 23% | 37% | -15.8% | 2016-04 |
| DK | 163 | 7 / 6 | 22% | 20% | 46% | -14.1% | 2013-05 |
| SCANDI | 163 | 15 / 14 | 32% | 24% | 44% | -15.5% | 2013-09 |
| World | 163 | 110 / 109 | 49% | 25% | 38% | -11.8% | 2026-04 |

**Current book** (signal at 31 August 2026; first 8 names per leg)

| Universe | Long: stocks closest to their 52-week low | Short: stocks furthest above it |
|---|---|---|
| US | VICI, APTV, LII, MLM, LVS, PCG, PNR, NRG | SNDK, MU, LITE, MRNA, WDC, STX, DELL, CIEN |
| EU | AD.AS, BPOST.BR, EL.PA, VNA.DE, UMG.AS, BAR.BR, ELISA.HE, KER.WA | KGH.WA, ASML.AS, MT.AS, MTS.MC, TYRES.HE, STMPA.PA, NOKIA.HE, STMMI.MI |
| UK | AML.L, SN.L, BAG.L, ENT.L, RTO.L, IMB.L, PRN.L, SAFE.L | CWR.L, CMCX.L, SAGA.L, SSIT.L, HAS.L, CCC.L, KLR.L, TRST.L |
| DK | TRYG.CO, DSV.CO, RBREW.CO, GN.CO, AMBU-B.CO, COLO-B.CO, CARL-B.CO, BAVA.CO | PNDORA.CO, VWS.CO, MAERSK-B.CO, MAERSK-A.CO, JYSK.CO, DEMANT.CO, ISS.CO, DANSKE.CO |
| SCANDI | ELISA.HE, AZN.ST, TRYG.CO, KEMIRA.HE, GN.CO, RBREW.CO, KNEBV.HE, KALMAR.HE | TYRES.HE, NOKIA.HE, NESTE.HE, MAERSK-B.CO, QTCOM.HE, MAERSK-A.CO, VWS.CO, ZEAL.CO |

### C. Classification: where does it fit?

| Dimension | Buy at the 52-week low |
|---|---|
| Series family | **Reversal & bottom-fishing** |
| Academic style | Contrarian / bottom-fishing |
| Signal | Price only (daily total returns) |
| Cross-section vs time series | **Cross-sectional**: stocks ranked against each other each month |
| Horizon and turnover | One month; 63% of the two legs replaced monthly |
| Market exposure | L/S beta 0.09 to 0.30 |
| Payoff shape | Treynor–Mazuy γ -1.14 to 1.89 (t -1.3 to 1.2); worst 10% of market months -2.1% to -0.6% a month, best 10% -0.8% to +1.2% |
| Nearest factor theme | momentum (4 of 6 universes), WML (2 of 6 universes) |
| Nearest library signals (returns) | Momentum 12-1 (6 universes), Last month return (5 universes), Residual momentum (3 universes) |
| Economic rationale | Folklore: mean reversion and value. Evidence: momentum and anchoring (George & Hwang 2004) predict continued weakness; losers carry high beta and volatility. |
| Publication | No academic origin; George & Hwang 2004 as the counter-claim; series A14 (Free Fallin') |
| Where it fits | In the **momentum** cluster of the library; fully explained by its neighbours. |

![Classification map](../figures/battery_map.png)

### D. 360° view

The signal among the 19 price signals of the shared library (`code/library.py`), on the same universes and months (equal-weighted top minus bottom quantile, gross). Its natural mirror here is **Near 52-week high**.

| Signal (top minus bottom, raw sign) | Cluster | Likeness: stocks | Likeness: returns | Raw L/S, avg of 6 | CAPM alpha range | Universes alpha t ≥ +2 / ≤ −2 |
|---|---|---|---|---|---|---|
| Above 52-week low **(this strategy)** | momentum | +1.00 | +1.00 | +7.6% | +5.1% to +14.3% | 4 / 0 |
| Momentum 12-1 | momentum | +0.63 | +0.61 | +7.2% | +4.9% to +19.7% | 5 / 0 |
| Last month return | short-term reversal | +0.40 | +0.46 | +1.8% | -3.5% to +11.5% | 2 / 0 |
| Near 52-week high (mirror) | momentum | +0.51 | +0.46 | +3.8% | +8.6% to +22.5% | 6 / 0 |
| Residual momentum | momentum | +0.41 | +0.44 | +6.6% | +8.2% to +12.2% | 6 / 0 |
| 55-day breakout | momentum | +0.37 | +0.41 | +1.6% | +4.3% to +13.5% | 4 / 0 |
| Net tail (MAX+MIN) | tail direction | +0.25 | +0.33 | -1.2% | -5.1% to +4.7% | 0 / 0 |
| MAX5 | low risk | +0.27 | +0.15 | +0.7% | -10.3% to -3.5% | 0 / 2 |
| Size | size | +0.08 | +0.15 | +0.4% | -3.5% to +9.9% | 1 / 0 |
| MIN5 | low risk | +0.09 | +0.15 | -0.9% | +2.0% to +13.4% | 4 / 0 |
| Skewness | tail direction | +0.14 | +0.13 | -0.4% | -5.9% to +3.9% | 0 / 1 |
| MAX (best day) | low risk | +0.22 | +0.12 | -0.0% | -13.4% to -2.0% | 0 / 2 |
| MIN (worst day) | low risk | +0.06 | +0.12 | -0.6% | +3.1% to +10.8% | 4 / 0 |
| Idiosyncratic vol | low risk | +0.09 | +0.06 | -3.5% | -15.2% to -4.8% | 0 / 4 |
| Volatility (252 days) | low risk | +0.23 | +0.04 | +2.4% | -11.9% to -4.8% | 0 / 3 |
| Range (MAX−MIN) | low risk | +0.08 | -0.02 | -0.7% | -14.9% to -4.8% | 0 / 4 |
| Volatility | low risk | +0.14 | -0.02 | +0.9% | -13.3% to -7.9% | 0 / 5 |
| Beta | low risk | +0.18 | -0.01 | +4.6% | -12.6% to -4.2% | 0 / 4 |
| Same-month seasonality | seasonality | +0.06 | +0.00 | -1.9% | -9.4% to +6.2% | 0 / 1 |

![360 map](../figures/xs_FS12_map.png)

**Spanning.** Regressing the L/S on its five closest library neighbours (by return correlation) and the market:

| Universe | Alpha after neighbours / yr | t | R² | Neighbours with &#124;t&#124; ≥ 2 |
|---|---|---|---|---|
| US | +0.0% | 0.02 | 0.70 | Momentum 12-1 +0.69 (+7.6), Residual momentum +0.28 (+2.5), Last month return +0.34 (+4.6), Net tail +0.36 (+2.9), Near 52-week high -0.45 (-5.0) |
| EU | +3.5% | 1.23 | 0.61 | Momentum 12-1 +0.66 (+6.2), Last month return +0.50 (+7.2), 55-day breakout +0.23 (+2.3), Near 52-week high -0.61 (-5.6), Residual momentum +0.25 (+2.3) |
| UK | -0.2% | -0.08 | 0.55 | Momentum 12-1 +0.44 (+4.0), Residual momentum +0.44 (+2.9), Near 52-week high -0.30 (-2.1), Last month return +0.45 (+4.5) |
| DK | -1.3% | -0.49 | 0.55 | Momentum 12-1 +0.42 (+4.8), Last month return +0.34 (+3.7), Size +0.24 (+3.1) |
| SCANDI | +1.0% | 0.36 | 0.45 | Momentum 12-1 +0.31 (+2.4), Last month return +0.28 (+4.2), Residual momentum +0.30 (+2.5), 55-day breakout +0.24 (+2.4) |
| World | -0.7% | -0.29 | 0.64 | Momentum 12-1 +0.68 (+5.6), Last month return +0.55 (+7.7), Near 52-week high -0.54 (-4.0) |

![Double sort](../figures/xs_FS12_dsort.png)

Holding Near 52-week high fixed (down a column), moving from low to high Above 52-week low changes the return by +2.9, +6.0 and +3.3 points a year; holding Above 52-week low fixed (along a row), moving from low to high Near 52-week high changes it by +0.8, -0.1 and +1.2.
**Market direction.** Top-minus-bottom return in rising vs falling market months (six-universe average): +5% vs +12% a year. **Horizon:** the gross spread at 1, 2, 3 and 6 months after formation averages +7.6%, +9.9%, +9.8%, +8.9% a year.

The full library, with the CAPM alpha of every signal in every universe:

![Library alpha grid](../figures/lib_alpha.png)


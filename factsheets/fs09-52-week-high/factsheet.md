# FACTSHEET FS09 · 52-week high

### Do stocks near their high keep going?

*Henrik Gjerning · Rude Investment Consulting · Project 10 sidebar: strategy factsheets · data to 31 August 2026*

> **What changed on 2 October 2026.** Two corrections, both to the universe of stocks, and every number below is re-run on them.
> (1) **US:** the universe is now the actual S&P 500 members at each month-end. Until now it was the 500 largest of every
> company that was *ever* in the index 2012–2026, which includes later winners before they joined.
> (2) **UK and EU:** the price panels now include the index members that stopped trading (UK coverage of members 71% → 92%,
> EU 81% → 89%); before, most of them had no prices. SCANDI stays as registered (OMXC25 + OMXS30 + OMXH25).
> Registered verdicts are unchanged; where a corrected number crosses a gate, the text says so.
> Comparison and method: `FACTSHEETS_RERUN_2026-10-02.md`.

> **US, 1999–2012 (pre-registered second period, run 2 October 2026).** The same rules on Sharadar's point-in-time S&P
> 500 with delisted stocks, 1999–2012, a period this factsheet was not built on. L/S net: t -0.98 (2013–2026: -1.00),
> same sign, weaker. Long-only alpha vs the equal-weight universe: -1.6% a year, t -0.64 (2013–2026: +0.05), no
> 2013–2026 effect to test. Registered verdicts are unchanged. Pre-registration, method and every result:
> `PREREG_US_1999_2012.md`.


> **What changed on 3 October 2026.** The European price panels (UK, EU, SCANDI, DK) included 275 stocks priced only from EODHD, the source
> used for members that stopped trading. They now pass the vendor-glitch filter first (fake weekend prints, one-day spikes
> that reverse, pence/pound flips, mis-printed last prices); three series are dropped (TIFS.L, WTAN.L, SCV-B.ST).
> Every number below is re-run. Registered verdicts are unchanged.
> Comparison: `planning/RECHECK_2026-10-03_EODHD_CLEAN.md`.

<div class="kf" markdown="0">
<div><b>Strategy</b>Anchoring momentum</div>
<div><b>Origin</b>George & Hwang (2004)</div>
<div><b>Family</b>Momentum & trend</div>
<div><b>Universes</b>US · EU · UK · DK · SCANDI · World (point-in-time)</div>
<div><b>Backtest</b>Feb 2013 – Aug 2026, monthly, net of costs</div>
<div><b>Books</b>Long/short and long-only (stocks closest to their 52-week high)</div>
<div><b>Rebalance</b>Monthly</div>
<div><b>Status</b>Registered gate |t| &gt; 2.87 over 12 cells; every cell in the programme trial ledger</div>
</div>

> **The claim.** Stocks trading close to their 52-week high outperform those far below it, and this nearness explains much of momentum. George & Hwang (2004) found it for US stocks 1963–2001; investors anchor on the high and under-react to good news near it. **What we find, 2013–2026, point-in-time universes, after costs:** the long/short earned -5.8% to +9.7% a year and was positive in 2 of the six; no universe passes the 2.87 gate. The long-only book (stocks closest to their 52-week high) had a higher Sharpe than the equal-weight universe in 5 of the six (EU, UK, DK, SCANDI, World), with alphas of +0.1% to +7.1%, passing the gate in EU, DK. **What goes wrong (§9):** the main drags are a market bet (average beta -0.66, worth -7.9% a year in 2013–19). None of the pre-declared fixes passes the gate in both windows. **Classification (appendix C):** Momentum & trend; its returns sit closest to the momentum cluster of the signal library. **360° view (appendix D):** nearest neighbours 55-day breakout, MIN5; after its closest neighbours and the market it keeps an alpha of -1.2% to +4.3% (largest |t| 3.1), so it carries some information of its own.

*Layout revised 2 October 2026 (verdict and scorecard, Sharpe anatomy, fit with the other strategies; detail moved to the appendix). No number changed.*

## 1. Verdict and scorecard

> **Verdict.** Of the 12 registered cells (two books × six universes), **2 pass** the |t| > 2.87 gate (long-only EU, long-only DK). Programme-wide (825 trials, |t| > 4.01): long-only alpha vs EW, EU t +4.21. US 1999–2012, a period the factsheet was not built on: L/S t -0.98, long-only alpha t -0.64.

| Universe | L/S t | L/S Sharpe | Long-only alpha t | Long-only Sharpe vs equal-weight | Long-only max DD |
|---|---|---|---|---|---|
| US | -1.00 | -0.24 | +0.05 | 0.70 vs 0.85 | -21% |
| EU | +1.89 | 0.48 | +4.21 ✔ | 1.27 vs 0.74 | -19% |
| UK | -0.17 | -0.04 | +1.78 | 0.86 vs 0.67 | -22% |
| DK | +1.56 | 0.36 | +3.75 ✔ | 1.16 vs 0.83 | -31% |
| SCANDI | -0.42 | -0.11 | +2.41 | 1.05 vs 0.89 | -23% |
| World | -0.30 | -0.08 | +1.14 | 0.73 vs 0.70 | -21% |
| US 1999–2012 | -0.98 | -0.27 | -0.64 | 0.22 vs 0.49 | – |
*✔ passes the 2.87 gate (Bonferroni over 12 cells); ✖ significantly negative. 2013–2026 unless stated.*

## 2. Headline performance

| Universe | Names / groups | L/S return / yr | L/S t | L/S CAPM alpha (t) | L/S beta | Long-only CAGR | Long-only Sharpe | Long-only max DD | EW CAGR | EW Sharpe | Size-weighted CAGR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| US | 502 / 10 | -5.8% | -1.00 | +6.8% (1.7) | -0.97 | +8.1% | 0.70 | -21% | +12.6% | 0.85 | +14.9% |
| EU | 272 / 10 | +9.7% | 1.89 | +19.0% (4.5) | -0.88 | +13.6% | 1.27 | -19% | +10.1% | 0.74 | +10.2% |
| UK | 329 / 10 | -1.1% | -0.17 | +9.1% (1.8) | -1.08 | +8.7% | 0.86 | -22% | +8.8% | 0.67 | +7.9% |
| DK | 20 / 3 | +6.1% | 1.56 | +11.0% (3.0) | -0.39 | +17.1% | 1.16 | -31% | +12.0% | 0.83 | +10.2% |
| SCANDI | 72 / 5 | -1.7% | -0.42 | +5.7% (1.8) | -0.59 | +13.1% | 1.05 | -23% | +12.2% | 0.89 | +11.0% |
| World | 1098 / 10 | -1.7% | -0.30 | +8.7% (2.4) | -0.92 | +8.3% | 0.73 | -21% | +10.4% | 0.70 | +10.4% |

*Monthly, local currency (World in USD). L/S = equal-weighted stocks closest to their 52-week high minus stocks furthest below it, net of 10 bp per side on turnover, a size-tiered borrow fee on the short leg and, where the book is net long cash, financing at the USD risk-free rate + 0.5%. Newey-West t (6 lags). CAPM vs the equal-weight universe. Size-weighted universe = market-cap weights in the US, traded-value weights elsewhere (a proxy for the index).*

![Growth](../figures/xs_FS09_growth.png)

**Read with care.** A long/short book with a negative beta shows a large CAPM alpha in a rising market. The factor-model alpha in section 7, after momentum, value and the other themes, is the better guide: here the L/S CAPM alpha ranges +5.7% to +19.0% and the factor alpha -9.3% to +0.4%.

## 3. Where the Sharpe comes from

Sharpe = annual return ÷ annual volatility. The return splits into the part the market explains (beta × market return) and the rest (alpha, net of costs); the volatility into the market's share and the strategy's own. The last column is the Sharpe the book would have with its market exposure hedged out (before hedging costs).

| Universe | Book | Return / yr | = market part | + alpha | Costs / yr (inside the return) | Volatility | of which market | Sharpe | Sharpe, market hedged |
|---|---|---|---|---|---|---|---|---|---|
| US | L/S | -5.8% | -12.7% | +6.8% | -3.5% | 24.3% | 15.0% | -0.24 | 0.36 |
| US | Long-only | +8.5% | +8.5% | +0.1% | – | 12.3% | 10.0% | 0.70 | 0.01 |
| EU | L/S | +8.8% | -9.8% | +18.6% | -3.0% | 20.9% | 13.1% | 0.42 | 1.15 |
| EU | Long-only | +13.2% | +6.3% | +6.9% | – | 10.5% | 8.5% | 1.25 | 1.10 |
| UK | L/S | -0.9% | -10.4% | +9.5% | -2.8% | 24.9% | 15.4% | -0.04 | 0.49 |
| UK | Long-only | +9.2% | +5.5% | +3.7% | – | 10.3% | 8.1% | 0.90 | 0.59 |
| DK | L/S | +6.1% | -5.0% | +11.0% | -2.0% | 17.1% | 6.0% | 0.36 | 0.69 |
| DK | Long-only | +17.0% | +10.2% | +6.8% | – | 14.6% | 12.3% | 1.16 | 0.86 |
| SCANDI | L/S | -1.2% | -7.5% | +6.3% | -2.5% | 16.2% | 8.4% | -0.07 | 0.45 |
| SCANDI | Long-only | +12.9% | +9.5% | +3.4% | – | 12.4% | 10.7% | 1.04 | 0.54 |
| World | L/S | -1.9% | -10.5% | +8.6% | -3.2% | 22.3% | 14.9% | -0.09 | 0.52 |
| World | Long-only | +8.8% | +7.2% | +1.6% | – | 12.0% | 10.2% | 0.74 | 0.25 |
*Monthly, 2013–2026, market = equal-weight universe. Interactive version: the Strategy Cockpit.*

![Growth, drawdown and rolling Sharpe](../figures/xs_FS09_panel.png)

## 4. How it fits next to the market and the other strategies

A long/short book improves a market portfolio when its own Sharpe beats the hurdle: its correlation with the market × the market's Sharpe. A negative correlation makes the hurdle negative, so even a book with a small positive Sharpe diversifies; the size of the gain still depends on that Sharpe.

| Universe | Corr. with market | Avg corr. with the other strategies | Most similar strategy | Market Sharpe | Hurdle Sharpe | This L/S Sharpe | Verdict | L/S in the worst 10% of market months | Market in those months |
|---|---|---|---|---|---|---|---|---|---|
| US | -0.62 | +0.18 | Momentum (+0.84) | 0.85 | -0.52 | -0.24 | adds | +5.0% | -7.3% |
| EU | -0.63 | +0.26 | Momentum (+0.84) | 0.75 | -0.47 | 0.42 | adds | +5.5% | -6.5% |
| UK | -0.62 | +0.29 | Low volatility (+0.85) | 0.68 | -0.42 | -0.04 | adds | +5.5% | -6.6% |
| DK | -0.35 | +0.16 | Momentum (+0.66) | 0.83 | -0.29 | 0.36 | adds | +4.9% | -7.2% |
| SCANDI | -0.52 | +0.18 | Momentum (+0.74) | 0.89 | -0.46 | -0.07 | adds | +4.3% | -6.9% |
| World | -0.67 | +0.21 | Momentum (+0.88) | 0.71 | -0.47 | -0.09 | adds | +4.7% | -7.5% |
*Long/short (net), monthly, 2013–2026; market = equal-weight universe; other strategies = the long/short books of FS01–FS12. The Strategy Cockpit lets you build books of several strategies.*

## 5. Strategy description

Stocks trading close to their 52-week high outperform those far below it, and this nearness explains much of momentum. George & Hwang (2004) found it for US stocks 1963–2001; investors anchor on the high and under-react to good news near it.

**Why it might work.** Anchoring: traders use the 52-week high as a reference and are reluctant to bid prices above it, so good news is absorbed slowly (George & Hwang 2004).

| Rule | Original (George & Hwang (2004)) | This factsheet |
|---|---|---|
| Signal | Price / 52-week high | Total-return price / 252-day high at month-end t |
| Portfolio | Top 30% minus bottom 30%, 6-month holding | Extreme quantile L/S, one-month holding |
| Weighting | Equal weighted | Equal weighted |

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

- **Data gap:** We hold for one month; George & Hwang hold for six. A longer holding period would cut turnover.

### Signal creation

HI52<sub>i,t</sub> = P<sub>i,t</sub> / max(P<sub>i,t−251..t</sub>). Signals use only information up to month-end t and are traded in month t+1. Eligibility: in the point-in-time universe on any of the last five trading days of month t.

### Model build

- Sort eligible stocks into equal-count groups (deciles ≥ 100 names, quintiles 50–99, terciles < 50; fixed per universe).
- **Long/short** = stocks closest to their 52-week high minus stocks furthest below it; **long-only** = stocks closest to their 52-week high; benchmarks: equal-weight universe and size-weighted universe.
- Equal weights within each leg, rebalanced monthly.
- Costs: 10 bp per side on the one-way turnover of each leg; short-leg borrow fee 0.25% / 0.75% / 2% a year by size tier (largest 50% / next 30% / smallest 20% of the universe, `code/borrow.py`); net long cash financed at the USD risk-free rate + 0.5%. Code: `code/xs.py` (engine), `code/analyse_xs.py`, `code/build_xs.py`.

## 7. Risk and factor attribution

JKP 7 themes (US, UK, DK, World) or French Europe 5F + WML (EU, SCANDI); Newey-West t, 6 lags.

**Long/short**

| Universe | Factor model | Alpha / yr | t(alpha) | R² | Loadings with &#124;t&#124; ≥ 2 (t) |
|---|---|---|---|---|---|
| US | JKP USA 7 themes | -9.3% | -4.49 | 0.87 | value -0.70 (-5.4), momentum +1.09 (+7.4), low_risk +1.29 (+6.7), quality +0.85 (+3.2), short_term_reversal -1.07 (-4.9) |
| EU | French Europe 5F + WML | +0.4% | 0.12 | 0.61 | Mkt-RF -0.41 (-4.5), WML +1.14 (+8.2) |
| UK | JKP GBR 7 themes | -6.6% | -1.50 | 0.77 | momentum +1.08 (+6.9), low_risk +1.67 (+5.5), quality +0.71 (+2.2), short_term_reversal -0.93 (-4.6) |
| DK | JKP DNK 7 themes | -3.0% | -1.20 | 0.60 | momentum +1.00 (+10.7), low_risk +0.65 (+5.7) |
| SCANDI | French Europe 5F + WML | -9.2% | -3.00 | 0.45 | Mkt-RF -0.27 (-3.4), HML +0.50 (+2.5), WML +0.84 (+9.2) |
| World | JKP World 7 themes | -2.0% | -0.46 | 0.73 | mkt -0.16 (-2.2), value -0.52 (-3.2), momentum +0.96 (+7.4), low_risk +1.01 (+5.5), short_term_reversal -1.00 (-4.2) |

**Long-only**

| Universe | Factor model | Alpha / yr | t(alpha) | R² | Loadings with &#124;t&#124; ≥ 2 (t) |
|---|---|---|---|---|---|
| US | JKP USA 7 themes | -2.4% | -1.79 | 0.86 | mkt +0.92 (+26.1), momentum +0.32 (+3.6), low_risk +0.48 (+6.0), short_term_reversal -0.36 (-4.8) |
| EU | French Europe 5F + WML | +6.0% | 2.86 | 0.55 | Mkt-RF +0.51 (+10.8), HML +0.30 (+2.8), WML +0.25 (+4.4) |
| UK | JKP GBR 7 themes | +2.9% | 1.56 | 0.57 | mkt +0.42 (+10.0), value +0.21 (+2.8), momentum +0.31 (+4.2), quality +0.46 (+4.6) |
| DK | JKP DNK 7 themes | +6.4% | 2.52 | 0.64 | mkt +0.73 (+16.2), momentum +0.26 (+3.6), quality +0.20 (+2.5), short_term_reversal -0.19 (-2.4) |
| SCANDI | French Europe 5F + WML | +5.8% | 2.20 | 0.50 | Mkt-RF +0.58 (+10.0), RMW +0.37 (+2.3), WML +0.21 (+2.7) |
| World | JKP World 7 themes | +3.2% | 1.32 | 0.67 | mkt +0.66 (+13.3), momentum +0.27 (+3.1), low_risk +0.34 (+3.1), short_term_reversal -0.32 (-2.1) |

## 8. Statistical detail

- **Gate:** |t| > 2.87 (2 books × 6 universes, Bonferroni 0.05/12, two-sided).
- **L/S mean:** positive in 2 of the six; passes in 0 of 6.
- **L/S CAPM alpha:** +5.7% to +19.0%, |t| past the gate in 2 of 6.
- **Long-only:** Sharpe above the equal-weight universe in 5 of the six; alpha +0.1% to +7.1%, passing in 2 of 6.
- **Probabilistic Sharpe** of the L/S, P(true Sharpe > 0): US 0.19, EU 0.94, UK 0.43, DK 0.90, SCANDI 0.35, World 0.39.
- **Publication decay:** gross L/S -1.2% to +11.8% a year in 2013–19 against -5.8% to +13.7% in 2020–26.

## 9. What goes wrong, and how to fix it

**Method.** Diagnose on the design window (2013–2019); apply the same pre-declared fix ladder used for every sort strategy in FS03–FS12; judge on the holdout (Jan 2020 – Aug 2026) with a pooled six-universe paired bootstrap of the Sharpe difference against the previous step. 25 fix trials across FS03–FS12, gate p < 0.0020.

### 9.1 Diagnosis (design window 2013–2019)

| Universe | L/S gross / yr | Beta | Beta drag / yr | CAPM alpha (gross) | Costs / yr | Long leg vs EW / yr | EW vs short leg / yr | Turnover / month | Worst months |
|---|---|---|---|---|---|---|---|---|---|
| US | +1.1% | -0.83 | -10.9% | +12.0% | -2.3% | -1.9% | +3.0% | 97% | 2015-04 -15%, 2019-01 -13%, 2016-04 -11% |
| EU | +11.8% | -0.90 | -9.4% | +21.2% | -2.0% | +3.3% | +8.5% | 85% | 2016-03 -13%, 2015-02 -12%, 2019-04 -9% |
| UK | -1.2% | -0.73 | -8.3% | +7.1% | -2.2% | -3.1% | +1.9% | 93% | 2016-02 -17%, 2016-04 -17%, 2015-04 -14% |
| DK | +5.6% | -0.16 | -2.4% | +8.0% | -1.4% | +4.0% | +1.6% | 57% | 2016-08 -7%, 2016-07 -7%, 2013-02 -7% |
| SCANDI | +2.1% | -0.52 | -7.9% | +10.0% | -1.8% | +3.5% | -1.4% | 74% | 2019-01 -9%, 2019-06 -8%, 2015-04 -8% |
| World | +3.5% | -0.80 | -8.6% | +12.1% | -2.3% | -0.9% | +4.4% | 94% | 2016-04 -13%, 2015-04 -13%, 2016-03 -10% |

On average across the six universes the gross spread was +3.8% a year, of which the market exposure (beta -0.66) contributed -7.9%; the beta-adjusted spread (CAPM alpha) was +11.7%. Costs took 2.0% a year at 83% monthly turnover across both legs. The long leg beat the universe by +0.8% and the short leg lagged it by +3.0% a year, so most of the spread comes from the short side. Holding longer does not change the picture much: the gross spread 2, 3 and 6 months after formation averages +3.4%, +3.9%, +0.1% a year.

### 9.2 The fix ladder

X0 baseline → X1 **beta-neutral legs** (each leg scaled by 1/its ex-ante beta) → X2 **+ turnover buffer** (enter the extreme 1/q, keep a name until it leaves the extreme 3/q) → X3 **+ volatility targeting** (scale the L/S to 10% a year using its trailing 6-month volatility, lagged; Barroso & Santa-Clara 2015; Moreira & Muir 2017).

| Step | Design Sharpe (avg) | Δ design (p) | Holdout Sharpe (book) | Δ holdout (p) | Universes improved | Holdout return / yr | Holdout max DD | Holdout alpha vs EW (t) | Costs / yr |
|---|---|---|---|---|---|---|---|---|---|
| X0 baseline | 0.06 | – | 0.04 | – | – | +0.9% | -41% | +10.4% (2.5) | 1.9% |
| X1 beta-neutral legs | 0.36 | +0.39 (p 0.001) | 0.19 | +0.15 (p 0.170) | 4 of 6 | +2.8% | -30% | +6.0% (1.4) | 2.2% |
| X2 + turnover buffer | 0.50 | +0.21 (p 0.026) | 0.22 | +0.03 (p 0.336) | 3 of 6 | +2.8% | -26% | +5.6% (1.5) | 1.1% |
| X3 + volatility targeting | 0.43 | -0.07 (p 0.564) | 0.53 | +0.31 (p 0.002) ✔ | 5 of 6 | +5.4% | -16% | +7.4% (2.3) | 1.1% |

*✔ = passes the gate in the holdout. Design Sharpe = average across universes; tests and holdout columns use the six-universe equal-weighted book.*

![Ladder](../figures/xs_FS09_ladder.png)

- **X1 beta-neutral legs:** +0.39 design, +0.15 holdout; helps in both windows but does not pass the gate.
- **X2 + turnover buffer:** +0.21 design, +0.03 holdout; helps in both windows but does not pass the gate.
- **X3 + volatility targeting:** -0.07 design, +0.31 holdout; helps in one window and hurts in the other: not reliable.

**Where it ends:** holdout Sharpe 0.04 → 0.53, return +0.9% → +5.4% a year (six-universe book).

## 10. Caveats

1. **Residual survivorship.** Point-in-time membership everywhere, but 9–25% of member-quarters outside the US have no price (mostly delisted names); long books are flattered and short books penalised by an unknown amount.
2. **Currency.** Local currency; World sums local-currency returns without conversion.
3. **Equal weighting and flat trading costs.** 10 bp per side for every stock and a size-tiered borrow fee, but no market impact; blue-chip universes only.
4. **Data gap.** We hold for one month; George & Hwang hold for six. A longer holding period would cut turnover.
5. **Trials.** Every gated cell is in the factsheet trial ledger; the fix ladder is counted inside FS03–FS12 (25 trials).

## 11. Academic references

- George, T. & Hwang, C.-Y. (2004). The 52-week high and momentum investing. *Journal of Finance*, 59(5), 2145–2176.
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

`code/data.py` → `signals.py`, `signals2.py`, `library.py` → `xs.py` + `analyse_xs.py FS09` → `build_xs.py FS09`. Metrics use Project1 `InvestmentLibrary`. Licensed and cached prices are not included.

## Appendix

### A. Performance in detail

**US (S&P 500 members, point-in-time)**, median 502 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -5.8% | -8.5% | 24.3% | -0.24 [-0.69, 0.20] | -0.45 | -78% | 50% | -1.00 | -0.97 | +6.8% (1.7) | 18.2% |
| Long-only (net) | +8.5% | +8.1% | 12.3% | 0.70 [0.28, 1.16] | 1.03 | -21% | 61% | 3.64 | 0.65 | +0.1% (0.0) | 7.4% |
| Stocks closest to their 52-week high (gross) | +10.3% | +9.9% | 12.3% | 0.84 [0.41, 1.31] | 1.31 | -20% | 63% | 4.34 | 0.65 | +1.8% (1.2) | 7.3% |
| Stocks furthest below it (gross) | +12.6% | +8.8% | 28.5% | 0.44 [0.00, 0.96] | 0.50 | -50% | 56% | 1.89 | 1.61 | -8.6% (-2.8) | 15.9% |
| EW universe | +13.1% | +12.6% | 15.5% | 0.85 [0.41, 1.42] | 1.29 | -28% | 67% | 4.20 | 1.00 | – | 9.2% |
| Size-weighted universe | +14.9% | +14.9% | 14.2% | 1.05 [0.60, 1.61] | 1.73 | -24% | 69% | 5.29 | 0.86 | +3.7% (2.4) | 8.3% |

**EU (11 national blue-chip indices, point-in-time)**, median 272 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | +9.7% | +7.8% | 20.2% | 0.48 [0.01, 1.04] | 0.55 | -37% | 55% | 1.89 | -0.88 | +19.0% (4.5) | 13.0% |
| Long-only (net) | +13.4% | +13.6% | 10.5% | 1.27 [0.72, 1.90] | 2.37 | -19% | 67% | 4.69 | 0.59 | +7.1% (4.2) | 5.6% |
| Stocks closest to their 52-week high (gross) | +14.9% | +15.4% | 10.5% | 1.42 [0.86, 2.07] | 2.77 | -18% | 67% | 5.21 | 0.59 | +8.6% (5.1) | 5.5% |
| Stocks furthest below it (gross) | +2.2% | -0.6% | 24.1% | 0.09 [-0.40, 0.57] | -0.04 | -57% | 49% | 0.35 | 1.47 | -13.4% (-3.9) | 12.6% |
| EW universe | +10.7% | +10.1% | 14.3% | 0.74 [0.28, 1.30] | 1.13 | -26% | 61% | 3.14 | 1.00 | – | 8.4% |
| Size-weighted universe | +10.7% | +10.2% | 13.8% | 0.77 [0.32, 1.30] | 1.21 | -25% | 58% | 3.37 | 0.92 | +0.9% (0.7) | 7.9% |

**UK (FTSE 350, point-in-time)**, median 329 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -1.1% | -4.4% | 24.8% | -0.04 [-0.51, 0.47] | -0.23 | -70% | 55% | -0.17 | -1.08 | +9.1% (1.8) | 18.1% |
| Long-only (net) | +8.9% | +8.7% | 10.3% | 0.86 [0.38, 1.42] | 1.31 | -22% | 59% | 3.60 | 0.58 | +3.4% (1.8) | 6.5% |
| Stocks closest to their 52-week high (gross) | +10.5% | +10.4% | 10.3% | 1.02 [0.53, 1.59] | 1.63 | -19% | 60% | 4.24 | 0.58 | +5.0% (2.6) | 6.4% |
| Stocks furthest below it (gross) | +8.7% | +5.0% | 28.1% | 0.31 [-0.16, 0.79] | 0.30 | -50% | 52% | 1.20 | 1.66 | -7.0% (-1.8) | 15.6% |
| EW universe | +9.5% | +8.8% | 14.2% | 0.67 [0.19, 1.26] | 0.94 | -30% | 58% | 2.84 | 1.00 | – | 8.8% |
| Size-weighted universe | +8.5% | +7.9% | 12.9% | 0.66 [0.17, 1.26] | 0.92 | -28% | 62% | 2.74 | 0.84 | +0.6% (0.3) | 7.9% |

**DK (OMXC25, point-in-time)**, median 20 names, 3 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | +6.1% | +4.7% | 17.1% | 0.36 [-0.08, 0.82] | 0.43 | -28% | 53% | 1.56 | -0.39 | +11.0% (3.0) | 9.3% |
| Long-only (net) | +17.0% | +17.1% | 14.6% | 1.16 [0.63, 1.70] | 2.18 | -31% | 63% | 4.40 | 0.81 | +6.8% (3.8) | 7.0% |
| Stocks closest to their 52-week high (gross) | +17.7% | +18.0% | 14.7% | 1.21 [0.67, 1.76] | 2.31 | -30% | 63% | 4.57 | 0.81 | +7.5% (4.2) | 7.0% |
| Stocks furthest below it (gross) | +9.6% | +7.7% | 20.9% | 0.46 [-0.06, 1.07] | 0.55 | -44% | 59% | 1.72 | 1.21 | -5.5% (-2.2) | 12.4% |
| EW universe | +12.6% | +12.0% | 15.2% | 0.83 [0.31, 1.44] | 1.27 | -33% | 66% | 3.31 | 1.00 | – | 8.8% |
| Size-weighted universe | +11.1% | +10.2% | 16.4% | 0.68 [0.11, 1.33] | 0.94 | -40% | 62% | 2.55 | 0.93 | -0.6% (-0.2) | 10.7% |

**SCANDI (OMXC25 + OMXS30 + OMXH25, point-in-time)**, median 72 names, 5 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -1.7% | -2.9% | 15.9% | -0.11 [-0.58, 0.37] | -0.25 | -55% | 53% | -0.42 | -0.59 | +5.7% (1.8) | 9.3% |
| Long-only (net) | +13.1% | +13.1% | 12.5% | 1.05 [0.53, 1.62] | 1.79 | -23% | 66% | 4.24 | 0.76 | +3.6% (2.4) | 6.6% |
| Stocks closest to their 52-week high (gross) | +14.3% | +14.3% | 12.5% | 1.14 [0.62, 1.72] | 2.00 | -22% | 67% | 4.58 | 0.76 | +4.7% (3.2) | 6.5% |
| Stocks furthest below it (gross) | +13.4% | +11.8% | 21.3% | 0.63 [0.15, 1.16] | 0.90 | -44% | 59% | 2.55 | 1.35 | -3.6% (-1.5) | 12.3% |
| EW universe | +12.5% | +12.2% | 14.2% | 0.89 [0.37, 1.51] | 1.38 | -29% | 66% | 3.61 | 1.00 | – | 8.4% |
| Size-weighted universe | +11.4% | +11.0% | 13.5% | 0.84 [0.37, 1.41] | 1.32 | -26% | 63% | 3.59 | 0.90 | +0.1% (0.0) | 8.1% |

**World (US + UK + EU, point-in-time)**, median 1098 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -1.7% | -4.2% | 22.0% | -0.08 [-0.53, 0.40] | -0.24 | -64% | 53% | -0.30 | -0.92 | +8.7% (2.4) | 16.5% |
| Long-only (net) | +8.8% | +8.3% | 12.0% | 0.73 [0.28, 1.27] | 1.09 | -21% | 63% | 3.35 | 0.64 | +1.6% (1.1) | 7.6% |
| Stocks closest to their 52-week high (gross) | +10.4% | +10.2% | 12.0% | 0.87 [0.41, 1.43] | 1.36 | -20% | 63% | 3.97 | 0.64 | +3.2% (2.3) | 7.4% |
| Stocks furthest below it (gross) | +8.9% | +5.3% | 27.6% | 0.32 [-0.13, 0.81] | 0.31 | -47% | 53% | 1.29 | 1.57 | -8.6% (-3.2) | 14.9% |
| EW universe | +11.2% | +10.4% | 16.0% | 0.70 [0.24, 1.27] | 1.01 | -30% | 63% | 3.04 | 1.00 | – | 9.7% |
| Size-weighted universe | +11.1% | +10.4% | 14.8% | 0.75 [0.28, 1.32] | 1.12 | -28% | 61% | 3.22 | 0.91 | +0.9% (1.0) | 8.9% |

*Sharpe CI: stationary bootstrap (mean block 6 months, 5,000 draws). Max drawdown on monthly returns.*

**Calendar-year returns, L/S (net)**

| Year | US | EU | UK | DK | SCANDI | World |
|---|---|---|---|---|---|---|
| 2013 | -1.3% | -4.3% | +18.5% | -2.9% | +8.6% | +4.0% |
| 2014 | +3.6% | +51.5% | -3.8% | +8.7% | +11.8% | +17.2% |
| 2015 | +24.7% | +47.2% | +22.1% | +10.2% | +8.4% | +20.6% |
| 2016 | -33.2% | -11.7% | -48.3% | -20.4% | -18.8% | -28.9% |
| 2017 | +4.6% | -8.5% | +0.7% | +7.1% | -0.5% | +0.3% |
| 2018 | +6.9% | +9.9% | -9.0% | +7.6% | +9.4% | -1.4% |
| 2019 | -21.8% | -13.7% | -0.1% | +11.3% | -22.7% | -10.9% |
| 2020 | -27.3% | -0.9% | -24.1% | +10.2% | -20.3% | -20.9% |
| 2021 | -24.4% | +3.3% | -10.4% | +0.9% | -11.4% | -12.7% |
| 2022 | +8.6% | +0.3% | +38.8% | +10.2% | +12.1% | +10.8% |
| 2023 | -22.9% | +5.3% | -13.2% | -15.5% | -14.0% | -19.1% |
| 2024 | +13.2% | +8.6% | -0.6% | +8.8% | +9.0% | +8.5% |
| 2025 | -12.3% | +31.9% | +24.6% | +31.8% | +18.0% | +3.4% |
| 2026 | -12.8% | +9.3% | -18.8% | +6.2% | -15.3% | -12.9% |

**Calendar-year returns, long-only (net)**

| Year | US | EU | UK | DK | SCANDI | World |
|---|---|---|---|---|---|---|
| 2013 | +26.2% | +22.1% | +16.0% | +41.0% | +34.6% | +26.7% |
| 2014 | +14.5% | +10.0% | +4.9% | +20.0% | +12.4% | +6.9% |
| 2015 | -1.8% | +16.5% | +12.6% | +24.3% | +30.1% | -2.1% |
| 2016 | +4.2% | +13.6% | +0.1% | -0.8% | +19.0% | +1.5% |
| 2017 | +11.1% | +5.2% | +17.5% | +25.6% | +18.4% | +19.2% |
| 2018 | -1.9% | +4.5% | -11.5% | -3.1% | -0.6% | -9.8% |
| 2019 | +15.6% | +14.9% | +7.5% | +33.0% | +15.3% | +17.4% |
| 2020 | +12.2% | +10.2% | +9.4% | +53.5% | +14.5% | +14.2% |
| 2021 | +19.9% | +26.2% | +16.4% | +19.7% | +11.0% | +15.7% |
| 2022 | -11.9% | -12.5% | -1.0% | -12.3% | -8.7% | -12.4% |
| 2023 | +0.3% | +17.6% | +7.7% | +6.5% | +2.9% | +4.6% |
| 2024 | +15.0% | +2.6% | +9.2% | +9.2% | +5.0% | +9.6% |
| 2025 | +6.6% | +43.1% | +31.4% | +23.3% | +25.1% | +25.2% |
| 2026 | +5.9% | +19.7% | +3.5% | +10.1% | +6.6% | +5.2% |

### B. Trading record and current book

The rebalance log per universe is in `results/xs_FS09_record_<universe>.csv` (names per leg, turnover, leg returns, gross and net L/S).

| Universe | Rebalances | Names long / short | Turnover long leg / month | Turnover short leg / month | L/S months positive | Worst L/S month | When |
|---|---|---|---|---|---|---|---|
| US | 163 | 51 / 50 | 71% | 24% | 50% | -30.9% | 2020-11 |
| EU | 163 | 28 / 27 | 65% | 21% | 55% | -33.2% | 2020-11 |
| UK | 163 | 33 / 32 | 67% | 24% | 55% | -43.7% | 2020-11 |
| DK | 163 | 7 / 6 | 29% | 21% | 53% | -11.8% | 2023-11 |
| SCANDI | 163 | 15 / 14 | 47% | 23% | 53% | -12.0% | 2020-11 |
| World | 163 | 110 / 109 | 70% | 23% | 53% | -36.1% | 2020-11 |

**Current book** (signal at 31 August 2026; first 8 names per leg)

| Universe | Long: stocks closest to their 52-week high | Short: stocks furthest below it |
|---|---|---|
| US | VLO, PSX, SLB, CRWD, MPC, GEN, TECH, PFE | TTD, CSGP, FISV, PODD, APP, BLDR, BSX, ORCL |
| EU | ASRNL.AS, SKF-B.ST, RAND.AS, PUIG.MC, PZU.WA, KESKOB.HE, JYSK.CO, DSFIR.AS | ONTEX.BR, FCT.MI, AVIO.MI, STLAM.MI, AGFB.BR, STLAP.PA, NYR.BR, UMG.AS |
| UK | ASL.L, RS1.L, ATYM.L, HAS.L, GCP.L, AAL.L, VCT.L, INVP.L | AML.L, VTY.L, CWR.L, TEP.L, RPI.L, DATA.L, OXB.L, SMWH.L |
| DK | JYSK.CO, NDA-DK.CO, NSIS-B.CO, PNDORA.CO, VWS.CO, DANSKE.CO, ISS.CO, DEMANT.CO | ZEAL.CO, AMBU-B.CO, ORSTED.CO, RBREW.CO, DSV.CO, COLO-B.CO, NOVO-B.CO, GN.CO |
| SCANDI | KESKOB.HE, JYSK.CO, SKF-B.ST, NDA-SE.ST, NDA-DK.CO, NSIS-B.CO, NDA-FI.HE, SHB-A.ST | NOKIA.HE, ORSTED.CO, RBREW.CO, AMBU-B.CO, QTCOM.HE, WRT1V.HE, ERIC-B.ST, COLO-B.CO |

### C. Classification: where does it fit?

| Dimension | 52-week high |
|---|---|
| Series family | **Momentum & trend** |
| Academic style | Anchoring momentum |
| Signal | Price only (daily total returns) |
| Cross-section vs time series | **Cross-sectional**: stocks ranked against each other each month |
| Horizon and turnover | One month; 83% of the two legs replaced monthly |
| Market exposure | L/S beta -1.08 to -0.39 |
| Payoff shape | Treynor–Mazuy γ -3.81 to 0.59 (t -4.1 to 0.7); worst 10% of market months +4.0% to +5.9% a month, best 10% -10.1% to -2.5% |
| Nearest factor theme | momentum (2 of 6 universes), WML (2 of 6 universes) |
| Nearest library signals (returns) | 55-day breakout (6 universes), Momentum 12-1 (5 universes), MIN5 (4 universes) |
| Economic rationale | Anchoring: traders use the 52-week high as a reference and are reluctant to bid prices above it, so good news is absorbed slowly (George & Hwang 2004). |
| Publication | George & Hwang 2004 |
| Where it fits | In the **momentum** cluster of the library; with some information beyond its neighbours. |

![Classification map](../figures/battery_map.png)

### D. 360° view

The signal among the 19 price signals of the shared library (`code/library.py`), on the same universes and months (equal-weighted top minus bottom quantile, gross). Its natural mirror here is **Above 52-week low**.

| Signal (top minus bottom, raw sign) | Cluster | Likeness: stocks | Likeness: returns | Raw L/S, avg of 6 | CAPM alpha range | Universes alpha t ≥ +2 / ≤ −2 |
|---|---|---|---|---|---|---|
| Near 52-week high **(this strategy)** | momentum | +1.00 | +1.00 | +3.8% | +8.6% to +22.5% | 6 / 0 |
| 55-day breakout | momentum | +0.73 | +0.83 | +1.6% | +4.3% to +13.5% | 4 / 0 |
| Momentum 12-1 | momentum | +0.59 | +0.80 | +7.2% | +4.9% to +19.7% | 5 / 0 |
| MIN5 | low risk | +0.58 | +0.79 | -0.9% | +2.0% to +13.4% | 4 / 0 |
| Volatility | low risk | -0.48 | -0.78 | +0.9% | -13.3% to -7.9% | 0 / 5 |
| MIN (worst day) | low risk | +0.49 | +0.74 | -0.6% | +3.1% to +10.8% | 4 / 0 |
| Volatility (252 days) | low risk | -0.44 | -0.74 | +2.4% | -11.9% to -4.8% | 0 / 3 |
| Range (MAX−MIN) | low risk | -0.39 | -0.73 | -0.7% | -14.9% to -4.8% | 0 / 4 |
| Beta | low risk | -0.29 | -0.69 | +4.6% | -12.6% to -4.2% | 0 / 4 |
| Idiosyncratic vol | low risk | -0.37 | -0.62 | -3.5% | -15.2% to -4.8% | 0 / 4 |
| MAX (best day) | low risk | -0.18 | -0.62 | -0.0% | -13.4% to -2.0% | 0 / 2 |
| MAX5 | low risk | -0.19 | -0.58 | +0.7% | -10.3% to -3.5% | 0 / 2 |
| Last month return | short-term reversal | +0.43 | +0.52 | +1.8% | -3.5% to +11.5% | 2 / 0 |
| Above 52-week low (mirror) | momentum | +0.51 | +0.46 | +7.6% | +5.1% to +14.3% | 4 / 0 |
| Residual momentum | momentum | +0.30 | +0.46 | +6.6% | +8.2% to +12.2% | 6 / 0 |
| Size | size | +0.11 | +0.35 | +0.4% | -3.5% to +9.9% | 1 / 0 |
| Net tail (MAX+MIN) | tail direction | +0.24 | +0.18 | -1.2% | -5.1% to +4.7% | 0 / 0 |
| Same-month seasonality | seasonality | +0.01 | +0.11 | -1.9% | -9.4% to +6.2% | 0 / 1 |
| Skewness | tail direction | +0.13 | -0.03 | -0.4% | -5.9% to +3.9% | 0 / 1 |

![360 map](../figures/xs_FS09_map.png)

**Spanning.** Regressing the L/S on its five closest library neighbours (by return correlation) and the market:

| Universe | Alpha after neighbours / yr | t | R² | Neighbours with &#124;t&#124; ≥ 2 |
|---|---|---|---|---|
| US | -1.2% | -1.03 | 0.95 | 55-day breakout +0.53 (+7.1), Momentum 12-1 +0.41 (+12.5), Volatility -0.23 (-6.3) |
| EU | +4.3% | 3.11 | 0.93 | 55-day breakout +0.34 (+7.9), MIN5 +0.19 (+3.5), Momentum 12-1 +0.44 (+13.4), Volatility -0.24 (-2.9) |
| UK | +0.8% | 0.29 | 0.89 | 55-day breakout +0.59 (+6.8), Volatility -0.24 (-2.2), Range -0.28 (-3.0) |
| DK | +1.8% | 0.76 | 0.74 | Momentum 12-1 +0.36 (+4.8), 55-day breakout +0.32 (+4.4), Volatility -0.33 (-4.1), Above 52-week low +0.19 (+2.2) |
| SCANDI | +2.8% | 1.41 | 0.83 | Momentum 12-1 +0.49 (+12.0), 55-day breakout +0.31 (+5.5), MIN5 +0.14 (+2.1) |
| World | -0.6% | -0.68 | 0.97 | 55-day breakout +0.50 (+9.2), Momentum 12-1 +0.44 (+14.4), Volatility -0.16 (-3.8) |

![Double sort](../figures/xs_FS09_dsort.png)

Holding Above 52-week low fixed (down a column), moving from low to high Near 52-week high changes the return by +0.8, -0.1 and +1.2 points a year; holding Near 52-week high fixed (along a row), moving from low to high Above 52-week low changes it by +2.9, +6.0 and +3.3.
**Market direction.** Top-minus-bottom return in rising vs falling market months (six-universe average): -16% vs +38% a year. **Horizon:** the gross spread at 1, 2, 3 and 6 months after formation averages +3.8%, +3.4%, +3.9%, +0.1% a year.

The full library, with the CAPM alpha of every signal in every universe:

![Library alpha grid](../figures/lib_alpha.png)


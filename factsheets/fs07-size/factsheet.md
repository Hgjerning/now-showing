# FACTSHEET FS07 · Size

### Do smaller companies beat bigger ones?

*Henrik Gjerning · Rude Investment Consulting · Project 10 sidebar: strategy factsheets · data to 31 August 2026*

> **What changed on 2 October 2026.** Two corrections, both to the universe of stocks, and every number below is re-run on them.
> (1) **US:** the universe is now the actual S&P 500 members at each month-end. Until now it was the 500 largest of every
> company that was *ever* in the index 2012–2026, which includes later winners before they joined.
> (2) **UK and EU:** the price panels now include the index members that stopped trading (UK coverage of members 71% → 92%,
> EU 81% → 89%); before, most of them had no prices. SCANDI stays as registered (OMXC25 + OMXS30 + OMXH25).
> Registered verdicts are unchanged; where a corrected number crosses a gate, the text says so.
> Comparison and method: `FACTSHEETS_RERUN_2026-10-02.md`.

> **US, 1999–2012 (pre-registered second period, run 2 October 2026).** The same rules on Sharadar's point-in-time S&P
> 500 with delisted stocks, 1999–2012, a period this factsheet was not built on. L/S net: t +1.88 (2013–2026: -0.55), no
> 2013–2026 effect to test. Long-only alpha vs the equal-weight universe: +1.3% a year, t +0.39 (2013–2026: -2.66),
> reversed. Registered verdicts are unchanged. Pre-registration, method and every result: `PREREG_US_1999_2012.md`.


> **What changed on 3 October 2026.** The European price panels (UK, EU, SCANDI, DK) included 275 stocks priced only from EODHD, the source
> used for members that stopped trading. They now pass the vendor-glitch filter first (fake weekend prints, one-day spikes
> that reverse, pence/pound flips, mis-printed last prices); three series are dropped (TIFS.L, WTAN.L, SCV-B.ST).
> Every number below is re-run. Registered verdicts are unchanged. **UK long-only alpha t 3.88 (was 4.07): still past this factsheet's gate, no longer past the programme-wide Bonferroni bar.**
> Comparison: `planning/RECHECK_2026-10-03_EODHD_CLEAN.md`.

<div class="kf" markdown="0">
<div><b>Strategy</b>Size premium (Fama-French SMB)</div>
<div><b>Origin</b>Banz (1981)</div>
<div><b>Family</b>Size</div>
<div><b>Universes</b>US · EU · UK · DK · SCANDI · World (point-in-time)</div>
<div><b>Backtest</b>Feb 2013 – Aug 2026, monthly, net of costs</div>
<div><b>Books</b>Long/short and long-only (smallest names in the universe)</div>
<div><b>Rebalance</b>Monthly</div>
<div><b>Status</b>Registered gate |t| &gt; 2.87 over 12 cells; every cell in the programme trial ledger</div>
</div>

> **The claim.** Small companies earn higher returns than large ones. Banz (1981) found it in US stocks 1936–1975; it became Fama & French's SMB factor, but has been weak since the early 1980s unless junk stocks are controlled for (Asness et al. 2018). **What we find, 2013–2026, point-in-time universes, after costs:** the long/short earned -5.7% to +3.6% a year and was positive in 2 of the six; no universe passes the 2.87 gate. The long-only book (smallest names in the universe) had a higher Sharpe than the equal-weight universe in 1 of the six (UK), with alphas of -6.2% to +6.1%, passing the gate in UK. **What goes wrong (§9):** the main drags are a weaker second half (2020–26). None of the pre-declared fixes passes the gate in both windows. **Classification (appendix C):** Size; its returns sit closest to the momentum cluster of the signal library. **360° view (appendix D):** nearest neighbours Near 52-week high, Momentum 12-1; after those neighbours and the market, nothing is left (alpha |t| < 2 everywhere): the signal is redundant.

*Layout revised 2 October 2026 (verdict and scorecard, Sharpe anatomy, fit with the other strategies; detail moved to the appendix). No number changed.*

## 1. Verdict and scorecard

> **Verdict.** Of the 12 registered cells (two books × six universes), **1 pass** the |t| > 2.87 gate (long-only UK). Programme-wide (825 trials, |t| > 4.01): nothing survives. US 1999–2012, a period the factsheet was not built on: L/S t +1.88, long-only alpha t +0.39.

| Universe | L/S t | L/S Sharpe | Long-only alpha t | Long-only Sharpe vs equal-weight | Long-only max DD |
|---|---|---|---|---|---|
| US | -0.55 | -0.13 | -2.66 | 0.53 vs 0.85 | -45% |
| EU | -1.62 | -0.49 | -2.03 | 0.34 vs 0.74 | -33% |
| UK | +1.34 | 0.36 | +3.88 ✔ | 1.04 vs 0.67 | -25% |
| DK | -0.23 | -0.06 | -0.23 | 0.71 vs 0.83 | -38% |
| SCANDI | +0.04 | 0.01 | -0.66 | 0.73 vs 0.89 | -29% |
| World | -0.51 | -0.13 | -1.33 | 0.57 vs 0.70 | -38% |
| US 1999–2012 | +1.88 | 0.55 | +0.39 | 0.49 vs 0.49 | – |
*✔ passes the 2.87 gate (Bonferroni over 12 cells); ✖ significantly negative. 2013–2026 unless stated.*

## 2. Headline performance

| Universe | Names / groups | L/S return / yr | L/S t | L/S CAPM alpha (t) | L/S beta | Long-only CAGR | Long-only Sharpe | Long-only max DD | EW CAGR | EW Sharpe | Size-weighted CAGR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| US | 499 / 10 | -2.2% | -0.55 | -10.4% (-2.8) | 0.62 | +10.2% | 0.53 | -45% | +12.7% | 0.85 | +14.9% |
| EU | 268 / 10 | -5.7% | -1.62 | -7.0% (-1.8) | 0.12 | +4.3% | 0.34 | -33% | +10.0% | 0.74 | +10.2% |
| UK | 333 / 10 | +3.6% | 1.34 | +2.5% (0.8) | 0.12 | +14.4% | 1.04 | -25% | +8.8% | 0.67 | +7.9% |
| DK | 20 / 3 | -0.8% | -0.23 | -1.8% (-0.5) | 0.08 | +11.7% | 0.71 | -38% | +12.1% | 0.83 | +10.2% |
| SCANDI | 72 / 5 | +0.1% | 0.04 | -2.2% (-0.8) | 0.18 | +11.8% | 0.73 | -29% | +12.2% | 0.89 | +11.0% |
| World | 1097 / 10 | -1.2% | -0.51 | -4.7% (-2.1) | 0.31 | +9.6% | 0.57 | -38% | +10.4% | 0.70 | +10.4% |

*Monthly, local currency (World in USD). L/S = equal-weighted smallest names in the universe minus largest names, net of 10 bp per side on turnover, a size-tiered borrow fee on the short leg and, where the book is net long cash, financing at the USD risk-free rate + 0.5%. Newey-West t (6 lags). CAPM vs the equal-weight universe. Size-weighted universe = market-cap weights in the US, traded-value weights elsewhere (a proxy for the index).*

![Growth](../figures/xs_FS07_growth.png)

**Read with care.** A long/short book with a negative beta shows a large CAPM alpha in a rising market. The factor-model alpha in section 7, after momentum, value and the other themes, is the better guide: here the L/S CAPM alpha ranges -10.4% to +2.5% and the factor alpha -6.3% to +4.8%.

## 3. Where the Sharpe comes from

Sharpe = annual return ÷ annual volatility. The return splits into the part the market explains (beta × market return) and the rest (alpha, net of costs); the volatility into the market's share and the strategy's own. The last column is the Sharpe the book would have with its market exposure hedged out (before hedging costs).

| Universe | Book | Return / yr | = market part | + alpha | Costs / yr (inside the return) | Volatility | of which market | Sharpe | Sharpe, market hedged |
|---|---|---|---|---|---|---|---|---|---|
| US | L/S | -2.2% | +8.2% | -10.4% | -0.6% | 16.4% | 9.7% | -0.13 | -0.79 |
| US | Long-only | +12.6% | +18.7% | -6.1% | – | 23.9% | 22.1% | 0.53 | -0.66 |
| EU | L/S | -4.3% | +1.8% | -6.1% | -0.5% | 11.8% | 2.3% | -0.37 | -0.53 |
| EU | Long-only | +6.9% | +11.1% | -4.2% | – | 16.9% | 14.9% | 0.41 | -0.52 |
| UK | L/S | +4.3% | +1.2% | +3.1% | -0.7% | 9.9% | 1.8% | 0.43 | 0.32 |
| UK | Long-only | +14.8% | +8.5% | +6.3% | – | 13.9% | 12.6% | 1.06 | 1.06 |
| DK | L/S | -0.8% | +1.0% | -1.8% | -0.6% | 13.7% | 1.2% | -0.06 | -0.13 |
| DK | Long-only | +12.7% | +13.2% | -0.5% | – | 17.8% | 16.0% | 0.71 | -0.07 |
| SCANDI | L/S | -0.1% | +2.4% | -2.5% | -0.5% | 11.0% | 2.7% | -0.01 | -0.23 |
| SCANDI | Long-only | +12.6% | +14.1% | -1.5% | – | 17.6% | 15.9% | 0.71 | -0.20 |
| World | L/S | -0.9% | +3.7% | -4.5% | -0.6% | 9.3% | 5.2% | -0.10 | -0.59 |
| World | Long-only | +11.3% | +13.3% | -1.9% | – | 19.6% | 18.8% | 0.58 | -0.35 |
*Monthly, 2013–2026, market = equal-weight universe. Interactive version: the Strategy Cockpit.*

![Growth, drawdown and rolling Sharpe](../figures/xs_FS07_panel.png)

## 4. How it fits next to the market and the other strategies

A long/short book improves a market portfolio when its own Sharpe beats the hurdle: its correlation with the market × the market's Sharpe. A negative correlation makes the hurdle negative, so even a book with a small positive Sharpe diversifies; the size of the gain still depends on that Sharpe.

| Universe | Corr. with market | Avg corr. with the other strategies | Most similar strategy | Market Sharpe | Hurdle Sharpe | This L/S Sharpe | Verdict | L/S in the worst 10% of market months | Market in those months |
|---|---|---|---|---|---|---|---|---|---|
| US | +0.59 | -0.29 | 52-week high (-0.79) | 0.85 | +0.50 | -0.13 | dilutes | -3.2% | -7.3% |
| EU | +0.20 | -0.17 | Low volatility (-0.37) | 0.75 | +0.15 | -0.37 | dilutes | -0.7% | -6.5% |
| UK | +0.18 | +0.03 | Same-month seasonality (+0.28) | 0.68 | +0.12 | 0.43 | adds | -1.6% | -6.6% |
| DK | +0.09 | +0.02 | Buy at the 52-week low (+0.30) | 0.83 | +0.07 | -0.06 | dilutes | -1.2% | -7.2% |
| SCANDI | +0.25 | -0.05 | Low volatility (-0.32) | 0.89 | +0.22 | -0.01 | dilutes | -1.7% | -6.9% |
| World | +0.56 | -0.29 | 52-week high (-0.70) | 0.71 | +0.39 | -0.10 | dilutes | -1.9% | -7.5% |
*Long/short (net), monthly, 2013–2026; market = equal-weight universe; other strategies = the long/short books of FS01–FS12. The Strategy Cockpit lets you build books of several strategies.*

## 5. Strategy description

Small companies earn higher returns than large ones. Banz (1981) found it in US stocks 1936–1975; it became Fama & French's SMB factor, but has been weak since the early 1980s unless junk stocks are controlled for (Asness et al. 2018).

**Why it might work.** Risk (distress, illiquidity; Fama & French 1993) or mispricing; much of the historical premium came from the smallest, least liquid stocks and January.

| Rule | Original (Banz (1981)) | This factsheet |
|---|---|---|
| Signal | Market capitalisation | US: market cap (Sharadar). Elsewhere: 63-day average traded value (price × volume), a proxy |
| Portfolio | Size deciles or SMB (2×3) | Extreme quantile L/S within the universe, monthly |
| Weighting | Value weighted | Equal weighted |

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

- **Data gap:** No shares outstanding outside the US: size is proxied by traded value, which also measures liquidity and turnover.
- **Data gap:** The universes are blue chips; the classic size premium lives in micro and small caps, which are excluded by construction.

### Signal creation

SIZE<sub>i,t</sub> = log market cap (US) or log 63-day average traded value (elsewhere) at month-end t; World ranks within each region first. Signals use only information up to month-end t and are traded in month t+1. Eligibility: in the point-in-time universe on any of the last five trading days of month t.

### Model build

- Sort eligible stocks into equal-count groups (deciles ≥ 100 names, quintiles 50–99, terciles < 50; fixed per universe).
- **Long/short** = smallest names in the universe minus largest names; **long-only** = smallest names in the universe; benchmarks: equal-weight universe and size-weighted universe.
- Equal weights within each leg, rebalanced monthly.
- Costs: 10 bp per side on the one-way turnover of each leg; short-leg borrow fee 0.25% / 0.75% / 2% a year by size tier (largest 50% / next 30% / smallest 20% of the universe, `code/borrow.py`); net long cash financed at the USD risk-free rate + 0.5%. Code: `code/xs.py` (engine), `code/analyse_xs.py`, `code/build_xs.py`.

## 7. Risk and factor attribution

JKP 7 themes (US, UK, DK, World) or French Europe 5F + WML (EU, SCANDI); Newey-West t, 6 lags.

**Long/short**

| Universe | Factor model | Alpha / yr | t(alpha) | R² | Loadings with &#124;t&#124; ≥ 2 (t) |
|---|---|---|---|---|---|
| US | JKP USA 7 themes | -2.6% | -1.12 | 0.78 | mkt +0.22 (+3.8), size +0.44 (+3.6), value +0.75 (+6.7), momentum -0.22 (-2.5), low_risk -0.37 (-2.3), quality -0.62 (-4.1) |
| EU | French Europe 5F + WML | -6.3% | -2.07 | 0.21 | SMB +0.50 (+3.6), HML +0.37 (+2.3) |
| UK | JKP GBR 7 themes | +4.8% | 2.10 | 0.40 | size +0.98 (+7.6), value -0.46 (-3.3) |
| DK | JKP DNK 7 themes | -1.9% | -0.52 | 0.15 | size +0.53 (+3.0), low_risk +0.32 (+2.3) |
| SCANDI | French Europe 5F + WML | -0.6% | -0.24 | 0.10 | SMB +0.46 (+2.4) |
| World | JKP World 7 themes | -5.6% | -2.73 | 0.59 | mkt +0.11 (+3.1), size +0.59 (+4.8), value +0.43 (+4.1), short_term_reversal +0.34 (+2.2) |

**Long-only**

| Universe | Factor model | Alpha / yr | t(alpha) | R² | Loadings with &#124;t&#124; ≥ 2 (t) |
|---|---|---|---|---|---|
| US | JKP USA 7 themes | +2.1% | 1.16 | 0.94 | mkt +1.07 (+23.7), value +0.69 (+7.1), momentum -0.25 (-4.9), low_risk -0.33 (-2.3), quality -0.40 (-2.7), short_term_reversal +0.41 (+2.2) |
| EU | French Europe 5F + WML | -0.2% | -0.10 | 0.63 | Mkt-RF +0.70 (+10.2), HML +0.45 (+2.9) |
| UK | JKP GBR 7 themes | +10.8% | 4.37 | 0.70 | mkt +0.51 (+8.7), size +0.31 (+2.8), low_risk -0.36 (-2.7) |
| DK | JKP DNK 7 themes | +4.1% | 1.05 | 0.61 | mkt +0.77 (+9.8), momentum -0.20 (-2.2) |
| SCANDI | French Europe 5F + WML | +7.2% | 2.41 | 0.51 | Mkt-RF +0.76 (+9.0) |
| World | JKP World 7 themes | +2.6% | 1.10 | 0.87 | mkt +0.77 (+14.4), size +0.29 (+2.8), value +0.51 (+4.4), low_risk -0.22 (-2.1) |

## 8. Statistical detail

- **Gate:** |t| > 2.87 (2 books × 6 universes, Bonferroni 0.05/12, two-sided).
- **L/S mean:** positive in 2 of the six; passes in 0 of 6.
- **L/S CAPM alpha:** -10.4% to +2.5%, |t| past the gate in 0 of 6.
- **Long-only:** Sharpe above the equal-weight universe in 1 of the six; alpha -6.2% to +6.1%, passing in 1 of 6.
- **Probabilistic Sharpe** of the L/S, P(true Sharpe > 0): US 0.31, EU 0.04, UK 0.91, DK 0.42, SCANDI 0.51, World 0.32.
- **Publication decay:** gross L/S -8.1% to +12.8% a year in 2013–19 against -4.4% to -1.2% in 2020–26.

## 9. What goes wrong, and how to fix it

**Method.** Diagnose on the design window (2013–2019); apply the same pre-declared fix ladder used for every sort strategy in FS03–FS12; judge on the holdout (Jan 2020 – Aug 2026) with a pooled six-universe paired bootstrap of the Sharpe difference against the previous step. 25 fix trials across FS03–FS12, gate p < 0.0020.

### 9.1 Diagnosis (design window 2013–2019)

| Universe | L/S gross / yr | Beta | Beta drag / yr | CAPM alpha (gross) | Costs / yr | Long leg vs EW / yr | EW vs short leg / yr | Turnover / month | Worst months |
|---|---|---|---|---|---|---|---|---|---|
| US | -0.9% | 0.53 | +6.9% | -7.8% | -0.3% | -0.9% | +0.1% | 14% | 2019-08 -10%, 2015-07 -6%, 2015-12 -6% |
| EU | -8.1% | 0.04 | +0.5% | -8.5% | -0.3% | -6.6% | -1.5% | 14% | 2014-05 -7%, 2014-10 -6%, 2019-02 -6% |
| UK | +12.8% | -0.22 | -2.6% | +15.3% | -0.4% | +8.9% | +3.9% | 17% | 2016-10 -4%, 2018-04 -4%, 2014-02 -3% |
| DK | +0.8% | -0.08 | -1.2% | +2.0% | -0.3% | -0.6% | +1.4% | 15% | 2015-02 -8%, 2014-02 -7%, 2014-05 -7% |
| SCANDI | +3.1% | 0.16 | +2.5% | +0.6% | -0.2% | -0.4% | +3.5% | 8% | 2013-10 -4%, 2014-03 -4%, 2017-07 -4% |
| World | +1.2% | 0.22 | +2.3% | -1.2% | -0.3% | -0.1% | +1.2% | 14% | 2019-08 -4%, 2015-07 -3%, 2014-11 -3% |

On average across the six universes the gross spread was +1.5% a year, of which the market exposure (beta +0.11) contributed +1.4%; the beta-adjusted spread (CAPM alpha) was +0.1%. Costs took 0.3% a year at 13% monthly turnover across both legs. The long leg beat the universe by +0.1% and the short leg lagged it by +1.4% a year, so most of the spread comes from the short side. Holding longer does not change the picture much: the gross spread 2, 3 and 6 months after formation averages +0.6%, +0.4%, -0.6% a year.

### 9.2 The fix ladder

X0 baseline → X1 **beta-neutral legs** (each leg scaled by 1/its ex-ante beta) → X2 **+ turnover buffer** (enter the extreme 1/q, keep a name until it leaves the extreme 3/q) → X3 **+ volatility targeting** (scale the L/S to 10% a year using its trailing 6-month volatility, lagged; Barroso & Santa-Clara 2015; Moreira & Muir 2017).

| Step | Design Sharpe (avg) | Δ design (p) | Holdout Sharpe (book) | Δ holdout (p) | Universes improved | Holdout return / yr | Holdout max DD | Holdout alpha vs EW (t) | Costs / yr |
|---|---|---|---|---|---|---|---|---|---|
| X0 baseline | 0.10 | – | -0.35 | – | – | -3.0% | -27% | -6.0% (-2.0) | 0.3% |
| X1 beta-neutral legs | 0.17 | +0.26 (p 0.035) | -0.65 | -0.30 (p 0.994) | 1 of 6 | -5.3% | -34% | -7.2% (-2.3) | 0.4% |
| X2 + turnover buffer | 0.30 | +0.26 (p 0.062) | -0.26 | +0.39 (p 0.016) | 5 of 6 | -1.6% | -18% | -2.6% (-1.2) | 0.1% |
| X3 + volatility targeting | 0.27 | -0.26 (p 0.762) | -0.37 | -0.11 (p 0.888) | 1 of 6 | -2.9% | -23% | -4.6% (-1.5) | 0.1% |

*✔ = passes the gate in the holdout. Design Sharpe = average across universes; tests and holdout columns use the six-universe equal-weighted book.*

![Ladder](../figures/xs_FS07_ladder.png)

- **X1 beta-neutral legs:** +0.26 design, -0.30 holdout; helps in one window and hurts in the other: not reliable.
- **X2 + turnover buffer:** +0.26 design, +0.39 holdout; helps in both windows but does not pass the gate.
- **X3 + volatility targeting:** -0.26 design, -0.11 holdout; hurts in both windows.

**Where it ends:** holdout Sharpe -0.35 → -0.37, return -3.0% → -2.9% a year (six-universe book).

## 10. Caveats

1. **Residual survivorship.** Point-in-time membership everywhere, but 9–25% of member-quarters outside the US have no price (mostly delisted names); long books are flattered and short books penalised by an unknown amount.
2. **Currency.** Local currency; World sums local-currency returns without conversion.
3. **Equal weighting and flat trading costs.** 10 bp per side for every stock and a size-tiered borrow fee, but no market impact; blue-chip universes only.
4. **Data gap.** No shares outstanding outside the US: size is proxied by traded value, which also measures liquidity and turnover.
5. **Data gap.** The universes are blue chips; the classic size premium lives in micro and small caps, which are excluded by construction.
6. **Trials.** Every gated cell is in the factsheet trial ledger; the fix ladder is counted inside FS03–FS12 (25 trials).

## 11. Academic references

- Banz, R. (1981). The relationship between return and market value of common stocks. *Journal of Financial Economics*, 9(1), 3–18.
- Fama, E. & French, K. (1993). Common risk factors in the returns on stocks and bonds. *Journal of Financial Economics*, 33(1), 3–56.
- van Dijk, M. (2011). Is size dead? A review of the size effect in equity returns. *Journal of Banking & Finance*, 35(12), 3263–3274.
- Asness, C., Frazzini, A., Israel, R., Moskowitz, T. & Pedersen, L. H. (2018). Size matters, if you control your junk. *Journal of Financial Economics*, 129(3), 479–509.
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

`code/data.py` → `signals.py`, `signals2.py`, `library.py` → `xs.py` + `analyse_xs.py FS07` → `build_xs.py FS07`. Metrics use Project1 `InvestmentLibrary`. Licensed and cached prices are not included.

## Appendix

### A. Performance in detail

**US (S&P 500 members, point-in-time)**, median 499 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -2.2% | -3.5% | 16.4% | -0.13 [-0.58, 0.33] | -0.30 | -51% | 47% | -0.55 | 0.62 | -10.4% (-2.8) | 9.5% |
| Long-only (net) | +12.6% | +10.2% | 23.9% | 0.53 [0.10, 1.05] | 0.67 | -45% | 61% | 2.41 | 1.42 | -6.2% (-2.7) | 13.6% |
| Smallest names in the universe (gross) | +12.8% | +10.4% | 23.9% | 0.54 [0.11, 1.06] | 0.68 | -45% | 61% | 2.45 | 1.42 | -6.0% (-2.6) | 13.6% |
| Largest names (gross) | +14.5% | +14.4% | 13.7% | 1.05 [0.60, 1.60] | 1.75 | -26% | 68% | 5.33 | 0.80 | +3.9% (2.2) | 7.7% |
| EW universe | +13.2% | +12.7% | 15.5% | 0.85 [0.42, 1.42] | 1.30 | -27% | 68% | 4.26 | 1.00 | – | 9.2% |
| Size-weighted universe | +14.9% | +14.9% | 14.2% | 1.05 [0.60, 1.61] | 1.73 | -24% | 69% | 5.29 | 0.86 | +3.6% (2.3) | 8.3% |

**EU (11 national blue-chip indices, point-in-time)**, median 268 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -5.7% | -6.2% | 11.6% | -0.49 [-1.13, 0.06] | -0.73 | -62% | 42% | -1.62 | 0.12 | -7.0% (-1.8) | 6.2% |
| Long-only (net) | +5.5% | +4.3% | 16.4% | 0.34 [-0.13, 0.85] | 0.40 | -33% | 55% | 1.35 | 1.00 | -5.1% (-2.0) | 9.9% |
| Smallest names in the universe (gross) | +5.7% | +4.4% | 16.4% | 0.35 [-0.12, 0.86] | 0.42 | -33% | 55% | 1.39 | 1.00 | -4.9% (-2.0) | 9.9% |
| Largest names (gross) | +10.8% | +10.3% | 14.0% | 0.78 [0.30, 1.33] | 1.18 | -28% | 61% | 3.19 | 0.87 | +1.6% (0.8) | 8.2% |
| EW universe | +10.6% | +10.0% | 14.4% | 0.74 [0.28, 1.29] | 1.12 | -27% | 61% | 3.13 | 1.00 | – | 8.5% |
| Size-weighted universe | +10.7% | +10.2% | 13.8% | 0.77 [0.32, 1.30] | 1.21 | -25% | 58% | 3.37 | 0.91 | +1.0% (0.7) | 7.9% |

**UK (FTSE 350, point-in-time)**, median 333 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | +3.6% | +3.2% | 10.0% | 0.36 [-0.22, 0.96] | 0.50 | -41% | 55% | 1.34 | 0.12 | +2.5% (0.8) | 5.0% |
| Long-only (net) | +14.5% | +14.4% | 13.9% | 1.04 [0.53, 1.72] | 1.72 | -25% | 66% | 4.27 | 0.88 | +6.1% (3.9) | 8.3% |
| Smallest names in the universe (gross) | +14.8% | +14.8% | 13.9% | 1.06 [0.55, 1.74] | 1.77 | -25% | 67% | 4.36 | 0.88 | +6.4% (4.1) | 8.2% |
| Largest names (gross) | +10.5% | +10.1% | 12.9% | 0.81 [0.27, 1.47] | 1.22 | -26% | 64% | 3.12 | 0.76 | +3.2% (1.3) | 7.6% |
| EW universe | +9.5% | +8.8% | 14.2% | 0.67 [0.19, 1.27] | 0.94 | -30% | 58% | 2.84 | 1.00 | – | 8.9% |
| Size-weighted universe | +8.5% | +7.9% | 12.9% | 0.66 [0.17, 1.26] | 0.92 | -28% | 62% | 2.74 | 0.83 | +0.6% (0.3) | 7.9% |

**DK (OMXC25, point-in-time)**, median 20 names, 3 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -0.8% | -1.7% | 13.7% | -0.06 [-0.53, 0.46] | -0.18 | -46% | 53% | -0.23 | 0.08 | -1.8% (-0.5) | 8.2% |
| Long-only (net) | +12.7% | +11.7% | 17.8% | 0.71 [0.18, 1.36] | 0.99 | -38% | 58% | 2.77 | 1.05 | -0.6% (-0.2) | 10.6% |
| Smallest names in the universe (gross) | +12.9% | +11.9% | 17.8% | 0.73 [0.20, 1.38] | 1.02 | -38% | 58% | 2.82 | 1.05 | -0.3% (-0.1) | 10.6% |
| Largest names (gross) | +13.1% | +12.3% | 17.0% | 0.77 [0.26, 1.33] | 1.24 | -29% | 60% | 3.05 | 0.97 | +0.9% (0.4) | 8.9% |
| EW universe | +12.6% | +12.1% | 15.2% | 0.83 [0.31, 1.44] | 1.28 | -33% | 66% | 3.31 | 1.00 | – | 8.8% |
| Size-weighted universe | +11.1% | +10.2% | 16.4% | 0.68 [0.11, 1.33] | 0.94 | -40% | 62% | 2.55 | 0.93 | -0.6% (-0.2) | 10.7% |

**SCANDI (OMXC25 + OMXS30 + OMXH25, point-in-time)**, median 72 names, 5 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | +0.1% | -0.5% | 11.0% | 0.01 [-0.48, 0.48] | -0.07 | -34% | 48% | 0.04 | 0.18 | -2.2% (-0.8) | 6.2% |
| Long-only (net) | +12.7% | +11.8% | 17.5% | 0.73 [0.26, 1.26] | 1.09 | -29% | 59% | 3.02 | 1.11 | -1.2% (-0.7) | 10.2% |
| Smallest names in the universe (gross) | +12.8% | +11.9% | 17.5% | 0.73 [0.26, 1.26] | 1.10 | -29% | 59% | 3.03 | 1.11 | -1.1% (-0.6) | 10.2% |
| Largest names (gross) | +12.2% | +11.8% | 14.3% | 0.86 [0.41, 1.39] | 1.32 | -25% | 64% | 3.97 | 0.93 | +0.6% (0.4) | 8.9% |
| EW universe | +12.6% | +12.2% | 14.2% | 0.89 [0.37, 1.51] | 1.38 | -29% | 66% | 3.61 | 1.00 | – | 8.4% |
| Size-weighted universe | +11.4% | +11.0% | 13.5% | 0.84 [0.37, 1.41] | 1.32 | -26% | 63% | 3.59 | 0.90 | +0.1% (0.0) | 8.1% |

**World (US + UK + EU, point-in-time)**, median 1097 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -1.2% | -1.6% | 9.1% | -0.13 [-0.64, 0.36] | -0.24 | -31% | 52% | -0.51 | 0.31 | -4.7% (-2.1) | 5.1% |
| Long-only (net) | +11.1% | +9.6% | 19.4% | 0.57 [0.12, 1.12] | 0.77 | -38% | 60% | 2.43 | 1.16 | -2.0% (-1.3) | 11.5% |
| Smallest names in the universe (gross) | +11.3% | +9.8% | 19.4% | 0.58 [0.13, 1.14] | 0.80 | -38% | 60% | 2.48 | 1.16 | -1.8% (-1.2) | 11.5% |
| Largest names (gross) | +11.9% | +11.5% | 14.1% | 0.84 [0.36, 1.43] | 1.30 | -28% | 66% | 3.66 | 0.85 | +2.3% (2.1) | 8.4% |
| EW universe | +11.2% | +10.4% | 16.0% | 0.70 [0.24, 1.27] | 1.01 | -30% | 63% | 3.05 | 1.00 | – | 9.7% |
| Size-weighted universe | +11.1% | +10.4% | 14.8% | 0.75 [0.28, 1.32] | 1.12 | -28% | 61% | 3.22 | 0.91 | +0.9% (1.0) | 8.9% |

*Sharpe CI: stationary bootstrap (mean block 6 months, 5,000 draws). Max drawdown on monthly returns.*

**Calendar-year returns, L/S (net)**

| Year | US | EU | UK | DK | SCANDI | World |
|---|---|---|---|---|---|---|
| 2013 | +7.0% | -2.0% | +12.7% | +7.8% | +1.7% | +7.0% |
| 2014 | -1.4% | -23.4% | +8.1% | -2.9% | -12.0% | -5.9% |
| 2015 | -19.0% | -13.7% | +23.4% | -16.6% | +6.5% | -7.2% |
| 2016 | +20.1% | -4.8% | +3.1% | -1.7% | +19.0% | +8.7% |
| 2017 | -10.3% | +1.8% | +23.8% | +15.6% | -3.0% | +3.0% |
| 2018 | -4.9% | -7.6% | +8.9% | +14.3% | -4.3% | -2.2% |
| 2019 | -1.4% | -8.1% | +6.9% | -14.7% | +9.7% | +0.2% |
| 2020 | -5.1% | -11.6% | +13.7% | -19.5% | +5.5% | -1.1% |
| 2021 | +2.1% | -8.7% | -0.5% | +3.6% | -7.8% | -1.3% |
| 2022 | +7.6% | +17.2% | -15.2% | -15.4% | -6.8% | +5.2% |
| 2023 | -8.8% | -7.9% | -6.7% | +11.0% | -8.7% | -4.5% |
| 2024 | -13.3% | -4.2% | -10.8% | +8.1% | -6.8% | -10.4% |
| 2025 | -11.5% | +2.3% | -9.7% | +3.0% | +9.8% | -5.8% |
| 2026 | -1.9% | -7.6% | -4.7% | -6.3% | -4.4% | -5.1% |

**Calendar-year returns, long-only (net)**

| Year | US | EU | UK | DK | SCANDI | World |
|---|---|---|---|---|---|---|
| 2013 | +34.6% | +11.7% | +29.1% | +38.8% | +11.3% | +29.9% |
| 2014 | +11.5% | -15.6% | +8.4% | +16.8% | -0.9% | -3.2% |
| 2015 | -16.0% | -3.8% | +16.4% | +18.7% | +16.9% | -8.0% |
| 2016 | +30.7% | +15.4% | +35.5% | +8.1% | +40.7% | +20.8% |
| 2017 | +6.7% | +16.3% | +38.7% | +22.5% | +11.3% | +24.8% |
| 2018 | -7.0% | -16.8% | -2.0% | -7.4% | -10.0% | -11.9% |
| 2019 | +24.8% | +19.0% | +28.6% | +8.8% | +38.7% | +25.4% |
| 2020 | +5.0% | -5.1% | +3.8% | +12.1% | +22.6% | +5.4% |
| 2021 | +30.4% | +14.0% | +17.8% | +22.0% | +20.0% | +18.6% |
| 2022 | -11.7% | +2.4% | -8.7% | -21.9% | -14.3% | -10.4% |
| 2023 | +12.0% | +2.5% | +5.0% | +14.1% | +4.4% | +13.3% |
| 2024 | +6.1% | +1.3% | +6.0% | +3.7% | -0.2% | +2.8% |
| 2025 | +6.6% | +22.9% | +20.4% | +24.8% | +25.5% | +23.8% |
| 2026 | +19.2% | +4.0% | +7.5% | +10.8% | +9.7% | +11.3% |

### B. Trading record and current book

The rebalance log per universe is in `results/xs_FS07_record_<universe>.csv` (names per leg, turnover, leg returns, gross and net L/S).

| Universe | Rebalances | Names long / short | Turnover long leg / month | Turnover short leg / month | L/S months positive | Worst L/S month | When |
|---|---|---|---|---|---|---|---|
| US | 163 | 50 / 49 | 9% | 4% | 47% | -24.2% | 2020-03 |
| EU | 163 | 27 / 26 | 6% | 6% | 42% | -8.7% | 2020-07 |
| UK | 163 | 34 / 33 | 14% | 5% | 55% | -8.7% | 2022-01 |
| DK | 163 | 7 / 6 | 10% | 6% | 53% | -12.6% | 2020-03 |
| SCANDI | 163 | 15 / 14 | 3% | 6% | 48% | -8.6% | 2024-10 |
| World | 163 | 110 / 109 | 9% | 5% | 52% | -14.1% | 2020-03 |

**Current book** (signal at 31 August 2026; first 8 names per leg)

| Universe | Long: smallest names in the universe | Short: largest names |
|---|---|---|
| US | TTD, TAP, BLDR, NCLH, MOS, CAG, AOS, ARE | NVDA, AAPL, GOOGL, MSFT, AMZN, AVGO, META, TSLA |
| EU | NYR.BR, OBEL.BR, AGFB.BR, GTC.WA, KER.WA, TESB.BR, BPOST.BR, ONTEX.BR | NOVO-B.CO, ASML.AS, VOLV-B.ST, INVE-B.ST, ERIC-B.ST, SAAB-B.ST, AZN.ST, ATCO-A.ST |
| UK | RTW.L, BPCR.L, PEY.L, MNTN.L, MTLN.L, HANA.L, PRN.L, NAS.L | AZN.L, HSBA.L, RR.L, SHEL.L, GLEN.L, AAL.L, RIO.L, BP.L |
| DK | NDA-DK.CO, BAVA.CO, GN.CO, RBREW.CO, AMBU-B.CO, ISS.CO, MAERSK-A.CO, JYSK.CO | NOVO-B.CO, DSV.CO, VWS.CO, MAERSK-B.CO, DANSKE.CO, NSIS-B.CO, GMAB.CO, PNDORA.CO |
| SCANDI | KALMAR.HE, QTCOM.HE, KEMIRA.HE, HIAB.HE, TYRES.HE, TIETO.HE, MANTA.HE, HUH1V.HE | NOVO-B.CO, VOLV-B.ST, INVE-B.ST, ERIC-B.ST, SAAB-B.ST, AZN.ST, ATCO-A.ST, DSV.CO |

### C. Classification: where does it fit?

| Dimension | Size |
|---|---|
| Series family | **Size** |
| Academic style | Size premium (Fama-French SMB) |
| Signal | Price only (daily total returns) |
| Cross-section vs time series | **Cross-sectional**: stocks ranked against each other each month |
| Horizon and turnover | One month; 13% of the two legs replaced monthly |
| Market exposure | L/S beta 0.08 to 0.62 |
| Payoff shape | Treynor–Mazuy γ -2.21 to 1.07 (t -2.6 to 0.7); worst 10% of market months -3.2% to -1.1% a month, best 10% -0.9% to +5.2% |
| Nearest factor theme | size (3 of 6 universes), quality (1 of 6 universes) |
| Nearest library signals (returns) | Momentum 12-1 (3 universes), Near 52-week high (2 universes), 55-day breakout (2 universes) |
| Economic rationale | Risk (distress, illiquidity; Fama & French 1993) or mispricing; much of the historical premium came from the smallest, least liquid stocks and January. |
| Publication | Banz 1981; Fama & French 1992–93; 'Is size dead?' (van Dijk 2011); 'Size matters, if you control your junk' (Asness et al. 2018) |
| Where it fits | In the **momentum** cluster of the library; fully explained by its neighbours. |

![Classification map](../figures/battery_map.png)

### D. 360° view

The signal among the 19 price signals of the shared library (`code/library.py`), on the same universes and months (equal-weighted top minus bottom quantile, gross). Its natural mirror here is **Idiosyncratic vol**.

| Signal (top minus bottom, raw sign) | Cluster | Likeness: stocks | Likeness: returns | Raw L/S, avg of 6 | CAPM alpha range | Universes alpha t ≥ +2 / ≤ −2 |
|---|---|---|---|---|---|---|
| Size **(this strategy)** | size | +1.00 | +1.00 | +0.4% | -3.5% to +9.9% | 1 / 0 |
| Near 52-week high | momentum | +0.11 | +0.35 | +3.8% | +8.6% to +22.5% | 6 / 0 |
| Momentum 12-1 | momentum | +0.12 | +0.33 | +7.2% | +4.9% to +19.7% | 5 / 0 |
| Volatility (252 days) | low risk | -0.08 | -0.32 | +2.4% | -11.9% to -4.8% | 0 / 3 |
| 55-day breakout | momentum | +0.05 | +0.31 | +1.6% | +4.3% to +13.5% | 4 / 0 |
| Volatility | low risk | -0.04 | -0.30 | +0.9% | -13.3% to -7.9% | 0 / 5 |
| Range (MAX−MIN) | low risk | -0.03 | -0.29 | -0.7% | -14.9% to -4.8% | 0 / 4 |
| MIN5 | low risk | +0.04 | +0.29 | -0.9% | +2.0% to +13.4% | 4 / 0 |
| MIN (worst day) | low risk | +0.03 | +0.28 | -0.6% | +3.1% to +10.8% | 4 / 0 |
| Idiosyncratic vol (mirror) | low risk | -0.04 | -0.28 | -3.5% | -15.2% to -4.8% | 0 / 4 |
| Beta | low risk | +0.02 | -0.27 | +4.6% | -12.6% to -4.2% | 0 / 4 |
| MAX5 | low risk | -0.01 | -0.23 | +0.7% | -10.3% to -3.5% | 0 / 2 |
| MAX (best day) | low risk | -0.01 | -0.23 | -0.0% | -13.4% to -2.0% | 0 / 2 |
| Last month return | short-term reversal | +0.03 | +0.21 | +1.8% | -3.5% to +11.5% | 2 / 0 |
| Above 52-week low | momentum | +0.08 | +0.15 | +7.6% | +5.1% to +14.3% | 4 / 0 |
| Residual momentum | momentum | +0.02 | +0.11 | +6.6% | +8.2% to +12.2% | 6 / 0 |
| Same-month seasonality | seasonality | +0.08 | +0.08 | -1.9% | -9.4% to +6.2% | 0 / 1 |
| Net tail (MAX+MIN) | tail direction | +0.00 | +0.08 | -1.2% | -5.1% to +4.7% | 0 / 0 |
| Skewness | tail direction | -0.01 | -0.05 | -0.4% | -5.9% to +3.9% | 0 / 1 |

![360 map](../figures/xs_FS07_map.png)

**Spanning.** Regressing the L/S on its five closest library neighbours (by return correlation) and the market:

| Universe | Alpha after neighbours / yr | t | R² | Neighbours with &#124;t&#124; ≥ 2 |
|---|---|---|---|---|
| US | +3.3% | 1.27 | 0.72 | Momentum 12-1 +0.39 (+4.8) |
| EU | +4.3% | 1.25 | 0.19 | Idiosyncratic vol -0.27 (-2.1), Same-month seasonality +0.19 (+2.9) |
| UK | -1.4% | -0.47 | 0.16 | Same-month seasonality -0.15 (-2.3), Momentum 12-1 -0.14 (-3.3) |
| DK | +0.6% | 0.20 | 0.21 | Above 52-week low +0.22 (+2.2), Momentum 12-1 +0.24 (+2.3) |
| SCANDI | +0.2% | 0.07 | 0.13 | Volatility -0.29 (-2.2) |
| World | +1.6% | 0.83 | 0.52 | MIN5 -0.22 (-2.7) |

![Double sort](../figures/xs_FS07_dsort.png)

Holding Idiosyncratic vol fixed (down a column), moving from low to high Size changes the return by -0.1, -1.4 and -2.1 points a year; holding Size fixed (along a row), moving from low to high Idiosyncratic vol changes it by -0.3, -0.6 and -2.2.
**Market direction.** Top-minus-bottom return in rising vs falling market months (six-universe average): -5% vs +11% a year. **Horizon:** the gross spread at 1, 2, 3 and 6 months after formation averages +0.4%, +0.6%, +0.4%, -0.6% a year.

The full library, with the CAPM alpha of every signal in every universe:

![Library alpha grid](../figures/lib_alpha.png)


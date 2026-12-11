# FACTSHEET FS04 · Low volatility

### Do calm stocks beat exciting ones?

*Henrik Gjerning · Rude Investment Consulting · Project 10 sidebar: strategy factsheets · data to 31 August 2026*

> **What changed on 2 October 2026.** Two corrections, both to the universe of stocks, and every number below is re-run on them.
> (1) **US:** the universe is now the actual S&P 500 members at each month-end. Until now it was the 500 largest of every
> company that was *ever* in the index 2012–2026, which includes later winners before they joined.
> (2) **UK and EU:** the price panels now include the index members that stopped trading (UK coverage of members 71% → 92%,
> EU 81% → 89%); before, most of them had no prices. SCANDI stays as registered (OMXC25 + OMXS30 + OMXH25).
> Registered verdicts are unchanged; where a corrected number crosses a gate, the text says so.
> Comparison and method: `FACTSHEETS_RERUN_2026-10-02.md`.

> **US, 1999–2012 (pre-registered second period, run 2 October 2026).** The same rules on Sharadar's point-in-time S&P
> 500 with delisted stocks, 1999–2012, a period this factsheet was not built on. L/S net: t -0.09 (2013–2026: -1.36),
> same sign, weaker. Long-only alpha vs the equal-weight universe: +4.6% a year, t +2.08 (2013–2026: +1.73), confirmed.
> The one positive long-only result that holds in both periods. Registered verdicts are unchanged. Pre-registration,
> method and every result: `PREREG_US_1999_2012.md`.


> **What changed on 3 October 2026.** The European price panels (UK, EU, SCANDI, DK) included 275 stocks priced only from EODHD, the source
> used for members that stopped trading. They now pass the vendor-glitch filter first (fake weekend prints, one-day spikes
> that reverse, pence/pound flips, mis-printed last prices); three series are dropped (TIFS.L, WTAN.L, SCV-B.ST).
> Every number below is re-run. Registered verdicts are unchanged. EU long-only alpha t 2.78 (was 2.63): now survives the programme-wide false-discovery (BH) test.
> Comparison: `planning/RECHECK_2026-10-03_EODHD_CLEAN.md`.

<div class="kf" markdown="0">
<div><b>Strategy</b>Defensive / low-risk anomaly</div>
<div><b>Origin</b>Haugen & Heins (1975); Blitz & van Vliet (2007)</div>
<div><b>Family</b>Low risk</div>
<div><b>Universes</b>US · EU · UK · DK · SCANDI · World (point-in-time)</div>
<div><b>Backtest</b>Feb 2013 – Aug 2026, monthly, net of costs</div>
<div><b>Books</b>Long/short and long-only (calmest stocks)</div>
<div><b>Rebalance</b>Monthly</div>
<div><b>Status</b>Registered gate |t| &gt; 2.87 over 12 cells; every cell in the programme trial ledger</div>
</div>

> **The claim.** Low-volatility stocks earn about the same or more than high-volatility stocks, so their risk-adjusted return is far higher, contradicting the CAPM. Blitz & van Vliet (2007) documented it globally for 1986–2006; Ang, Hodrick, Xing & Zhang (2006) for idiosyncratic volatility. **What we find, 2013–2026, point-in-time universes, after costs:** the long/short earned -8.7% to +1.3% a year and was positive in 1 of the six; no universe passes the 2.87 gate. The long-only book (calmest stocks) had a higher Sharpe than the equal-weight universe in all six, with alphas of +2.7% to +5.2%, none past the gate. **What goes wrong (§9):** the main drags are a market bet (average beta -0.80, worth -9.9% a year in 2013–19). None of the pre-declared fixes passes the gate in both windows. **Classification (appendix C):** Low risk; its returns sit closest to the low risk cluster of the signal library. **360° view (appendix D):** nearest neighbours Volatility, Range (MAX−MIN); after its closest neighbours and the market it keeps an alpha of -3.0% to +5.7% (largest |t| 2.7), so it carries some information of its own.

*Layout revised 2 October 2026 (verdict and scorecard, Sharpe anatomy, fit with the other strategies; detail moved to the appendix). No number changed.*

## 1. Verdict and scorecard

> **Verdict.** Of the 12 registered cells (two books × six universes), **0 pass** the |t| > 2.87 gate. Programme-wide (825 trials, |t| > 4.01): nothing survives. US 1999–2012, a period the factsheet was not built on: L/S t -0.09, long-only alpha t +2.08.

| Universe | L/S t | L/S Sharpe | Long-only alpha t | Long-only Sharpe vs equal-weight | Long-only max DD |
|---|---|---|---|---|---|
| US | -1.36 | -0.34 | +1.73 | 0.89 vs 0.85 | -21% |
| EU | +0.21 | 0.06 | +2.78 | 1.10 vs 0.75 | -21% |
| UK | -0.91 | -0.26 | +2.85 | 0.92 vs 0.67 | -20% |
| DK | -0.21 | -0.06 | +2.38 | 1.07 vs 0.83 | -19% |
| SCANDI | -0.75 | -0.22 | +2.50 | 1.13 vs 0.89 | -15% |
| World | -1.08 | -0.29 | +2.10 | 0.85 vs 0.70 | -21% |
| US 1999–2012 | -0.09 | -0.02 | +2.08 | 0.73 vs 0.49 | – |
*✔ passes the 2.87 gate (Bonferroni over 12 cells); ✖ significantly negative. 2013–2026 unless stated.*

## 2. Headline performance

| Universe | Names / groups | L/S return / yr | L/S t | L/S CAPM alpha (t) | L/S beta | Long-only CAGR | Long-only Sharpe | Long-only max DD | EW CAGR | EW Sharpe | Size-weighted CAGR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| US | 502 / 10 | -8.7% | -1.36 | +4.6% (1.1) | -1.01 | +10.4% | 0.89 | -21% | +12.6% | 0.85 | +14.9% |
| EU | 271 / 10 | +1.3% | 0.21 | +10.4% (2.3) | -0.85 | +11.3% | 1.10 | -21% | +10.1% | 0.75 | +10.2% |
| UK | 329 / 10 | -5.7% | -0.91 | +3.1% (0.7) | -0.92 | +8.3% | 0.92 | -20% | +8.8% | 0.67 | +7.9% |
| DK | 20 / 3 | -1.1% | -0.21 | +7.2% (1.8) | -0.66 | +13.3% | 1.07 | -19% | +12.0% | 0.83 | +10.2% |
| SCANDI | 72 / 5 | -3.7% | -0.75 | +5.5% (1.5) | -0.74 | +12.2% | 1.13 | -15% | +12.2% | 0.89 | +11.0% |
| World | 1097 / 10 | -5.9% | -1.08 | +4.0% (1.2) | -0.88 | +9.2% | 0.85 | -21% | +10.4% | 0.70 | +10.4% |

*Monthly, local currency (World in USD). L/S = equal-weighted calmest stocks (lowest 252-day volatility) minus most volatile stocks, net of 10 bp per side on turnover, a size-tiered borrow fee on the short leg and, where the book is net long cash, financing at the USD risk-free rate + 0.5%. Newey-West t (6 lags). CAPM vs the equal-weight universe. Size-weighted universe = market-cap weights in the US, traded-value weights elsewhere (a proxy for the index).*

![Growth](../figures/xs_FS04_growth.png)

**Read with care.** A long/short book with a negative beta shows a large CAPM alpha in a rising market. The factor-model alpha in section 7, after momentum, value and the other themes, is the better guide: here the L/S CAPM alpha ranges +3.1% to +10.4% and the factor alpha -11.1% to +0.4%.

## 3. Where the Sharpe comes from

Sharpe = annual return ÷ annual volatility. The return splits into the part the market explains (beta × market return) and the rest (alpha, net of costs); the volatility into the market's share and the strategy's own. The last column is the Sharpe the book would have with its market exposure hedged out (before hedging costs).

| Universe | Book | Return / yr | = market part | + alpha | Costs / yr (inside the return) | Volatility | of which market | Sharpe | Sharpe, market hedged |
|---|---|---|---|---|---|---|---|---|---|
| US | L/S | -8.7% | -13.3% | +4.6% | -1.6% | 25.9% | 15.7% | -0.34 | 0.22 |
| US | Long-only | +10.6% | +7.5% | +3.2% | – | 12.0% | 8.8% | 0.89 | 0.39 |
| EU | L/S | +1.6% | -9.3% | +10.9% | -1.4% | 19.9% | 12.4% | 0.08 | 0.70 |
| EU | Long-only | +11.0% | +6.0% | +5.0% | – | 10.3% | 8.0% | 1.07 | 0.79 |
| UK | L/S | -6.0% | -8.9% | +2.8% | -1.2% | 21.5% | 13.1% | -0.28 | 0.17 |
| UK | Long-only | +8.4% | +5.5% | +2.9% | – | 9.1% | 8.1% | 0.93 | 0.72 |
| DK | L/S | -1.1% | -8.3% | +7.2% | -1.0% | 18.1% | 10.0% | -0.06 | 0.48 |
| DK | Long-only | +13.3% | +8.5% | +4.8% | – | 12.4% | 10.3% | 1.07 | 0.68 |
| SCANDI | L/S | -3.1% | -9.3% | +6.1% | -1.3% | 16.9% | 10.4% | -0.19 | 0.46 |
| SCANDI | Long-only | +12.2% | +8.3% | +3.9% | – | 10.8% | 9.3% | 1.13 | 0.73 |
| World | L/S | -5.7% | -10.0% | +4.3% | -1.4% | 20.8% | 14.2% | -0.27 | 0.28 |
| World | Long-only | +9.4% | +6.8% | +2.7% | – | 11.0% | 9.6% | 0.85 | 0.48 |
*Monthly, 2013–2026, market = equal-weight universe. Interactive version: the Strategy Cockpit.*

![Growth, drawdown and rolling Sharpe](../figures/xs_FS04_panel.png)

## 4. How it fits next to the market and the other strategies

A long/short book improves a market portfolio when its own Sharpe beats the hurdle: its correlation with the market × the market's Sharpe. A negative correlation makes the hurdle negative, so even a book with a small positive Sharpe diversifies; the size of the gain still depends on that Sharpe.

| Universe | Corr. with market | Avg corr. with the other strategies | Most similar strategy | Market Sharpe | Hurdle Sharpe | This L/S Sharpe | Verdict | L/S in the worst 10% of market months | Market in those months |
|---|---|---|---|---|---|---|---|---|---|
| US | -0.61 | +0.25 | Lottery (MAX) (+0.90) | 0.85 | -0.51 | -0.34 | adds | +5.8% | -7.3% |
| EU | -0.62 | +0.28 | 52-week high (+0.81) | 0.75 | -0.46 | 0.08 | adds | +4.4% | -6.5% |
| UK | -0.61 | +0.27 | 52-week high (+0.85) | 0.68 | -0.41 | -0.28 | adds | +4.4% | -6.6% |
| DK | -0.55 | +0.25 | Betting against beta (+0.66) | 0.83 | -0.46 | -0.06 | adds | +4.8% | -7.2% |
| SCANDI | -0.62 | +0.19 | Lottery (MAX) (+0.68) | 0.89 | -0.55 | -0.19 | adds | +4.5% | -6.9% |
| World | -0.68 | +0.25 | Lottery (MAX) (+0.90) | 0.71 | -0.48 | -0.27 | adds | +4.8% | -7.5% |
*Long/short (net), monthly, 2013–2026; market = equal-weight universe; other strategies = the long/short books of FS01–FS12. The Strategy Cockpit lets you build books of several strategies.*

## 5. Strategy description

Low-volatility stocks earn about the same or more than high-volatility stocks, so their risk-adjusted return is far higher, contradicting the CAPM. Blitz & van Vliet (2007) documented it globally for 1986–2006; Ang, Hodrick, Xing & Zhang (2006) for idiosyncratic volatility.

**Why it might work.** Leverage constraints push investors into high-beta, high-volatility stocks (Black 1972; Frazzini & Pedersen 2014); benchmarked managers cannot exploit it without tracking error (Baker, Bradley & Wurgler 2011); lottery preferences (Bali, Cakici & Whitelaw 2011).

| Rule | Original (Haugen & Heins (1975); Blitz & van Vliet (2007)) | This factsheet |
|---|---|---|
| Signal | Past 1–3 year volatility (weekly or daily returns) | 252-day volatility of daily total returns |
| Portfolio | Decile or quintile; often long-only low-vol | Extreme quantile L/S and the low-vol leg long-only, monthly |
| Weighting | Equal or value weighted | Equal weighted |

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

VOL<sub>i,t</sub> = standard deviation of daily returns over the 252 trading days to month-end t (at least 200 days). Signals use only information up to month-end t and are traded in month t+1. Eligibility: in the point-in-time universe on any of the last five trading days of month t.

### Model build

- Sort eligible stocks into equal-count groups (deciles ≥ 100 names, quintiles 50–99, terciles < 50; fixed per universe).
- **Long/short** = calmest stocks (lowest 252-day volatility) minus most volatile stocks; **long-only** = calmest stocks (lowest 252-day volatility); benchmarks: equal-weight universe and size-weighted universe.
- Equal weights within each leg, rebalanced monthly.
- Costs: 10 bp per side on the one-way turnover of each leg; short-leg borrow fee 0.25% / 0.75% / 2% a year by size tier (largest 50% / next 30% / smallest 20% of the universe, `code/borrow.py`); net long cash financed at the USD risk-free rate + 0.5%. Code: `code/xs.py` (engine), `code/analyse_xs.py`, `code/build_xs.py`.

## 7. Risk and factor attribution

JKP 7 themes (US, UK, DK, World) or French Europe 5F + WML (EU, SCANDI); Newey-West t, 6 lags.

**Long/short**

| Universe | Factor model | Alpha / yr | t(alpha) | R² | Loadings with &#124;t&#124; ≥ 2 (t) |
|---|---|---|---|---|---|
| US | JKP USA 7 themes | -6.8% | -3.06 | 0.86 | value -0.98 (-11.0), low_risk +2.39 (+16.0), short_term_reversal -0.53 (-2.6) |
| EU | French Europe 5F + WML | -1.9% | -0.39 | 0.51 | Mkt-RF -0.51 (-5.5), RMW +1.38 (+4.6), WML +0.46 (+2.8) |
| UK | JKP GBR 7 themes | -11.1% | -2.46 | 0.71 | value +0.46 (+2.1), momentum +0.36 (+2.3), low_risk +2.14 (+8.5), quality +0.80 (+2.9) |
| DK | JKP DNK 7 themes | +0.4% | 0.12 | 0.63 | momentum +0.22 (+2.1), low_risk +1.38 (+9.8) |
| SCANDI | French Europe 5F + WML | -5.3% | -1.56 | 0.35 | Mkt-RF -0.45 (-5.1), SMB -0.64 (-3.8), HML +0.44 (+2.4), WML +0.38 (+3.3) |
| World | JKP World 7 themes | -5.5% | -1.58 | 0.74 | value -0.44 (-2.7), low_risk +1.66 (+10.0), short_term_reversal -0.73 (-2.7) |

**Long-only**

| Universe | Factor model | Alpha / yr | t(alpha) | R² | Loadings with &#124;t&#124; ≥ 2 (t) |
|---|---|---|---|---|---|
| US | JKP USA 7 themes | +1.9% | 1.39 | 0.82 | mkt +0.92 (+24.6), size -0.26 (-3.3), value -0.22 (-3.2), low_risk +0.95 (+9.6) |
| EU | French Europe 5F + WML | +4.6% | 1.64 | 0.55 | Mkt-RF +0.52 (+10.8), RMW +0.54 (+2.6), WML +0.15 (+2.5) |
| UK | JKP GBR 7 themes | +3.5% | 1.97 | 0.62 | mkt +0.40 (+9.6), momentum +0.16 (+2.6), quality +0.23 (+2.4) |
| DK | JKP DNK 7 themes | +7.3% | 2.80 | 0.59 | mkt +0.63 (+13.7), low_risk +0.23 (+2.9), quality +0.18 (+2.4) |
| SCANDI | French Europe 5F + WML | +7.5% | 2.90 | 0.50 | Mkt-RF +0.50 (+10.6) |
| World | JKP World 7 themes | +4.0% | 2.12 | 0.74 | mkt +0.68 (+14.0), low_risk +0.62 (+6.0) |

## 8. Statistical detail

- **Gate:** |t| > 2.87 (2 books × 6 universes, Bonferroni 0.05/12, two-sided).
- **L/S mean:** positive in 1 of the six; passes in 0 of 6.
- **L/S CAPM alpha:** +3.1% to +10.4%, |t| past the gate in 0 of 6.
- **Long-only:** Sharpe above the equal-weight universe in all six; alpha +2.7% to +5.2%, passing in 0 of 6.
- **Probabilistic Sharpe** of the L/S, P(true Sharpe > 0): US 0.10, EU 0.59, UK 0.15, DK 0.41, SCANDI 0.21, World 0.14.
- **Publication decay:** gross L/S -9.5% to +1.9% a year in 2013–19 against -15.8% to +5.1% in 2020–26.

## 9. What goes wrong, and how to fix it

**Method.** Diagnose on the design window (2013–2019); apply the same pre-declared fix ladder used for every sort strategy in FS03–FS12; judge on the holdout (Jan 2020 – Aug 2026) with a pooled six-universe paired bootstrap of the Sharpe difference against the previous step. 25 fix trials across FS03–FS12, gate p < 0.0020.

### 9.1 Diagnosis (design window 2013–2019)

| Universe | L/S gross / yr | Beta | Beta drag / yr | CAPM alpha (gross) | Costs / yr | Long leg vs EW / yr | EW vs short leg / yr | Turnover / month | Worst months |
|---|---|---|---|---|---|---|---|---|---|
| US | +1.3% | -0.94 | -12.3% | +13.6% | -0.5% | +0.4% | +1.0% | 20% | 2013-05 -13%, 2016-04 -12%, 2015-04 -9% |
| EU | +1.9% | -1.00 | -10.5% | +12.4% | -0.5% | +1.8% | +0.1% | 19% | 2016-03 -13%, 2015-02 -12%, 2016-07 -12% |
| UK | -7.0% | -0.74 | -8.5% | +1.5% | -0.4% | -1.2% | -5.8% | 16% | 2016-04 -18%, 2016-02 -17%, 2016-06 -11% |
| DK | -4.9% | -0.53 | -8.1% | +3.2% | -0.4% | -0.5% | -4.4% | 18% | 2013-05 -10%, 2013-02 -9%, 2016-04 -8% |
| SCANDI | -9.5% | -0.70 | -10.7% | +1.2% | -0.4% | -1.4% | -8.1% | 18% | 2013-09 -14%, 2016-11 -11%, 2019-06 -9% |
| World | -2.5% | -0.86 | -9.2% | +6.7% | -0.4% | -0.5% | -2.0% | 18% | 2016-04 -13%, 2016-03 -9%, 2016-07 -9% |

On average across the six universes the gross spread was -3.5% a year, of which the market exposure (beta -0.80) contributed -9.9%; the beta-adjusted spread (CAPM alpha) was +6.4%. Costs took 0.4% a year at 18% monthly turnover across both legs. The long leg beat the universe by -0.2% and the short leg lagged it by -3.2% a year, so most of the spread comes from the long side. Holding longer does not change the picture much: the gross spread 2, 3 and 6 months after formation averages +3.0%, +4.2%, +4.2% a year.

### 9.2 The fix ladder

X0 baseline → X1 **beta-neutral legs** (each leg scaled by 1/its ex-ante beta) → X2 **+ turnover buffer** (enter the extreme 1/q, keep a name until it leaves the extreme 3/q) → X3 **+ volatility targeting** (scale the L/S to 10% a year using its trailing 6-month volatility, lagged; Barroso & Santa-Clara 2015; Moreira & Muir 2017).

| Step | Design Sharpe (avg) | Δ design (p) | Holdout Sharpe (book) | Δ holdout (p) | Universes improved | Holdout return / yr | Holdout max DD | Holdout alpha vs EW (t) | Costs / yr |
|---|---|---|---|---|---|---|---|---|---|
| X0 baseline | -0.30 | – | -0.15 | – | – | -3.1% | -49% | +6.1% (1.6) | 0.4% |
| X1 beta-neutral legs | 0.46 | +1.03 (p 0.000) | 0.23 | +0.38 (p 0.069) | 6 of 6 | +3.5% | -30% | +2.8% (0.6) | 0.6% |
| X2 + turnover buffer | 0.49 | +0.03 (p 0.417) | 0.08 | -0.15 (p 0.974) | 0 of 6 | +1.0% | -29% | +0.9% (0.2) | 0.3% |
| X3 + volatility targeting | 0.58 | +0.14 (p 0.380) | 0.21 | +0.13 (p 0.179) | 4 of 6 | +2.1% | -22% | +2.0% (0.6) | 0.2% |

*✔ = passes the gate in the holdout. Design Sharpe = average across universes; tests and holdout columns use the six-universe equal-weighted book.*

![Ladder](../figures/xs_FS04_ladder.png)

- **X1 beta-neutral legs:** +1.03 design, +0.38 holdout; helps in both windows but does not pass the gate.
- **X2 + turnover buffer:** +0.03 design, -0.15 holdout; helps in one window and hurts in the other: not reliable.
- **X3 + volatility targeting:** +0.14 design, +0.13 holdout; helps in both windows but does not pass the gate.

**Where it ends:** holdout Sharpe -0.15 → 0.21, return -3.1% → +2.1% a year (six-universe book).

## 10. Caveats

1. **Residual survivorship.** Point-in-time membership everywhere, but 9–25% of member-quarters outside the US have no price (mostly delisted names); long books are flattered and short books penalised by an unknown amount.
2. **Currency.** Local currency; World sums local-currency returns without conversion.
3. **Equal weighting and flat trading costs.** 10 bp per side for every stock and a size-tiered borrow fee, but no market impact; blue-chip universes only.
4. **Trials.** Every gated cell is in the factsheet trial ledger; the fix ladder is counted inside FS03–FS12 (25 trials).

## 11. Academic references

- Haugen, R. & Heins, A. J. (1975). Risk and the rate of return on financial assets: Some old wine in new bottles. *Journal of Financial and Quantitative Analysis*, 10(5), 775–784.
- Ang, A., Hodrick, R., Xing, Y. & Zhang, X. (2006). The cross-section of volatility and expected returns. *Journal of Finance*, 61(1), 259–299.
- Blitz, D. & van Vliet, P. (2007). The volatility effect. *Journal of Portfolio Management*, 34(1), 102–113.
- Baker, M., Bradley, B. & Wurgler, J. (2011). Benchmarks as limits to arbitrage: Understanding the low-volatility anomaly. *Financial Analysts Journal*, 67(1), 40–54.
- Frazzini, A. & Pedersen, L. H. (2014). Betting against beta. *Journal of Financial Economics*, 111(1), 1–25.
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

`code/data.py` → `signals.py`, `signals2.py`, `library.py` → `xs.py` + `analyse_xs.py FS04` → `build_xs.py FS04`. Metrics use Project1 `InvestmentLibrary`. Licensed and cached prices are not included.

## Appendix

### A. Performance in detail

**US (S&P 500 members, point-in-time)**, median 502 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -8.7% | -11.6% | 25.9% | -0.34 [-0.79, 0.14] | -0.55 | -84% | 45% | -1.36 | -1.01 | +4.6% (1.1) | 19.7% |
| Long-only (net) | +10.6% | +10.4% | 12.0% | 0.89 [0.51, 1.34] | 1.41 | -21% | 64% | 5.13 | 0.57 | +3.2% (1.7) | 6.9% |
| Calmest stocks (gross) | +10.9% | +10.7% | 12.0% | 0.91 [0.53, 1.36] | 1.45 | -21% | 64% | 5.25 | 0.57 | +3.4% (1.9) | 6.9% |
| Most volatile stocks (gross) | +18.0% | +14.9% | 28.6% | 0.63 [0.20, 1.11] | 0.89 | -44% | 61% | 2.72 | 1.58 | -2.8% (-0.9) | 15.0% |
| EW universe | +13.1% | +12.6% | 15.5% | 0.85 [0.41, 1.42] | 1.29 | -28% | 67% | 4.20 | 1.00 | – | 9.2% |
| Size-weighted universe | +14.9% | +14.9% | 14.2% | 1.05 [0.60, 1.61] | 1.73 | -24% | 69% | 5.29 | 0.86 | +3.7% (2.4) | 8.3% |

**EU (11 national blue-chip indices, point-in-time)**, median 271 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | +1.3% | -0.8% | 20.0% | 0.06 [-0.47, 0.68] | -0.05 | -60% | 51% | 0.21 | -0.85 | +10.4% (2.3) | 13.4% |
| Long-only (net) | +11.3% | +11.3% | 10.3% | 1.10 [0.54, 1.79] | 1.74 | -21% | 67% | 4.66 | 0.56 | +5.2% (2.8) | 6.2% |
| Calmest stocks (gross) | +11.5% | +11.5% | 10.3% | 1.12 [0.56, 1.81] | 1.79 | -21% | 67% | 4.76 | 0.56 | +5.5% (2.9) | 6.2% |
| Most volatile stocks (gross) | +8.8% | +6.4% | 23.4% | 0.38 [-0.16, 0.91] | 0.45 | -53% | 55% | 1.33 | 1.42 | -6.3% (-1.8) | 11.6% |
| EW universe | +10.7% | +10.1% | 14.3% | 0.75 [0.28, 1.30] | 1.14 | -26% | 62% | 3.16 | 1.00 | – | 8.4% |
| Size-weighted universe | +10.7% | +10.2% | 13.8% | 0.77 [0.32, 1.30] | 1.21 | -25% | 58% | 3.37 | 0.92 | +0.9% (0.6) | 7.9% |

**UK (FTSE 350, point-in-time)**, median 329 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -5.7% | -7.8% | 21.4% | -0.26 [-0.79, 0.30] | -0.45 | -78% | 52% | -0.91 | -0.92 | +3.1% (0.7) | 16.5% |
| Long-only (net) | +8.4% | +8.3% | 9.1% | 0.92 [0.41, 1.57] | 1.36 | -20% | 64% | 4.33 | 0.57 | +2.9% (2.9) | 6.1% |
| Calmest stocks (gross) | +8.6% | +8.5% | 9.1% | 0.94 [0.42, 1.59] | 1.40 | -20% | 64% | 4.43 | 0.58 | +3.1% (3.0) | 6.1% |
| Most volatile stocks (gross) | +13.1% | +10.2% | 26.1% | 0.50 [-0.00, 1.04] | 0.68 | -46% | 54% | 1.84 | 1.50 | -1.1% (-0.3) | 13.8% |
| EW universe | +9.5% | +8.8% | 14.2% | 0.67 [0.19, 1.27] | 0.94 | -30% | 58% | 2.85 | 1.00 | – | 8.8% |
| Size-weighted universe | +8.5% | +7.9% | 12.9% | 0.66 [0.17, 1.26] | 0.92 | -28% | 62% | 2.74 | 0.84 | +0.5% (0.3) | 7.9% |

**DK (OMXC25, point-in-time)**, median 20 names, 3 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -1.1% | -2.7% | 18.1% | -0.06 [-0.66, 0.50] | -0.20 | -57% | 51% | -0.21 | -0.66 | +7.2% (1.8) | 11.1% |
| Long-only (net) | +13.3% | +13.3% | 12.4% | 1.07 [0.58, 1.58] | 1.85 | -19% | 63% | 4.53 | 0.68 | +4.8% (2.4) | 6.5% |
| Calmest stocks (gross) | +13.5% | +13.5% | 12.4% | 1.08 [0.60, 1.60] | 1.89 | -19% | 63% | 4.60 | 0.68 | +5.0% (2.5) | 6.5% |
| Most volatile stocks (gross) | +13.5% | +11.6% | 22.4% | 0.60 [0.05, 1.25] | 0.82 | -46% | 63% | 2.18 | 1.34 | -3.3% (-1.3) | 13.3% |
| EW universe | +12.6% | +12.0% | 15.2% | 0.83 [0.31, 1.44] | 1.27 | -33% | 66% | 3.31 | 1.00 | – | 8.8% |
| Size-weighted universe | +11.1% | +10.2% | 16.4% | 0.68 [0.11, 1.33] | 0.94 | -40% | 62% | 2.55 | 0.93 | -0.6% (-0.2) | 10.7% |

**SCANDI (OMXC25 + OMXS30 + OMXH25, point-in-time)**, median 72 names, 5 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -3.7% | -5.0% | 16.9% | -0.22 [-0.83, 0.36] | -0.39 | -73% | 50% | -0.75 | -0.74 | +5.5% (1.5) | 10.6% |
| Long-only (net) | +12.1% | +12.2% | 10.8% | 1.13 [0.65, 1.68] | 1.88 | -15% | 66% | 5.10 | 0.66 | +3.9% (2.5) | 6.4% |
| Calmest stocks (gross) | +12.4% | +12.5% | 10.8% | 1.15 [0.67, 1.70] | 1.93 | -15% | 66% | 5.20 | 0.66 | +4.1% (2.6) | 6.4% |
| Most volatile stocks (gross) | +14.8% | +13.1% | 21.9% | 0.68 [0.12, 1.29] | 0.98 | -45% | 61% | 2.45 | 1.39 | -2.7% (-1.1) | 12.4% |
| EW universe | +12.6% | +12.2% | 14.2% | 0.89 [0.37, 1.51] | 1.37 | -29% | 66% | 3.62 | 1.00 | – | 8.4% |
| Size-weighted universe | +11.4% | +11.0% | 13.5% | 0.84 [0.37, 1.41] | 1.32 | -26% | 63% | 3.59 | 0.90 | +0.1% (0.1) | 8.1% |

**World (US + UK + EU, point-in-time)**, median 1097 names, 10 groups

| Book | Mean / yr | CAGR | Vol | Sharpe [95% CI] | Sortino | Max DD | Hit | t(mean) | Beta | Alpha/yr (t) | CVaR 95% (month) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L/S (net) | -5.9% | -7.9% | 20.8% | -0.29 [-0.77, 0.22] | -0.47 | -76% | 47% | -1.08 | -0.88 | +4.0% (1.2) | 14.8% |
| Long-only (net) | +9.4% | +9.2% | 11.1% | 0.85 [0.40, 1.43] | 1.24 | -21% | 65% | 4.47 | 0.60 | +2.7% (2.1) | 7.2% |
| Calmest stocks (gross) | +9.6% | +9.4% | 11.1% | 0.87 [0.42, 1.45] | 1.28 | -21% | 65% | 4.58 | 0.60 | +2.9% (2.3) | 7.2% |
| Most volatile stocks (gross) | +14.2% | +11.3% | 26.3% | 0.54 [0.06, 1.07] | 0.72 | -43% | 55% | 2.12 | 1.48 | -2.5% (-1.0) | 13.7% |
| EW universe | +11.2% | +10.4% | 16.0% | 0.70 [0.24, 1.27] | 1.01 | -30% | 61% | 3.05 | 1.00 | – | 9.7% |
| Size-weighted universe | +11.1% | +10.4% | 14.8% | 0.75 [0.28, 1.32] | 1.12 | -28% | 61% | 3.22 | 0.91 | +0.8% (0.9) | 8.9% |

*Sharpe CI: stationary bootstrap (mean block 6 months, 5,000 draws). Max drawdown on monthly returns.*

**Calendar-year returns, L/S (net)**

| Year | US | EU | UK | DK | SCANDI | World |
|---|---|---|---|---|---|---|
| 2013 | -13.0% | -27.5% | +5.5% | -30.1% | -21.7% | -10.5% |
| 2014 | +0.5% | +56.3% | +5.4% | -17.7% | +10.7% | +17.7% |
| 2015 | +22.6% | +27.6% | +6.2% | -12.5% | -13.3% | +17.6% |
| 2016 | -17.0% | -33.8% | -52.5% | -19.9% | -33.6% | -31.5% |
| 2017 | +0.3% | -10.3% | -22.1% | +18.6% | -4.0% | -16.8% |
| 2018 | +6.1% | +23.2% | -2.6% | -4.3% | +6.6% | +7.5% |
| 2019 | -8.8% | -15.4% | +18.3% | +33.8% | -15.1% | -8.4% |
| 2020 | -36.0% | -23.0% | -33.8% | -30.1% | -31.0% | -30.1% |
| 2021 | -18.4% | +8.2% | -1.1% | +10.7% | -6.4% | -9.6% |
| 2022 | +10.5% | +0.0% | +19.2% | +17.1% | +24.8% | +14.8% |
| 2023 | -25.9% | -0.2% | -12.4% | -11.0% | -8.5% | -16.9% |
| 2024 | +6.4% | +11.0% | +1.4% | +14.3% | +31.8% | +5.6% |
| 2025 | -28.8% | +0.3% | +2.1% | +26.5% | +22.5% | -12.6% |
| 2026 | -32.8% | +7.8% | -7.4% | -3.2% | -4.0% | -15.3% |

**Calendar-year returns, long-only (net)**

| Year | US | EU | UK | DK | SCANDI | World |
|---|---|---|---|---|---|---|
| 2013 | +17.9% | +14.8% | +14.9% | +22.0% | +21.8% | +19.9% |
| 2014 | +18.4% | +16.9% | +8.4% | +9.3% | +16.3% | +10.7% |
| 2015 | +6.1% | +11.9% | +8.0% | +27.1% | +7.8% | +4.1% |
| 2016 | +10.7% | +1.9% | +9.1% | +0.6% | +10.7% | +2.7% |
| 2017 | +14.0% | +15.2% | +16.3% | +24.2% | +14.6% | +16.6% |
| 2018 | +3.5% | +6.6% | -4.7% | -13.9% | +1.8% | -2.6% |
| 2019 | +24.8% | +18.8% | +21.6% | +43.3% | +25.0% | +21.6% |
| 2020 | +7.4% | -11.9% | -2.2% | +17.9% | +0.5% | +3.8% |
| 2021 | +19.7% | +24.6% | +11.6% | +25.6% | +16.5% | +12.8% |
| 2022 | -2.1% | -8.0% | -9.7% | -9.0% | -4.3% | -7.8% |
| 2023 | -0.6% | +14.9% | +4.7% | +2.6% | +7.3% | +4.7% |
| 2024 | +14.0% | +13.8% | +9.8% | +10.2% | +12.4% | +11.2% |
| 2025 | +5.9% | +20.6% | +16.5% | +25.7% | +23.2% | +19.9% |
| 2026 | +4.9% | +20.0% | +12.8% | +8.7% | +16.4% | +11.4% |

### B. Trading record and current book

The rebalance log per universe is in `results/xs_FS04_record_<universe>.csv` (names per leg, turnover, leg returns, gross and net L/S).

| Universe | Rebalances | Names long / short | Turnover long leg / month | Turnover short leg / month | L/S months positive | Worst L/S month | When |
|---|---|---|---|---|---|---|---|
| US | 163 | 51 / 50 | 10% | 9% | 45% | -29.9% | 2020-11 |
| EU | 163 | 28 / 27 | 10% | 9% | 51% | -29.2% | 2020-11 |
| UK | 163 | 33 / 32 | 8% | 10% | 52% | -33.7% | 2020-11 |
| DK | 163 | 7 / 6 | 9% | 8% | 51% | -14.0% | 2020-11 |
| SCANDI | 163 | 15 / 14 | 9% | 9% | 50% | -14.4% | 2013-09 |
| World | 163 | 110 / 109 | 9% | 9% | 47% | -28.2% | 2020-11 |

**Current book** (signal at 31 August 2026; first 8 names per leg)

| Universe | Long: calmest stocks | Short: most volatile stocks |
|---|---|---|
| US | BRK.B, ATO, REG, DUK, FE, WEC, EVRG, O | MRNA, SNDK, LITE, SMCI, COHR, MU, MRVL, WDC |
| EU | IVG.MI, OBEL.BR, INGA.BR, IBE.MC, TRYG.CO, SRG.MI, SAMPO.HE, LOG.MC | NYR.BR, AVIO.MI, ZEAL.CO, ORSTED.CO, NOKIA.HE, BESI.AS, STMMI.MI, STMPA.PA |
| UK | CGT.L, PNL.L, TFIF.L, RICA.L, SAIN.L, BHMG.L, ALW.L, MYI.L | CWR.L, RPI.L, GDWN.L, ROR.L, TRST.L, SPI.L, SSIT.L, OCDO.L |
| DK | TRYG.CO, JYSK.CO, NDA-DK.CO, DANSKE.CO, ISS.CO, CARL-B.CO, NSIS-B.CO, COLO-B.CO | ZEAL.CO, ORSTED.CO, NOVO-B.CO, GN.CO, VWS.CO, PNDORA.CO, MAERSK-B.CO, AMBU-B.CO |
| SCANDI | TRYG.CO, SAMPO.HE, SHB-A.ST, INVE-B.ST, SWED-A.ST, NDA-SE.ST, SEB-A.ST, KESKOB.HE | ZEAL.CO, ORSTED.CO, NOKIA.HE, QTCOM.HE, NOVO-B.CO, GN.CO, BOL.ST, VWS.CO |

### C. Classification: where does it fit?

| Dimension | Low volatility |
|---|---|
| Series family | **Low risk** |
| Academic style | Defensive / low-risk anomaly |
| Signal | Price only (daily total returns) |
| Cross-section vs time series | **Cross-sectional**: stocks ranked against each other each month |
| Horizon and turnover | One month; 18% of the two legs replaced monthly |
| Market exposure | L/S beta -1.01 to -0.66 |
| Payoff shape | Treynor–Mazuy γ -3.63 to -0.83 (t -10.2 to -0.8); worst 10% of market months +4.3% to +5.8% a month, best 10% -11.0% to -6.4% |
| Nearest factor theme | low_risk (4 of 6 universes), Mkt-RF (2 of 6 universes) |
| Nearest library signals (returns) | Volatility (6 universes), Range (MAX−MIN) (6 universes), Beta (3 universes) |
| Economic rationale | Leverage constraints push investors into high-beta, high-volatility stocks (Black 1972; Frazzini & Pedersen 2014); benchmarked managers cannot exploit it without tracking error (Baker, Bradley & Wurgler 2011); lottery preferences (Bali, Cakici & Whitelaw 2011). |
| Publication | Haugen & Heins 1975; Ang et al. 2006; Blitz & van Vliet 2007; widely sold as min-vol ETFs since 2011 |
| Where it fits | In the **low risk** cluster of the library; with some information beyond its neighbours. |

![Classification map](../figures/battery_map.png)

### D. 360° view

The signal among the 19 price signals of the shared library (`code/library.py`), on the same universes and months (equal-weighted top minus bottom quantile, gross). Its natural mirror here is **MAX**.

| Signal (top minus bottom, raw sign) | Cluster | Likeness: stocks | Likeness: returns | Raw L/S, avg of 6 | CAPM alpha range | Universes alpha t ≥ +2 / ≤ −2 |
|---|---|---|---|---|---|---|
| Volatility (252 days) **(this strategy)** | low risk | +1.00 | +1.00 | +2.4% | -11.9% to -4.8% | 0 / 3 |
| Volatility | low risk | +0.84 | +0.92 | +0.9% | -13.3% to -7.9% | 0 / 5 |
| Beta | low risk | +0.66 | +0.86 | +4.6% | -12.6% to -4.2% | 0 / 4 |
| Range (MAX−MIN) | low risk | +0.61 | +0.84 | -0.7% | -14.9% to -4.8% | 0 / 4 |
| MIN5 | low risk | -0.58 | -0.81 | -0.9% | +2.0% to +13.4% | 4 / 0 |
| MAX5 | low risk | +0.61 | +0.79 | +0.7% | -10.3% to -3.5% | 0 / 2 |
| MIN (worst day) | low risk | -0.50 | -0.78 | -0.6% | +3.1% to +10.8% | 4 / 0 |
| MAX (best day) (mirror) | low risk | +0.54 | +0.78 | -0.0% | -13.4% to -2.0% | 0 / 2 |
| Idiosyncratic vol | low risk | +0.59 | +0.77 | -3.5% | -15.2% to -4.8% | 0 / 4 |
| Near 52-week high | momentum | -0.44 | -0.74 | +3.8% | +8.6% to +22.5% | 6 / 0 |
| 55-day breakout | momentum | -0.31 | -0.63 | +1.6% | +4.3% to +13.5% | 4 / 0 |
| Momentum 12-1 | momentum | -0.15 | -0.49 | +7.2% | +4.9% to +19.7% | 5 / 0 |
| Size | size | -0.08 | -0.32 | +0.4% | -3.5% to +9.9% | 1 / 0 |
| Last month return | short-term reversal | -0.00 | -0.28 | +1.8% | -3.5% to +11.5% | 2 / 0 |
| Residual momentum | momentum | -0.05 | -0.25 | +6.6% | +8.2% to +12.2% | 6 / 0 |
| Same-month seasonality | seasonality | +0.08 | -0.10 | -1.9% | -9.4% to +6.2% | 0 / 1 |
| Skewness | tail direction | +0.06 | +0.10 | -0.4% | -5.9% to +3.9% | 0 / 1 |
| Above 52-week low | momentum | +0.23 | +0.04 | +7.6% | +5.1% to +14.3% | 4 / 0 |
| Net tail (MAX+MIN) | tail direction | +0.05 | -0.00 | -1.2% | -5.1% to +4.7% | 0 / 0 |

![360 map](../figures/xs_FS04_map.png)

**Spanning.** Regressing the L/S on its five closest library neighbours (by return correlation) and the market:

| Universe | Alpha after neighbours / yr | t | R² | Neighbours with &#124;t&#124; ≥ 2 |
|---|---|---|---|---|
| US | +1.2% | 0.92 | 0.96 | Volatility +0.51 (+5.8), Range +0.24 (+3.1), Beta +0.31 (+6.4) |
| EU | +0.6% | 0.32 | 0.88 | Volatility +0.86 (+11.8) |
| UK | +5.7% | 2.67 | 0.90 | Volatility +0.47 (+5.3), Idiosyncratic vol +0.39 (+3.7), Beta +0.29 (+6.3) |
| DK | -3.0% | -1.49 | 0.85 | Beta +0.52 (+8.4), Volatility +0.29 (+4.7), Idiosyncratic vol +0.18 (+2.4) |
| SCANDI | -0.8% | -0.42 | 0.82 | Volatility +0.67 (+8.8) |
| World | +2.6% | 2.22 | 0.95 | Volatility +0.55 (+6.4), Beta +0.34 (+7.4), Range -0.27 (-2.6), Idiosyncratic vol +0.35 (+4.5) |

![Double sort](../figures/xs_FS04_dsort.png)

Holding MAX fixed (down a column), moving from low to high Volatility changes the return by +3.4, +3.8 and +3.6 points a year; holding Volatility fixed (along a row), moving from low to high MAX changes it by -3.2, +0.4 and -3.0.
**Market direction.** Top-minus-bottom return in rising vs falling market months (six-universe average): +24% vs -36% a year. **Horizon:** the gross spread at 1, 2, 3 and 6 months after formation averages +2.4%, +3.0%, +4.2%, +4.2% a year.

The full library, with the CAPM alpha of every signal in every universe:

![Library alpha grid](../figures/lib_alpha.png)


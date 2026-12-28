# Factsheet trial ledger (FS01–FS25, plus the US 1999–2012 test)

Built 2026-10-03 by `code/ledger.py` from the results files; re-run after every rebuild. This ledger is separate from the article programme's `TRIAL_LEDGER.md` files (which count pre-registered hypotheses); here every gated cell of every factsheet is a trial.

**Trials: 825**: primary cells (6 markets × L/S and long-only per strategy), fix-ladder holdout tests, the FS13 battery (19 signals × raw/beta-neutral) the FS13b US fundamental battery (20 signals × raw, beta-neutral and long-only) the FS13c Fama-MacBeth slopes (multivariate, per market and averaged) the pre-registered FS14 multifactor tests the FS15 re-run on 1998–2013 the FS17 factor-level tests of non-US fundamentals the FS18 portfolio overlay, the FS19 robustness tests the FS20 checklist proxy, the FS21 portfolio-construction tests, the FS22–FS23 ensemble tests, the FS24 futures-hedge test, the FS25 Picasso-method test on ART, and (US99) the pre-registered US 1999–2012 out-of-sample test on Sharadar (`PREREG_US_1999_2012.md`). The 153 JKP factors in FS13 are published factors, tested there with their own correction, and not counted here.

Programme-wide bars: Bonferroni at 5% over 825 trials needs |t| > 4.01; Benjamini–Hochberg at 5% controls the false-discovery rate instead.

## Trials per factsheet

| Factsheet | Trials | Passed the factsheet's own gate (|t| > 2.87) | Pass programme Bonferroni | Pass programme BH |
|---|---|---|---|---|
| FS01 | 18 | 2 | 0 | 3 |
| FS02 | 16 | 0 | 0 | 0 |
| FS03 | 15 | 2 | 0 | 2 |
| FS04 | 15 | 0 | 0 | 2 |
| FS06 | 15 | 4 | 0 | 5 |
| FS07 | 15 | 1 | 0 | 1 |
| FS08 | 15 | 4 | 1 | 4 |
| FS09 | 15 | 3 | 1 | 3 |
| FS10 | 13 | 1 | 0 | 2 |
| FS11 | 15 | 0 | 0 | 0 |
| FS12 | 15 | 6 | 2 | 6 |
| FS13 | 38 | 1 | 0 | 2 |
| FS13b | 60 | 2 | 0 | 4 |
| FS13c | 66 | 2 | 0 | 2 |
| FS14 | 78 | 0 | 0 | 0 |
| FS15 | 157 | 13 | 4 | 13 |
| FS17 | 58 | 27 | 17 | 28 |
| FS18 | 14 | 0 | 0 | 0 |
| FS19 | 44 | 5 | 0 | 5 |
| FS20 | 12 | 0 | 0 | 0 |
| FS21 | 2 | 0 | 0 | 0 |
| FS22 | 17 | 2 | 2 | 2 |
| FS23 | 16 | 0 | 0 | 0 |
| FS24 | 13 | 0 | 0 | 0 |
| FS25 | 7 | 1 | 0 | 1 |
| US99 | 76 | 7 | 1 | 7 |


## What survives the programme-wide correction

92 of 825 trials survive Benjamini–Hochberg: **60 positive** (22 also Bonferroni) and 32 negative. Every positive survivor is a long-only book beating its own equal-weight universe after beta, a single-market long/short, a fix step, or the FS22 netting cost saving (a mechanical cost claim, not a return signal); no pooled price signal in FS13 survives on the positive side.

| Factsheet | Strategy | Test | t | p | Bonferroni | BH |
|---|---|---|---|---|---|---|
| FS01 | Turtle Traders | L/S net mean, US | -3.96 | 0.0001 |  | ✓ |
| FS01 | Turtle Traders | L/S net mean, SCANDI | -2.85 | 0.0043 |  | ✓ |
| FS01 | Turtle Traders | L/S net mean, World | -3.09 | 0.0020 |  | ✓ |
| FS03 | Momentum | long-only alpha vs EW, UK | +3.71 | 0.0002 |  | ✓ |
| FS03 | Momentum | long-only alpha vs EW, World | +2.89 | 0.0038 |  | ✓ |
| FS04 | Low volatility | long-only alpha vs EW, EU | +2.78 | 0.0054 |  | ✓ |
| FS04 | Low volatility | long-only alpha vs EW, UK | +2.85 | 0.0043 |  | ✓ |
| FS06 | Same-month seasonality | L/S net mean, US | -2.83 | 0.0046 |  | ✓ |
| FS06 | Same-month seasonality | long-only alpha vs EW, US | -3.17 | 0.0015 |  | ✓ |
| FS06 | Same-month seasonality | L/S net mean, EU | -2.99 | 0.0028 |  | ✓ |
| FS06 | Same-month seasonality | long-only alpha vs EW, EU | -2.95 | 0.0032 |  | ✓ |
| FS06 | Same-month seasonality | L/S net mean, DK | -3.40 | 0.0007 |  | ✓ |
| FS07 | Size | long-only alpha vs EW, UK | +3.88 | 0.0001 |  | ✓ |
| FS08 | Short-term reversal | long-only alpha vs EW, US | -4.06 | 0.0000 | ✓ | ✓ |
| FS08 | Short-term reversal | L/S net mean, EU | -3.19 | 0.0014 |  | ✓ |
| FS08 | Short-term reversal | long-only alpha vs EW, EU | -3.56 | 0.0004 |  | ✓ |
| FS08 | Short-term reversal | long-only alpha vs EW, World | -3.87 | 0.0001 |  | ✓ |
| FS09 | 52-week high | long-only alpha vs EW, EU | +4.21 | 0.0000 | ✓ | ✓ |
| FS09 | 52-week high | long-only alpha vs EW, DK | +3.75 | 0.0002 |  | ✓ |
| FS09 | 52-week high | X3 + volatility targeting vs previous step, pooled holdout Sharpe | +3.09 | 0.0020 |  | ✓ |
| FS10 | Betting against beta | L/S net mean, UK | +2.86 | 0.0043 |  | ✓ |
| FS10 | Betting against beta | long-only alpha vs EW, UK | +3.84 | 0.0001 |  | ✓ |
| FS12 | Buy at the 52-week low | L/S net mean, US | -3.07 | 0.0022 |  | ✓ |
| FS12 | Buy at the 52-week low | long-only alpha vs EW, US | -2.94 | 0.0033 |  | ✓ |
| FS12 | Buy at the 52-week low | L/S net mean, EU | -3.88 | 0.0001 |  | ✓ |
| FS12 | Buy at the 52-week low | long-only alpha vs EW, EU | -5.65 | 0.0000 | ✓ | ✓ |
| FS12 | Buy at the 52-week low | L/S net mean, World | -3.39 | 0.0007 |  | ✓ |
| FS12 | Buy at the 52-week low | long-only alpha vs EW, World | -4.37 | 0.0000 | ✓ | ✓ |
| FS13 | Same-month seasonality | L/S net, 6-market average | -2.80 | 0.0051 |  | ✓ |
| FS13 | Same-month seasonality | beta-neutral, financed, 6-market average | -3.36 | 0.0008 |  | ✓ |
| FS13b | Book-to-market | beta-neutral, financed, US | -2.78 | 0.0054 |  | ✓ |
| FS13b | Profit growth (composite) | beta-neutral, financed, US | +3.01 | 0.0026 |  | ✓ |
| FS13b | Profit growth (composite) | long-only alpha vs EW, US | +3.42 | 0.0006 |  | ✓ |
| FS13b | Investment (composite) | beta-neutral, financed, US | -2.83 | 0.0047 |  | ✓ |
| FS13c | Momentum 12-1 | multivariate slope, EU | +3.80 | 0.0001 |  | ✓ |
| FS13c | Low volatility (252d) | multivariate slope, UK | -2.97 | 0.0030 |  | ✓ |
| FS15 | Low net tail | L/S net, 4-market average, 1999-2013 | -2.92 | 0.0035 |  | ✓ |
| FS15 | Low skewness | L/S net, 4-market average, 1999-2013 | -4.23 | 0.0000 | ✓ | ✓ |
| FS15 | Low skewness | beta-neutral, financed, 4-market average, 1999-2013 | -5.10 | 0.0000 | ✓ | ✓ |
| FS15 | Small size | Fama-MacBeth slope, US, 1999-2013 | +3.19 | 0.0014 |  | ✓ |
| FS15 | Low MAX (1 day) | Fama-MacBeth slope, EU, 1999-2013 | +2.89 | 0.0039 |  | ✓ |
| FS15 | Same-month seasonality | Fama-MacBeth slope, UK, 1999-2013 | +4.04 | 0.0001 | ✓ | ✓ |
| FS15 | Low skewness | Fama-MacBeth slope, UK, 1999-2013 | -3.22 | 0.0013 |  | ✓ |
| FS15 | Same-month seasonality | Fama-MacBeth slope, World, 1999-2013 | +3.66 | 0.0003 |  | ✓ |
| FS15 | Low skewness | Fama-MacBeth slope, World, 1999-2013 | -3.14 | 0.0017 |  | ✓ |
| FS15 | Low MAX (1 day) | Fama-MacBeth slope, market average, 1999-2013 | +3.22 | 0.0013 |  | ✓ |
| FS15 | Same-month seasonality | Fama-MacBeth slope, market average, 1999-2013 | +4.33 | 0.0000 | ✓ | ✓ |
| FS15 | Low skewness | Fama-MacBeth slope, market average, 1999-2013 | -3.75 | 0.0002 |  | ✓ |
| FS15 | Small size | Fama-MacBeth slope, market average, 1999-2013 | +3.40 | 0.0007 |  | ✓ |
| FS17 | Issuance | alpha on the shortlist, UK, 2013-2025, JKP | +4.34 | 0.0000 | ✓ | ✓ |
| FS17 | Value | alpha on the shortlist, UK, 2013-2025, JKP | +3.42 | 0.0006 |  | ✓ |
| FS17 | Issuance | alpha on the shortlist, Denmark, 2013-2025, JKP | +3.42 | 0.0006 |  | ✓ |
| FS17 | Fundamental pair | alpha on the shortlist, EU (World ex US), 2013-2025, JKP | +3.26 | 0.0011 |  | ✓ |
| FS17 | Fundamental pair (primary) | alpha on the shortlist, non-US average, 2013-2025, JKP (pre-registered) | +4.73 | 0.0000 | ✓ | ✓ |
| FS17 | Issuance | alpha on the shortlist, non-US average, 2013-2025, JKP | +6.04 | 0.0000 | ✓ | ✓ |
| FS17 | Profit growth | alpha on the shortlist, Europe, 1999-2013, ART | +6.88 | 0.0000 | ✓ | ✓ |
| FS17 | Issuance | alpha on the shortlist, Europe, 1999-2013, ART | +3.89 | 0.0001 |  | ✓ |
| FS17 | Value | alpha on the shortlist, Europe, 1999-2013, ART | +4.00 | 0.0001 |  | ✓ |
| FS17 | Profitability | alpha on the shortlist, Europe, 1999-2013, ART | +4.34 | 0.0000 | ✓ | ✓ |
| FS17 | Fundamental pair | alpha on the shortlist, Europe, 1999-2013, ART | +7.08 | 0.0000 | ✓ | ✓ |
| FS17 | Shortlist + fundamental pair | minus shortlist, Europe, 1999-2013, ART | +4.63 | 0.0000 | ✓ | ✓ |
| FS17 | Profit growth | alpha on the shortlist, UK, 1999-2013, ART | +4.70 | 0.0000 | ✓ | ✓ |
| FS17 | Issuance | alpha on the shortlist, UK, 1999-2013, ART | +4.07 | 0.0000 | ✓ | ✓ |
| FS17 | Value | alpha on the shortlist, UK, 1999-2013, ART | +2.94 | 0.0033 |  | ✓ |
| FS17 | Profitability | alpha on the shortlist, UK, 1999-2013, ART | +3.64 | 0.0003 |  | ✓ |
| FS17 | Fundamental pair | alpha on the shortlist, UK, 1999-2013, ART | +6.40 | 0.0000 | ✓ | ✓ |
| FS17 | Profit growth | alpha on the shortlist, America, 1999-2013, ART | +3.66 | 0.0002 |  | ✓ |
| FS17 | Issuance | alpha on the shortlist, America, 1999-2013, ART | +3.29 | 0.0010 |  | ✓ |
| FS17 | Value | alpha on the shortlist, America, 1999-2013, ART | +4.19 | 0.0000 | ✓ | ✓ |
| FS17 | Profitability | alpha on the shortlist, America, 1999-2013, ART | +2.83 | 0.0047 |  | ✓ |
| FS17 | Fundamental pair | alpha on the shortlist, America, 1999-2013, ART | +4.60 | 0.0000 | ✓ | ✓ |
| FS17 | Shortlist + fundamental pair | minus shortlist, America, 1999-2013, ART | +3.07 | 0.0021 |  | ✓ |
| FS17 | Fundamental pair (primary) | alpha on the shortlist, non-US average, 1999-2013, ART (pre-registered) | +7.00 | 0.0000 | ✓ | ✓ |
| FS17 | Profit growth | alpha on the shortlist, non-US average, 1999-2013, ART | +6.18 | 0.0000 | ✓ | ✓ |
| FS17 | Issuance | alpha on the shortlist, non-US average, 1999-2013, ART | +4.34 | 0.0000 | ✓ | ✓ |
| FS17 | Value | alpha on the shortlist, non-US average, 1999-2013, ART | +4.02 | 0.0001 | ✓ | ✓ |
| FS17 | Profitability | alpha on the shortlist, non-US average, 1999-2013, ART | +4.23 | 0.0000 | ✓ | ✓ |
| FS19 | shortlist (within sectors) | net return, EU | +3.83 | 0.0001 |  | ✓ |
| FS19 | low beta (within sectors) | net return, UK | +3.44 | 0.0006 |  | ✓ |
| FS19 | shortlist (within sectors) | net return, UK | +3.70 | 0.0002 |  | ✓ |
| FS19 | shortlist (within sectors) | net return, WD | +3.03 | 0.0025 |  | ✓ |
| FS19 | Shortlist within sectors (primary) | net return, 5-market average (pre-registered) | +3.05 | 0.0023 |  | ✓ |
| FS22 | Stock-level netting | netted minus unnetted, pooled (cost claim) | +26.59 | 0.0000 | ✓ | ✓ |
| FS22 | Stock-level netting | netted minus unnetted, ART pooled | +15.84 | 0.0000 | ✓ | ✓ |
| FS25 | Sensitivity (b_lb24) | Sharpe D minus S, ART pooled | -2.88 | 0.0040 |  | ✓ |
| US99 | FS01 Turtle Traders | L/S net mean, US 1999-2012 | -5.00 | 0.0000 | ✓ | ✓ |
| US99 | FS01 Turtle Traders | long-only alpha vs EW, US 1999-2012 | -3.61 | 0.0003 |  | ✓ |
| US99 | FS20 checklist | CAPM alpha, US 1999-2012, N25_annual_fcf | +3.11 | 0.0019 |  | ✓ |
| US99 | FS20 checklist | CAPM alpha, US 1999-2012, N50_annual_fcf | +3.48 | 0.0005 |  | ✓ |
| US99 | FS20 checklist | CAPM alpha, US 1999-2012, N25_quarterly_fcf | +2.91 | 0.0036 |  | ✓ |
| US99 | FS20 checklist | CAPM alpha, US 1999-2012, N50_quarterly_fcf | +2.99 | 0.0028 |  | ✓ |
| US99 | FS20 checklist | CAPM alpha, US 1999-2012, N50_annual_ey | +2.93 | 0.0034 |  | ✓ |


*Negative t = significantly worse than zero (a strategy that reliably loses).*

## Deflated Sharpe ratio of the best positive candidates

The deflated Sharpe ratio (Bailey & López de Prado 2014) asks how likely the best Sharpe is to be real given 825 trials, the spread of Sharpe ratios across them (estimated as t/√T) and the candidate's skewness and fat tails. For long-only tests the Sharpe is that of the beta-adjusted return over the equal-weight universe, which is what the test measures. SR₀ is the Sharpe ratio the best of 825 worthless strategies would show by luck. DSR > 0.95 is the usual bar.

| Factsheet | Strategy | Test | t | Sharpe (annual) | SR₀, observed spread | DSR, observed spread | SR₀, null spread | DSR, null spread |
|---|---|---|---|---|---|---|---|---|
| FS09 | 52-week high | long-only alpha vs EW, EU | +4.21 | 1.14 | 1.78 | 0.01 | 0.87 | 0.83 |
| FS07 | Size | long-only alpha vs EW, UK | +3.88 | 1.01 | 1.78 | 0.00 | 0.87 | 0.71 |
| FS10 | Betting against beta | long-only alpha vs EW, UK | +3.84 | 0.96 | 1.78 | 0.00 | 0.87 | 0.62 |
| FS09 | 52-week high | long-only alpha vs EW, DK | +3.75 | 0.86 | 1.78 | 0.00 | 0.87 | 0.48 |
| FS03 | Momentum | long-only alpha vs EW, UK | +3.71 | 0.93 | 1.78 | 0.00 | 0.87 | 0.58 |
| FS13b | Profit growth (composite) | long-only alpha vs EW, US | +3.42 | 0.90 | 1.78 | 0.00 | 0.87 | 0.54 |


*Two versions of SR₀. "Observed spread" uses the dispersion of all 825 trials, which is wide because many trials measure strategies that reliably lose; it is conservative. "Null spread" assumes every trial is noise (variance 1/T); it is the lenient bound. The truth lies between: a candidate that fails the lenient bound is not credible, one that passes only the lenient bound is promising but unproven.*

## Rules from now on

1. Every new factsheet adds its gated cells here before its results are written up.
2. The multifactor battery (FS14) is pre-registered: filters, correlation cut-off, windows and weights are fixed in writing before the run, and its selection counts as trials in this ledger.
3. Headline claims in posts use the programme-wide result, not only the factsheet's own gate.

## Correction of 5 October 2026 (US fundamentals)

The US fundamental signals (FS13b, the FS22 battery's US composite books) were not restricted to S&P 500 members at each month-end. Re-run members only (`results_usmask/fund_battery.json`): FS13b profit growth long-only alpha t +3.42 → **+1.37**, beta-neutral L/S +3.01 → +0.71; debt issuance LO t +2.50 → +1.22; no US composite clears 2. US99 T3 re-run the same way: 9 of 20 keep their sign (need 15) → **FAIL** (was 15 of 20, pass at the bar). The FS13b rows above are as registered; read them with this correction. Box added to the FS13b factsheet.

## Correction of 27 December 2026 (net financial asset growth, US)

In `fundamentals.py`, net financial asset growth (`nfna_gr`) took its year-ago figure from the wrong rows, usually another company's. The error was there from the first version. It also entered the debt issuance composite, one of whose three members it is. Fixed on 27 December 2026. The old numbers were first reproduced exactly on the October inputs; then only this factor was changed. **Corrections, not new trials: the count is unchanged and the rows above stay as registered.** t-values:

| Row | Registered | Registered basis, corrected | Members only (5 Oct) | Members only, corrected |
|---|---|---|---|---|
| FS13b Net financial asset growth, L/S net | -0.16 | -0.01 | -1.38 | -0.64 |
| FS13b Net financial asset growth, beta-neutral | -0.60 | -0.61 | -1.82 | -1.11 |
| FS13b Net financial asset growth, long-only alpha | +2.20 | +1.40 | -0.43 | +0.42 |
| FS13b Debt issuance (composite), L/S net | +1.88 | +1.65 | +1.40 | +1.37 |
| FS13b Debt issuance (composite), beta-neutral | +0.83 | +1.20 | +0.69 | +0.82 |
| FS13b Debt issuance (composite), long-only alpha | +2.50 | +2.06 | +1.22 | +0.58 |
| FS13c Debt issuance (fund.), multivariate slope, US | +2.16 | +1.61 | n/a (members already) | n/a |

The other 15 US slopes in FS13c's joint regression and the 10 market averages move by at most 0.12 in t; none crosses a bar. Programme-wide, with the 32 changed rows replaced: 92 of 825 still survive Benjamini-Hochberg and 28 Bonferroni, the same rows as before. With all 60 FS13b rows on the members-only basis of 5 October (this fix included), 87 survive Benjamini-Hochberg and 28 Bonferroni: none of FS13b's four survivors, and FS04 Low volatility (long-only alpha, EU) drops out as well because the bar moves. All 32 rows: `results_nfnafix_2026-12-27/corrected_ledger_rows_2026-12-27.csv`. Script: `code/nfna_fix_rerun.py`. Not rerun: FS14, FS18, FS22, the US 1999-2012 test (US99) and FS28. The live FS26 code was corrected the same day, 27 December 2026. The error affected only the US battery book there; the October and November 2026 US books were made with the old line and stand as recorded. FS27 is not affected.

## Registered after the ledger rebuild

| Trial | Date added | Hypothesis | Spec | Gate | Outcome |
|---|---|---|---|---|---|
| FS28 | 2026-10-05 (before the run) | Book F (profitability + profit growth + value composites, beta-neutral decile L/S, netted) earns a positive net return in US small caps (ranks 1,001–3,000), 1999-02 – 2011-06 | `planning/PREREG_FS28.md` | NW t > 2.87; programme-wide bars reported | **withdrawn before the run** (2026-10-05, Henrik): universe bug found in the build check; in-sample F fell from 0.99 to 0.39; no 1999–2011 return computed. Not counted as a tested trial. |
| STENCIL-H1 | 2026-10-06 (before the run) | Stencil (prospectus recipe of ANNOX Kvant: momentum, low vol, quality, value; 200 names; funds excluded) beats same-markets equal weight, global ex Japan, 2013-01 – 2022-12 | `FundAnalysis/Annox/PREREG_STENCIL_LONG.md` | NW t > 2.87 (2–2.87 = consistent) | **FAIL** (2026-10-07): excess +1.9%/yr, NW t 0.72; Stencil 11.7%/yr vs benchmark 8.9%, beta 0.77 |
| STENCIL-H2 | 2026-10-06 (before the run) | US-only Stencil beats US small-cap equal weight, 1999-01 – 2012-12 | same | t > 2 = confirmed | **consistent, not confirmed** (2026-10-07): excess +2.3%/yr, NW t 0.65 |
| STENCIL-H3a | 2026-10-06 (before the run) | Wide buffer (3x slots) improves on the base | same | paired NW t > 2 in 2013–22 and same sign in US 1999–2012 | **not adopted** (2026-10-07): −0.3%/yr, t −1.03 (US −0.3%, t −0.70) |
| STENCIL-H3b | 2026-10-06 (before the run) | Double momentum weight improves on the base | same | paired NW t > 2 in 2013–22 and same sign in US 1999–2012 | **not adopted** (2026-10-07): +1.7%/yr, t 2.84 in 2013–22 but −0.02%/yr (t −0.03) in US 1999–2012 |
| STENCIL-H4 | 2026-10-07 (before its data were downloaded) | Stencil beats same-markets equal weight, global ex Japan, 2000-01 – 2012-12 (Amendment 2; separate from H1, never pooled) | `FundAnalysis/Annox/PREREG_STENCIL_LONG.md` Amendment 2 | t > 2.0 pass; coverage rule may drop it before any return | **registered** |
| FS29-H1 | 2026-10-28 (before the run) | Weekly r1w L/S gross > 0, 6-market pool 2013–26 | `planning/PREREG_FS29.md` | Holm across 8 at 5% one-sided; programme-wide bars reported | **consistent, not confirmed** (2026-10-28): +7.9 %/yr gross, t 2.21, p 0.014; Holm stops at H5 |
| FS29-H2 | 2026-10-28 (before the run) | Weekly r1w L/S net of 10 bp > 0, same pool | `planning/PREREG_FS29.md` | Holm across 8 at 5% one-sided; programme-wide bars reported | **FAIL** (2026-10-28): −8.7 %/yr net, t −2.48 (costs ~17 %/yr) |
| FS29-H3 | 2026-10-28 (before the run) | Weekly r1w L/S gross > 0, ART 4 regions 1998–2013 (our construction) | `planning/PREREG_FS29.md` | Holm across 8 at 5% one-sided; programme-wide bars reported | **PASS** (2026-10-28): +23.0 %/yr gross, t 4.66, p 1.6e-6; clears Holm and ledger-wide Bonferroni (Amendment 1: US/EU/UK only) |
| FS29-H4 | 2026-10-28 (before the run) | r1w weekly gross alpha beyond 7 battery cluster representatives | `planning/PREREG_FS29.md` | Holm across 8 at 5% one-sided; programme-wide bars reported | **consistent, not confirmed** (2026-10-28): alpha +14.6 %/yr, t 2.01, p 0.022, R² 0.15 |
| FS29-H5 | 2026-10-28 (before the run) | Momentum 12-1 gross positive at weekly, monthly and quarterly rebalancing | `planning/PREREG_FS29.md` | Holm across 8 at 5% one-sided; programme-wide bars reported | **consistent, not confirmed** (2026-10-28): monthly pooled +8.7 %/yr t 2.27 (p 0.012 > Holm 0.0071); positive 6/6 markets at W, M, Q |
| FS29-H6 | 2026-10-28 (before the run) | XSMOM on 47 multi-asset ETFs, net, 2009–26 | `planning/PREREG_FS29.md` | Holm across 8 at 5% one-sided; programme-wide bars reported | **consistent, not confirmed** (2026-10-28): +4.4 %/yr net, SR 0.49, t 1.91, p 0.028 |
| FS29-H7 | 2026-10-28 (before the run) | TSMOM on 47 multi-asset ETFs, net, 2009–26 | `planning/PREREG_FS29.md` | Holm across 8 at 5% one-sided; programme-wide bars reported | **FAIL** (2026-10-28): +0.6 %/yr net, SR 0.15, t 0.70 |
| FS29-H8 | 2026-10-28 (before the run) | Low volatility on 47 multi-asset ETFs, net, 2009–26 | `planning/PREREG_FS29.md` | Holm across 8 at 5% one-sided; programme-wide bars reported | **FAIL** (2026-10-28): −2.3 %/yr net, t −0.86 |
| FS30-H1 | 2026-10-29 (before the run) | Buyback (12m net share reduction), Europe pool (EU, UK, DK, SC) 2013–26, long-only alpha vs EW > 0 | `planning/PREREG_FS30.md` | Holm across H1–H4 at 5% one-sided; NW t > 2; ledger-wide bars reported | **DROPPED before any return (not counted)** (29 Oct): §3 fidelity check failed (mean Spearman 0.36 < 0.5); Amendment 1 cleaning rule (share-count jumps > ×1.5 without a split set to missing; 56,081 of 70,137 reports kept) and one re-run: 0.34 (Europe 0.40, UK 0.28) → dropped as §3 says. Likely cause: EODHD's quarterly balance-sheet share counts are too noisy for a few-percent 12-month change. |
| FS30-H2 | 2026-10-29 (before the run) | Buyback, Europe pool, beta-neutral financed L/S > 0 | `planning/PREREG_FS30.md` | Holm across H1–H4 at 5% one-sided; NW t > 2; ledger-wide bars reported | **DROPPED before any return (not counted)** (29 Oct): §3 fidelity check failed (mean Spearman 0.36 < 0.5); Amendment 1 cleaning rule (share-count jumps > ×1.5 without a split set to missing; 56,081 of 70,137 reports kept) and one re-run: 0.34 (Europe 0.40, UK 0.28) → dropped as §3 says. Likely cause: EODHD's quarterly balance-sheet share counts are too noisy for a few-percent 12-month change. |
| FS30-H3 | 2026-10-29 (before the run) | Buyback, US S&P 500 PIT 2013–26, long-only alpha vs EW > 0 | `planning/PREREG_FS30.md` | Holm across H1–H4 at 5% one-sided; NW t > 2; ledger-wide bars reported | **registered** |
| FS30-H4 | 2026-10-29 (before the run) | Buyback, US, beta-neutral financed L/S > 0 | `planning/PREREG_FS30.md` | Holm across H1–H4 at 5% one-sided; NW t > 2; ledger-wide bars reported | **registered** |
| FS31-1 | 2026-10-29 (before the run) | Executed-buyback yield (10-Q/10-K Item 703, last 4 quarters / market cap), US top 1,500 PIT, 2010–26, top-decile long-only alpha vs EW | `planning/PREREG_FS31.md` | Holm across 4 at 5% one-sided, NW t; t > 3 and deflated Sharpe reported | **FAIL** (2026-10-30, run 2 after Amendment 1): top-decile alpha vs EW +1.9 %/yr, NW t 0.89 (run 1 +2.2 %, t 1.11); 196 months, median 74 names |
| FS31-2 | 2026-10-29 (before the run) | Opportunistic insider purchases (Cohen-Malloy-Pomorski routine rule), US small caps ranks 1,001–3,000, 2011–26, long-only alpha vs EW | `planning/PREREG_FS31.md` | Holm across 4 at 5% one-sided, NW t; t > 3 and deflated Sharpe reported | **FAIL** (2026-10-30): alpha vs EW −0.2 %/yr, NW t −0.14; 178 months, median 166 names; costs 2.0 %/yr (turnover 83 %/month); no buyback data, unaffected by Amendment 1 |
| FS31-3 | 2026-10-29 (before the run) | Executed buybacks (top tercile) × insider buying (no net selling), US top 1,500, 2010–26, long-only alpha vs EW | `planning/PREREG_FS31.md` | Holm across 4 at 5% one-sided, NW t; t > 3 and deflated Sharpe reported | **FAIL** (2026-10-30, run 2): alpha +0.4 %/yr, NW t 0.14 (run 1 +1.0 %, t 0.32); monthly book (median breadth 16 ≥ 15), 157 months, median 18 names |
| FS31-4 | 2026-10-29 (before the run) | Hierarchical screen: sector quality filter → value + buyback rank → momentum tie-break, US top 1,500, 2010–26, long-only alpha vs EW | `planning/PREREG_FS31.md` | Holm across 4 at 5% one-sided, NW t; t > 3 and deflated Sharpe reported | **PASS Holm** (2026-10-30, run 2): alpha vs EW +3.2 %/yr, NW t 3.05, p one-sided 0.0012 < Holm bar 0.0125; t > 3; ledger-wide BH yes, Bonferroni no (needs p < 6.0e-5); DSR 0.00 at 837 trials (active SR 0.77 vs SR0 1.78). Run 1: +3.0 %, t 2.81, also Holm pass. Both halves +3.3 %/yr (2010–17 t 3.27; 2018–26 t 1.88). Integrated composite (reported): +3.1 %, t 2.76; T4 minus composite −0.1 %/yr, t −0.23 |
| FS31-F1 | 2026-10-30 (before the first freeze) | T4 hierarchical screen forward only, US top 1,500, Nov 2026 – Oct 2029 (36 scored months), long-only alpha vs EW net | `planning/PREREG_FS31_T4_FORWARD.md` | one trial, one-sided p < 0.05, NW t (6 lags); verdict at month 36, interim quarterly | **registered** (signed 30 Oct 2026 17:14; first freeze 1 Nov 2026) |
| FS32-R1 | 2026-11-02 (before the run) | Own design (monthly) minus off-the-shelf factor ETF, net of the ART cost model, pooled over 4 premia × regions with both routes, common window (US 2014-07, Europe 2016-01, EM low risk 2012-10, to 2026-09) | `planning/PREREG_FS32.md` | Holm across 3 at 5% two-sided, NW t (6 lags); programme-wide bars reported | **FAIL** (2026-11-02): +0.2 %/yr, NW t 0.15, p 0.877 vs Holm bar 0.0500; 168 months (2012-10 to 2026-09, pooled); t recomputed on the date-sorted series (correction of 2 Nov, verdict unchanged; see results_fs32/FS32_RESULT.md) |
| FS32-R2 | 2026-11-02 (before the run) | Copy (guru screen, monthly) minus off-the-shelf factor ETF, net, pooled, same windows | `planning/PREREG_FS32.md` | Holm across 3 at 5% two-sided, NW t (6 lags); programme-wide bars reported | **FAIL** (2026-11-02): +1.2 %/yr, NW t 1.05, p 0.292 vs Holm bar 0.0167; 168 months (2012-10 to 2026-09, pooled); t recomputed on the date-sorted series (correction of 2 Nov, verdict unchanged; see results_fs32/FS32_RESULT.md) |
| FS32-R3 | 2026-11-02 (before the run) | Own design quarterly minus own design monthly, net, pooled | `planning/PREREG_FS32.md` | Holm across 3 at 5% two-sided, NW t (6 lags); programme-wide bars reported | **FAIL** (2026-11-02): -0.4 %/yr, NW t -0.42, p 0.675 vs Holm bar 0.0250; 168 months (2012-10 to 2026-09, pooled); t recomputed on the date-sorted series (correction of 2 Nov, verdict unchanged; see results_fs32/FS32_RESULT.md) |
| FS32-F1 | 2026-11-02 15:31 (before the first freeze) | 50/50 mix of the O'Neil momentum and van Vliet low-risk EM screens beats the EM equal-weight top-300 universe, net, forward only, Dec 2026 onwards (60 scored months) | `planning/PREREG_FS32_EM_FORWARD.md` | one trial, one-sided p < 0.05, NW t (6 lags); verdict at month 60, interim quarterly | **registered** (signed 2 Nov 2026 15:31) |
| STENCIL-SR1 | 2026-11-02 15:31 (before the run) | Stencil minus out-of-sample premia replica (small-cap base + value/momentum/quality/low-risk overlays, rolling 36m), net, USD, 2016-01 – 2026-08 | `FundAnalysis/Annox/PREREG_STENCIL_ROUTES.md` | Holm across 2 at 5% two-sided, NW t (6 lags) | **FAIL** (2026-11-02): Stencil − replica +0.04 %/yr, NW t 0.02, p 0.984 (128 months); replica R² 0.89 out of sample, TE 5.4 %/yr |
| STENCIL-SR2 | 2026-11-02 15:31 (before the run) | Stencil minus ETF Stencil (fixed country mix, rule-picked ETFs), net, USD, 2014-10 – 2026-09 (Amendment 1, signed 2 Nov 15:54; was 2014-03) | same + `PREREG_STENCIL_ROUTES_AMENDMENT1.md` | Holm across 2 at 5% two-sided, NW t (6 lags) | **PASS** (2026-11-02): Stencil − ETF Stencil +4.3 %/yr, NW t 2.98, p 0.003 vs Holm bar 0.025 (144 months); pre-2023 alone +3.0 %/yr, t 2.07 |

**STENCIL UK-only book (Amendment 1, reported; note 2026-10-07).** The raw UK-only result (CAGR 19.3%, vol 62%, excess +14.1%/yr, t 1.08) was a price-data artefact (LSRG.LSE +36,675% in Jul 2021; 1,236 daily jumps > 50%). After the Season 2 cleaning rule (`lib10/universes.clean_yahoo` v2; 107 of 1,459 UK lines dropped): CAGR 8.1%, vol 18.4%, max drawdown −37%; excess vs UK equal weight −0.1%/yr (t −0.11). Global H1–H3 unchanged (UK has 0 slots). `FundAnalysis/Annox/stencil_uk_clean.py`, `stencil_uk_clean.json`. Audit (`stencil_uk_audit.json`, `stencil_uk_clean2.py`): the UK universe is UK small/mid caps up to about USD 8bn by construction (no FTSE 100 giants), 25% of lines are funds/trusts (excluded), 231 lines are London international-order-book quotes of foreign companies (0xxx tickers), 29 lines switch price units (mostly investment trusts), factor coverage 96–97%, early years thin (260 non-fund names in 2012 vs 740 in 2021). Dropping the foreign lines: excess −0.25%/yr (t −0.20); with −30% delisting returns −0.1%/yr (t −0.08). The UK-only result is a robust zero.

## Note of 9 October 2026 (FS06 re-run, stress test)

FS06 was re-run on the total-return-corrected panels (default since 5 October 2026); old results in `results/_archive_2026-10-03_FS06/`. Same 15 trials, no new ones. New t values: L/S net US −2.88 (was −2.83, now past the gate), EU −2.89 (−2.99), UK +0.34 (+0.70), DK −3.40, SCANDI −2.06 (−2.04), World −1.49 (−1.15); long-only alpha US −3.23 (−3.17), EU −2.89 (−2.95). The table above is as built on 3 October; `ledger.py` will pick up the new values at the next full rebuild. FS06 still has 0 positive passes, now 5 significantly negative cells (L/S US, EU, DK; long-only US, EU), all of them negative Benjamini–Hochberg survivors. The sensitivity checks in FS06 §8.1 (`results_fs06_trfix/sens.py`) are reported, not trials. Also note: the "passed the factsheet's own gate" column counts |t| > 2.87 in either direction; for FS06 all are negative.

## Note of 29 October 2026 (FS14 shortlist chosen in sample)

FS14's SHORT book (low beta and 12-1 momentum everywhere; debt issuance and profit growth in the US) was taken from the
FS13/FS13c results for Feb 2013 – Aug 2026, which is the same window FS14 then tested on (`PREREG_FS14.md` §1 and the
SHORT definition). The result "combining loses to the shortlist, t −3.86" therefore carries the selection bias of a
best-of-battery pick (Novy-Marx 2015: picking the best k of n signals is biased almost like picking the best of n^k).
The FS14 trials stand as registered; read the SHORT comparison as an upper bound for the shortlist, not as evidence
that combining fails. Flagged by the combination-methods review (`Library/reports/LIT_COMBINATION_METHODS_2026-10-29.md`).
Any future test of a combination against a shortlist uses a shortlist fixed before its test window.


## Note of 30 October 2026 (FS31 run, Amendment 1)

FS31 was run twice. Run 1 (as signed) used Item 703 buyback values with ~1,000x share-count errors at the top of T1's
ranking (FactSet 10-Q 2014 at 19x its market cap; confirmed wrong by the cash-flow statements). Amendment 1
(`planning/PREREG_FS31_AMENDMENT1.md`, approved by Henrik after run 1) checks each stock-month's 4-quarter Item 703 sum
against the latest annual cash-flow repurchases known at the time (missing if more than 3x; without a cash-flow figure,
a quarter above 50 % of market cap is missing). The verdicts are the same in both runs: T4 passes Holm, T1-T3 fail.
Run 2 is the result of record; run 1 is kept in `results_fs31/fs31_results_run1_before_amendment1.json`. The amendment
was made after seeing returns and is weaker evidence than a rule fixed before the run.

**Dated note (2026-12-04, robustness, reported only; no verdict changed).** EU/UK fundamentals panel v2.1:
- 22,974 quarterly filler rows that leaked the next report were dropped.
- Synonym fields were added.
- eu_value_prof.london_unit now uses the EODHD listing currency with a per-observation fallback (sha 9d170065ce16d1eb; caches versioned `_v21`).

Effects:
- **Signal Lab EU composites:** 2–13% of stock-months change decile, with no sign flips. The largest move is UK e_value, proxy L/S t 1.12 → 0.71.
- **FS22:** inputs unchanged (annual rows only; 0.41% equity fills).
- **FS30 Europe fidelity:** 0.327 → 0.328, so H1/H2 stay dropped.

Details: `Research/data_quality/robust_v21_2026-12-04/ROBUSTNESS_PANEL_V21_2026-12-04.md`.


## Note of 9 December 2026 (TOP5 long-only model portfolios: ten descriptive looks, entered after the run)

Henrik asked for top 5 model portfolios of 30–50 positions (Project 11 session, 9 Dec 2026) and decided the same morning
that the runs are entered here. **Nothing was pre-registered; the rows were written after the returns were seen.** They
count as looks on the 2013–2026 window, which is also the window the style set and the 80/50 rule of FS26 were chosen on.
Recipe: long-only, equal weight, the best names per sector × area bucket on the six Picasso-lite + momentum styles
(FS26 candidate C scores), monthly, no buffer, slots equal per bucket and capped at 30% of the bucket (Scandi 40%),
one line per company; net of 10 bp per side; excess over the equal-weighted universe of the same names, Feb 2013 – Nov 2026
(166 months); t = plain t of the monthly excess return. Data: frozen FS26 code and the 2026-11 forward-record cache
(fundamentals panel before v2.1). Files: `ClaudeCode/_private_research/top5_portfolios_2026-12-09/` (README.md, bt2.py).

| Look | Portfolio | Universe | Excess a year | t | 2013–19 / 2020–26 |
|---|---|---|---|---|---|
| TOP5-1 | Euro 40 | EU panel | +2.11% | 1.84 | −0.28% / +4.51% |
| TOP5-2 | UK 40 | UK, with investment trusts | +2.04% | 1.63 | +0.69% / +3.38% |
| TOP5-3 | Europe 50 | UK + EU (World panel, USD), with trusts | +1.47% | 1.29 | −1.39% / +4.34% |
| TOP5-4 | Global 50 | US + UK + EU (USD), with trusts | +0.82% | 0.75 | −1.04% / +2.69% |
| TOP5-5 | US + EU 50 | US + EU (USD) | +0.05% | 0.04 | −1.88% / +1.98% |
| TOP5-6 | Scandi 30 | SCANDI panel | −0.73% | −0.65 | −1.41% / −0.05% |
| TOP5-7 | US 50 | US (S&P 500 PIT, USD) | −1.5% | −1.3 | negative in both halves (first pass, before the one-line-per-company rule) |
| TOP5-8 | UK 40 ex trusts | UK without 129 investment trusts and listed funds | +1.53% | 1.14 | −0.18% / +3.23% |
| TOP5-9 | Europe 50 ex trusts | UK ex trusts + EU (USD) | +1.51% | 1.27 | −1.37% / +4.39% |
| TOP5-10 | Global 50 ex trusts | US + UK ex trusts + EU (USD) | +0.61% | 0.55 | −1.34% / +2.57% |

No look passes the factsheet gate (|t| > 2.87) or any programme-wide bar. Looks 1–6 were computed twice (before and after
the one-line-per-company rule; the rows show the second run; the first differed by at most 0.3 points a year). Looks 8–10
followed Henrik's decision to take investment trusts out of the UK universe (flag built from today's EODHD records and
applied to the whole history). The trial count at the top of this file and `results/trial_ledger.csv` are built by
`code/ledger.py` and do not include these ten rows: add 10 when quoting the programme-wide count.

**Addition, same morning (9 Dec 2026).** | TOP5-11 | Scandi 30, bucket cap 45% | SCANDI panel | −0.34% | −0.34 | −1.09% / +0.40% |
Look TOP5-6 held only 28 names today (the 40% bucket cap after the one-line-per-company rule); the cap was widened to 45%
so the book holds 30, and the portfolio was run again. That makes eleven looks: add 11, not 10, to the programme-wide count.
Also built the same morning, without any new return: style exposure of the holdings over time, and 30-name entry lists
for DKK 500,000 (no backtest of the 30-name cut).

**Second addition, same morning (9 Dec 2026, about 04:40): six more looks, TOP5-12 to TOP5-17.** Henrik chose 30 names as
the main book and refreshed data. Same recipe with 30 slots, UK investment trusts out, on the current Factsheets code with
cache `cache_sp500_pit_reg_wx_2026-11_e20261130` (cleaning v3b) and the fundamentals panel v2.1; `bt3.py`. Feb 2013 – Nov 2026.

| Look | Portfolio | Excess a year | t | 2013–19 / 2020–26 |
|---|---|---|---|---|
| TOP5-12 | Europe 30 (UK ex trusts + EU, USD) | +2.99% | 2.19 | +1.25% / +4.73% |
| TOP5-13 | Euro 30 | +1.30% | 0.98 | −1.25% / +3.85% |
| TOP5-14 | UK 30 ex trusts | +0.87% | 0.59 | +0.08% / +1.66% |
| TOP5-15 | Global 30 (USD) | +0.74% | 0.56 | −0.85% / +2.34% |
| TOP5-16 | US + EU 30 (USD) | +0.07% | 0.05 | −1.07% / +1.21% |
| TOP5-17 | Scandi 30 | −0.57% | −0.56 | −1.84% / +0.71% |

Seventeen looks in all: add 17 to the programme-wide count. The best t (2.19) is the maximum of 17 correlated looks and is
below the factsheet gate (2.87); the ranking of the books changed between the 40/50-name and the 30-name versions.
Correction to the note above: the first eleven looks did not use "the panel before v2.1" throughout; their value and
profitability styles came from the cached old panel, the other four styles from the v2.1 file.
The six 30-name books were frozen as paper books of DKK 500,000 on 9 Dec 2026 (`Project20 Investments/forward/top5`,
entry at the 4 Dec closes). That record is descriptive: no hypothesis, no gate, not a forward trial.


**Third addition, same morning (9 Dec 2026, about 04:50): eighteen more looks, TOP5-18 to TOP5-35 (rebalance sensitivity).**
Henrik asked to see the 30-name books at weekly, monthly and quarterly rebalancing. Engine: `bt4.py`, the daily engine of
`picasso_fast.py` made long-only (fundamental styles from the latest month-end, value re-priced and 12-1 momentum recomputed
on the rebalance day, weights drift, 10 bp per side from drifted to target weights; benchmark = the month-end universe,
equal-weighted daily). Same data as TOP5-12 to 17 (panel v2.1, cleaning v3b), Feb 2013 – Nov 2026.

| Look | Portfolio, rebalance | Excess a year | t | 2013–19 / 2020–26 | Turnover a year |
|---|---|---|---|---|---|
| TOP5-18 | Europe 30, weekly | +1.68% | 1.21 | +0.15% / +3.21% | 8.0× |
| TOP5-19 | Europe 30, monthly | +2.41% | 1.65 | +0.46% / +4.36% | 3.8× |
| TOP5-20 | Europe 30, quarterly | +1.97% | 1.45 | +0.03% / +3.91% | 1.9× |
| TOP5-21 | UK 30, weekly | +1.13% | 0.80 | −0.29% / +2.56% | 7.1× |
| TOP5-22 | UK 30, monthly | +1.05% | 0.75 | −0.24% / +2.34% | 3.3× |
| TOP5-23 | UK 30, quarterly | +2.24% | 1.67 | +0.25% / +4.23% | 1.8× |
| TOP5-24 | Euro 30, weekly | +0.63% | 0.49 | −1.79% / +3.05% | 6.3× |
| TOP5-25 | Euro 30, monthly | +0.71% | 0.55 | −1.70% / +3.13% | 3.0× |
| TOP5-26 | Euro 30, quarterly | +0.96% | 0.72 | −1.52% / +3.43% | 1.6× |
| TOP5-27 | Global 30, weekly | +0.18% | 0.13 | −1.77% / +2.12% | 8.7× |
| TOP5-28 | Global 30, monthly | +0.35% | 0.25 | −1.47% / +2.18% | 4.2× |
| TOP5-29 | Global 30, quarterly | +0.11% | 0.08 | −1.25% / +1.47% | 2.2× |
| TOP5-30 | US + EU 30, weekly | −0.45% | −0.33 | −1.21% / +0.30% | 7.7× |
| TOP5-31 | US + EU 30, monthly | −0.31% | −0.22 | −1.63% / +1.02% | 3.9× |
| TOP5-32 | US + EU 30, quarterly | −0.58% | −0.44 | −2.26% / +1.11% | 2.0× |
| TOP5-33 | Scandi 30, weekly | −1.11% | −1.07 | −2.16% / −0.06% | 4.2× |
| TOP5-34 | Scandi 30, monthly | −0.44% | −0.43 | −1.52% / +0.64% | 2.0× |
| TOP5-35 | Scandi 30, quarterly | −0.60% | −0.60 | −2.44% / +1.25% | 1.1× |

Thirty-five looks in all: add 35 to the programme-wide count. No frequency is better across the books: weekly is never
the best of the three and roughly doubles turnover; quarterly is best for UK and Euro, monthly for Europe, Global, US + EU
and Scandi. The monthly rows differ from TOP5-12 to 17 (e.g. Europe 30 +2.41%, t 1.65, against +2.99%, t 2.19) only through
the engine (re-priced value, daily momentum, daily benchmark): that gap is noise of the same size as the differences
between frequencies. No look passes the factsheet gate.


**Fourth addition, same morning (9 Dec 2026, about 05:45): the "transition" grid, 114 more looks (149 in all).**
Henrik asked for buttons that step from the base book to a Sharpe-steered one. Grid, fixed before it was run
(`PREREG_DRAFT_TOP5_SHARPE_2026-12-09.md` was written first and names its one configuration): names 30 / 50 (Scandi 30
only) x low-volatility tilt off / on (seventh style: low 63-day volatility, ranked inside the bucket) x rebalance weekly /
monthly / quarterly = 66 books, each also with a volatility-target line (exposure = min(1, 10% / the book's own 63-day
realised volatility), set at month-ends, cash earns nothing; this breaks the fully-invested rule) = 132 return series, of
which 18 repeat TOP5-18 to 35. Engine `bt5.py` (bt4 with the two levers), same data. Sharpe without a risk-free rate.

| Book | Names | Low-vol tilt | Rebalance | Excess a year | t | Sharpe | Universe | Sharpe with vol target |
|---|---|---|---|---|---|---|---|---|
| Euro | 30 | off | weekly | +0.63% | 0.49 | 0.91 | 0.80 | 0.87 |
| Euro | 30 | off | monthly | +0.71% | 0.55 | 0.92 | 0.80 | 0.86 |
| Euro | 30 | off | quarterly | +0.96% | 0.72 | 0.95 | 0.80 | 0.87 |
| Euro | 30 | on | weekly | +0.79% | 0.49 | 1.06 | 0.79 | 1.01 |
| Euro | 30 | on | monthly | +1.86% | 1.17 | 1.15 | 0.79 | 1.10 |
| Euro | 30 | on | quarterly | +0.76% | 0.50 | 1.05 | 0.79 | 1.01 |
| Euro | 50 | off | weekly | +0.95% | 0.97 | 0.95 | 0.80 | 0.91 |
| Euro | 50 | off | monthly | +1.50% | 1.45 | 0.99 | 0.80 | 0.95 |
| Euro | 50 | off | quarterly | +1.26% | 1.17 | 0.97 | 0.80 | 0.92 |
| Euro | 50 | on | weekly | +0.36% | 0.27 | 0.99 | 0.79 | 0.95 |
| Euro | 50 | on | monthly | +1.13% | 0.89 | 1.04 | 0.79 | 1.00 |
| Euro | 50 | on | quarterly | +1.08% | 0.85 | 1.04 | 0.79 | 0.99 |
| UK | 30 | off | weekly | +1.13% | 0.80 | 0.65 | 0.58 | 0.60 |
| UK | 30 | off | monthly | +1.05% | 0.75 | 0.64 | 0.58 | 0.59 |
| UK | 30 | off | quarterly | +2.24% | 1.67 | 0.72 | 0.58 | 0.63 |
| UK | 30 | on | weekly | +0.11% | 0.07 | 0.67 | 0.58 | 0.58 |
| UK | 30 | on | monthly | +0.20% | 0.14 | 0.67 | 0.58 | 0.57 |
| UK | 30 | on | quarterly | +1.57% | 1.04 | 0.77 | 0.58 | 0.69 |
| UK | 50 | off | weekly | +1.37% | 1.21 | 0.70 | 0.58 | 0.64 |
| UK | 50 | off | monthly | +2.27% | 1.80 | 0.76 | 0.58 | 0.70 |
| UK | 50 | off | quarterly | +2.66% | 2.24 | 0.78 | 0.58 | 0.70 |
| UK | 50 | on | weekly | +1.59% | 1.34 | 0.75 | 0.58 | 0.67 |
| UK | 50 | on | monthly | +1.81% | 1.54 | 0.76 | 0.58 | 0.69 |
| UK | 50 | on | quarterly | +2.20% | 1.72 | 0.81 | 0.58 | 0.74 |
| Europe | 30 | off | weekly | +1.68% | 1.21 | 0.61 | 0.53 | 0.50 |
| Europe | 30 | off | monthly | +2.41% | 1.65 | 0.66 | 0.53 | 0.55 |
| Europe | 30 | off | quarterly | +1.97% | 1.45 | 0.62 | 0.53 | 0.50 |
| Europe | 30 | on | weekly | +0.29% | 0.18 | 0.63 | 0.52 | 0.50 |
| Europe | 30 | on | monthly | +0.64% | 0.41 | 0.66 | 0.52 | 0.54 |
| Europe | 30 | on | quarterly | +0.67% | 0.47 | 0.63 | 0.52 | 0.51 |
| Europe | 50 | off | weekly | +1.04% | 0.88 | 0.61 | 0.53 | 0.50 |
| Europe | 50 | off | monthly | +1.17% | 0.97 | 0.61 | 0.53 | 0.50 |
| Europe | 50 | off | quarterly | +2.35% | 2.03 | 0.69 | 0.53 | 0.54 |
| Europe | 50 | on | weekly | +0.03% | 0.02 | 0.61 | 0.52 | 0.48 |
| Europe | 50 | on | monthly | +0.17% | 0.12 | 0.63 | 0.52 | 0.49 |
| Europe | 50 | on | quarterly | +0.55% | 0.41 | 0.65 | 0.52 | 0.52 |
| Global | 30 | off | weekly | +0.18% | 0.13 | 0.73 | 0.73 | 0.65 |
| Global | 30 | off | monthly | +0.35% | 0.25 | 0.75 | 0.73 | 0.66 |
| Global | 30 | off | quarterly | +0.11% | 0.08 | 0.72 | 0.73 | 0.64 |
| Global | 30 | on | weekly | −0.92% | −0.58 | 0.77 | 0.73 | 0.70 |
| Global | 30 | on | monthly | −0.40% | −0.24 | 0.81 | 0.73 | 0.75 |
| Global | 30 | on | quarterly | +0.22% | 0.14 | 0.82 | 0.73 | 0.77 |
| Global | 50 | off | weekly | −0.07% | −0.06 | 0.72 | 0.73 | 0.64 |
| Global | 50 | off | monthly | +0.52% | 0.44 | 0.76 | 0.73 | 0.67 |
| Global | 50 | off | quarterly | +0.41% | 0.37 | 0.75 | 0.73 | 0.67 |
| Global | 50 | on | weekly | −0.81% | −0.57 | 0.79 | 0.73 | 0.71 |
| Global | 50 | on | monthly | −0.52% | −0.38 | 0.80 | 0.73 | 0.73 |
| Global | 50 | on | quarterly | −0.26% | −0.20 | 0.80 | 0.73 | 0.72 |
| US + EU | 30 | off | weekly | −0.45% | −0.33 | 0.80 | 0.83 | 0.71 |
| US + EU | 30 | off | monthly | −0.31% | −0.22 | 0.82 | 0.83 | 0.73 |
| US + EU | 30 | off | quarterly | −0.58% | −0.44 | 0.79 | 0.83 | 0.72 |
| US + EU | 30 | on | weekly | −0.71% | −0.43 | 0.91 | 0.83 | 0.86 |
| US + EU | 30 | on | monthly | −0.72% | −0.47 | 0.89 | 0.83 | 0.86 |
| US + EU | 30 | on | quarterly | −0.70% | −0.45 | 0.89 | 0.83 | 0.84 |
| US + EU | 50 | off | weekly | −1.10% | −0.98 | 0.77 | 0.83 | 0.70 |
| US + EU | 50 | off | monthly | −0.32% | −0.28 | 0.84 | 0.83 | 0.76 |
| US + EU | 50 | off | quarterly | −0.11% | −0.09 | 0.84 | 0.83 | 0.79 |
| US + EU | 50 | on | weekly | −0.71% | −0.49 | 0.90 | 0.83 | 0.87 |
| US + EU | 50 | on | monthly | −0.57% | −0.42 | 0.91 | 0.83 | 0.87 |
| US + EU | 50 | on | quarterly | −1.68% | −1.27 | 0.80 | 0.83 | 0.76 |
| Scandi | 30 | off | weekly | −1.11% | −1.07 | 0.90 | 0.95 | 0.82 |
| Scandi | 30 | off | monthly | −0.44% | −0.43 | 0.96 | 0.95 | 0.90 |
| Scandi | 30 | off | quarterly | −0.60% | −0.60 | 0.92 | 0.95 | 0.84 |
| Scandi | 30 | on | weekly | −0.35% | −0.32 | 1.03 | 0.95 | 0.98 |
| Scandi | 30 | on | monthly | −1.12% | −1.02 | 0.97 | 0.95 | 0.93 |
| Scandi | 30 | on | quarterly | −0.74% | −0.71 | 0.96 | 0.95 | 0.91 |

Average change in Sharpe across the grid: low-volatility tilt +0.05, 50 names instead of 30 +0.01, volatility
target -0.07 (it lowers volatility and drawdown but also Sharpe: in this window the exposure cuts gave up more return than the risk they removed). Highest Sharpe in the grid: Euro 30, tilt on, monthly, 1.15
(universe 0.79), the maximum of 132 series. The tilt raises Sharpe by lowering volatility; it lowers the excess
return in most books. Nothing is selected from this grid; the draft pre-registration is unsigned and not run.


**Fifth addition, same morning (9 Dec 2026, about 06:40): US only and 100 names, 96 more looks (245 in all).**
Henrik asked for a US-only book (surprised that US + EU is weak) and for 100 names "to rule out that angle". Same engine
(`bt5.py`), same fixed levers. US = S&P 500 point-in-time, USD. 100 names: bucket cap 30%, except Euro and UK, where 100
names are about 40% of the universe and the cap is 45%. Engine change: a book now rebalances when the universe has at least
names + 10 stocks (was 2 x names); this changes no earlier row. 48 new books (US at 30, 50 and 100 names x tilt x rebalance = 18; the five
other books at 100 names x tilt x rebalance = 30), each with its volatility-target line.

| Book | Names | Low-vol tilt | Rebalance | Excess a year | t | Sharpe | Universe | Sharpe with vol target |
|---|---|---|---|---|---|---|---|---|
| Euro | 100 | off | weekly | +0.32% | 0.53 | 0.87 | 0.80 | 0.82 |
| Euro | 100 | off | monthly | +0.95% | 1.38 | 0.92 | 0.80 | 0.86 |
| Euro | 100 | off | quarterly | +0.75% | 1.10 | 0.92 | 0.80 | 0.86 |
| Euro | 100 | on | weekly | +0.39% | 0.45 | 0.93 | 0.79 | 0.90 |
| Euro | 100 | on | monthly | +0.72% | 0.79 | 0.96 | 0.79 | 0.93 |
| Euro | 100 | on | quarterly | +0.78% | 0.88 | 0.95 | 0.79 | 0.92 |
| UK | 100 | off | weekly | +1.69% | 2.30 | 0.71 | 0.58 | 0.63 |
| UK | 100 | off | monthly | +1.62% | 2.08 | 0.71 | 0.58 | 0.63 |
| UK | 100 | off | quarterly | +2.06% | 2.62 | 0.74 | 0.58 | 0.67 |
| UK | 100 | on | weekly | +1.40% | 1.59 | 0.73 | 0.58 | 0.65 |
| UK | 100 | on | monthly | +1.61% | 1.79 | 0.75 | 0.58 | 0.67 |
| UK | 100 | on | quarterly | +1.16% | 1.27 | 0.71 | 0.58 | 0.64 |
| Europe | 100 | off | weekly | +1.03% | 1.16 | 0.63 | 0.53 | 0.50 |
| Europe | 100 | off | monthly | +1.12% | 1.20 | 0.63 | 0.53 | 0.52 |
| Europe | 100 | off | quarterly | +1.33% | 1.48 | 0.64 | 0.53 | 0.51 |
| Europe | 100 | on | weekly | +0.70% | 0.63 | 0.64 | 0.52 | 0.52 |
| Europe | 100 | on | monthly | +0.83% | 0.72 | 0.65 | 0.52 | 0.53 |
| Europe | 100 | on | quarterly | +1.54% | 1.35 | 0.70 | 0.52 | 0.58 |
| Global | 100 | off | weekly | -0.84% | -0.89 | 0.71 | 0.73 | 0.63 |
| Global | 100 | off | monthly | -0.88% | -0.91 | 0.71 | 0.73 | 0.63 |
| Global | 100 | off | quarterly | -0.27% | -0.28 | 0.76 | 0.73 | 0.65 |
| Global | 100 | on | weekly | -1.14% | -0.91 | 0.76 | 0.73 | 0.69 |
| Global | 100 | on | monthly | -1.22% | -0.99 | 0.76 | 0.73 | 0.69 |
| Global | 100 | on | quarterly | -1.15% | -0.95 | 0.75 | 0.73 | 0.69 |
| US + EU | 100 | off | weekly | -1.13% | -1.20 | 0.81 | 0.83 | 0.76 |
| US + EU | 100 | off | monthly | -0.70% | -0.73 | 0.84 | 0.83 | 0.78 |
| US + EU | 100 | off | quarterly | -0.58% | -0.62 | 0.85 | 0.83 | 0.79 |
| US + EU | 100 | on | weekly | -1.43% | -1.11 | 0.85 | 0.83 | 0.82 |
| US + EU | 100 | on | monthly | -1.16% | -0.91 | 0.87 | 0.83 | 0.83 |
| US + EU | 100 | on | quarterly | -1.21% | -0.97 | 0.85 | 0.83 | 0.82 |
| US | 30 | off | weekly | -1.19% | -0.86 | 0.77 | 0.85 | 0.67 |
| US | 30 | off | monthly | -0.81% | -0.59 | 0.81 | 0.85 | 0.71 |
| US | 30 | off | quarterly | -0.27% | -0.18 | 0.82 | 0.85 | 0.74 |
| US | 30 | on | weekly | -0.67% | -0.42 | 0.90 | 0.85 | 0.82 |
| US | 30 | on | monthly | -0.92% | -0.57 | 0.87 | 0.85 | 0.80 |
| US | 30 | on | quarterly | -1.52% | -0.92 | 0.80 | 0.85 | 0.76 |
| US | 50 | off | weekly | -1.88% | -1.53 | 0.74 | 0.85 | 0.64 |
| US | 50 | off | monthly | -1.97% | -1.67 | 0.74 | 0.85 | 0.65 |
| US | 50 | off | quarterly | -1.28% | -1.09 | 0.78 | 0.85 | 0.70 |
| US | 50 | on | weekly | -2.32% | -1.64 | 0.77 | 0.85 | 0.71 |
| US | 50 | on | monthly | -2.04% | -1.43 | 0.79 | 0.85 | 0.74 |
| US | 50 | on | quarterly | -1.82% | -1.27 | 0.79 | 0.85 | 0.76 |
| US | 100 | off | weekly | -0.95% | -0.94 | 0.83 | 0.85 | 0.73 |
| US | 100 | off | monthly | -1.35% | -1.30 | 0.80 | 0.85 | 0.71 |
| US | 100 | off | quarterly | -0.93% | -0.91 | 0.83 | 0.85 | 0.73 |
| US | 100 | on | weekly | -1.84% | -1.43 | 0.82 | 0.85 | 0.78 |
| US | 100 | on | monthly | -1.72% | -1.32 | 0.84 | 0.85 | 0.80 |
| US | 100 | on | quarterly | -1.59% | -1.25 | 0.84 | 0.85 | 0.80 |

US only: the excess return is negative in all 18 versions (−0.3% to −2.3% a year; Sharpe 0.74–0.90 against 0.85 for the
equal-weighted S&P 500). Number of names: average change in Sharpe against 30 names is +0.00 at 50 and
-0.01 at 100; volatility falls by 0.3 points at 100 and the excess return by 0.3. The name
count is not a lever. Across all 114 books, 5 have t > 2 (four UK, one Europe; highest 2.62, UK 100 quarterly), none above the gate of 2.87.
Also computed, not looks (perfect foresight, no strategy): `hindsight_ceilings.json` and `hindsight_grid.json`.

**Note, 9 Dec 2026, about 07:30 (cost levels; no new books).** From today the cost model of record applies
(`planning/COST_MODEL_OF_RECORD_2026-12-09.md`, Henrik: "dårligere resultater men mere realisme"). The 114 Top 5 books above
were re-priced at 15 and 27 bp per side from their stored turnover (the same trades, no new selection): positive excess
return at 10 / 15 / 27 bp in 19 / 11 / 1 of 38 weekly books, 20 / 17 / 11 of 38 monthly and 21 / 19 / 16 of 38 quarterly;
t > 2 in 5 / 2 / 1 books. These are cost scenarios on looks already counted, not additional looks. Two drafts written, unsigned
and not run: `PREREG_FS33_DRAFT.md` (patient entry) and `PREREG_FS34_DRAFT.md` (partial trading).

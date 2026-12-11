# FACTSHEET FS19 · Robustness

### Is it a bug, a few lucky episodes, or a sector bet?

*Henrik Gjerning · Rude Investment Consulting · Project 10 sidebar: strategy factsheets · 2013–2026, momentum crashes also 1999–2013*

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
> Every number below is re-run. Registered verdicts are unchanged. FS19 is re-run here for the first time since the 2 October corrections, so its numbers moved more (US included).
> Comparison: `planning/RECHECK_2026-10-03_EODHD_CLEAN.md`.

| Key facts | |
|---|---|
| Pre-registration | `planning/PREREG_FS19.md`, saved to the Factsheets folder before any FS19 number was computed; no deviations |
| A. Engine tests | truncation (look-ahead), iid-noise, cheat-timing, cost accounting, beta neutrality |
| B. Stress episodes | 2015–16 sell-off, Q4 2018, COVID crash, COVID rebound, 2022 rate shock; momentum-crash regression (Daniel & Moskowitz 2016) |
| C. Sector neutrality | low beta and 12-1 momentum ranked within 11 sectors (static Morningstar/Yahoo map); **primary test** of FS19 |
| Primary test | pooled sector-neutral shortlist (US, EU, UK, Denmark, SCANDI): NW t > 2 and at least half the unrestricted return |

> **In one paragraph.** **The engine is clean and the result is not a sector bet, but "beta-neutral" low beta is not market-neutral.** The signals are identical when rebuilt from truncated data, they earn nothing on random noise, and the cost arithmetic adds up to the last decimal. Ranked within sectors, the shortlist keeps **+5.8% a year (t 3.05)** of its unrestricted +8.0%, so the primary test is **passed**. The warning is in the crash tests. The low-beta book, scaled to beta-neutral with estimated betas, still carries a realised market beta of about +0.3 to +0.6 in the US, UK, EU and World, because low betas drift up and high betas drift down. It lost 29% in the US in the COVID crash and 24% in 2022. Momentum did the hedging. The FS18 overlay as a whole stayed within a few per cent in every episode.

## A. Engine tests

| Test | What | Result | Verdict |
|---|---|---|---|
| 1. Truncation (look-ahead) | 19 signals rebuilt from data cut at Dec 2015, 2019, 2023 (US, EU, UK): 171 comparisons | identical signal values and name counts | **pass** |
| 2. Noise | 19 signals on iid noise, 5 seeds × US, EU: 190 gross L/S t-statistics | 5.3% have &#124;t&#124; > 1.96 (expected 5%); max &#124;t&#124; 2.92 | **pass** |
| 3. Cheat (timing) | next month's return as the signal vs this month's return | next month: t ≥ 236; this month: &#124;t&#124; ≤ 1.9 | **pass** |
| 4. Cost accounting | gross − net = cost + borrow + financing; cost = 10 bp × 2 × turnover | largest error 5e-17 | **pass** |
| 5. Beta neutrality | realised beta of the 'beta-neutral' books on the equal-weight universe | flagged if &#124;beta&#124; > 0.3: US low beta (+0.35), EU 12-1 momentum (-0.34), UK low beta (+0.33), World low beta (+0.53) | **flag** |


| Market | Low beta (beta-neutral): realised beta | 12-1 momentum (beta-neutral): realised beta |
|---|---|---|
| US | +0.35 | -0.28 |
| EU | +0.26 | -0.34 |
| UK | +0.33 | -0.22 |
| Denmark | +0.02 | -0.12 |
| SCANDI | +0.03 | -0.14 |
| World | +0.53 | -0.24 |


*Realised beta: full-sample regression of the gross book return on the equal-weight universe, 2013–2026. The legs are scaled with 12-month ex-ante betas, clipped to 0.2–3. Frazzini & Pedersen (2014) shrink betas towards 1 for exactly this reason; our books do not, so "beta-neutral" means ex ante, not realised.*

## B. Stress episodes

![Episodes](../figures/fs19_episodes.png)

| Market | Book | 2015–16 sell-off | Q4 2018 | COVID crash | COVID rebound | 2022 rate shock |
|---|---|---|---|---|---|---|
| US | market | -7% | -13% | -19% | +47% | -24% |
|  | low beta | +33% | +7% | -31% | -14% | -27% |
|  | 12-1 momentum | +19% | -1% | +10% | -14% | +6% |
|  | overlay | +9% | +3% | +2% | -5% | +3% |
|  | market + overlay | +2% | -11% | -18% | +41% | -21% |
| EU | market | -11% | -13% | -19% | +31% | -25% |
|  | low beta | +4% | +14% | -19% | -11% | -29% |
|  | 12-1 momentum | +36% | -8% | +11% | -4% | -7% |
|  | overlay | +9% | +3% | -1% | -2% | -6% |
|  | market + overlay | -4% | -10% | -20% | +29% | -30% |
| UK | market | -15% | -11% | -26% | +26% | -9% |
|  | low beta | -1% | -14% | -11% | +2% | -16% |
|  | 12-1 momentum | -21% | -6% | +3% | -7% | +3% |
|  | overlay | -5% | -4% | -3% | +2% | -2% |
|  | market + overlay | -19% | -15% | -28% | +30% | -10% |
| Denmark | market | +4% | -12% | -13% | +51% | -24% |
|  | low beta | +2% | -14% | -8% | -22% | +10% |
|  | 12-1 momentum | +26% | -3% | +7% | +2% | -17% |
|  | overlay | +8% | -5% | -1% | -5% | -1% |
|  | market + overlay | +12% | -16% | -14% | +45% | -24% |
| SCANDI | market | -8% | -16% | -14% | +34% | -26% |
|  | low beta | +14% | -2% | -9% | -12% | +1% |
|  | 12-1 momentum | +12% | -4% | +6% | -1% | -9% |
|  | overlay | +9% | -4% | -1% | -3% | -3% |
|  | market + overlay | +0% | -19% | -15% | +31% | -28% |
| World | market | -13% | -13% | -23% | +46% | -28% |
|  | low beta | +9% | +0% | -27% | +4% | -27% |
|  | 12-1 momentum | +12% | -4% | +8% | -3% | +5% |
|  | overlay | +5% | -2% | -2% | +1% | -2% |
|  | market + overlay | -9% | -16% | -25% | +47% | -30% |


*Books as in FS18: beta-neutral with the turnover buffer, FS16 costs at $50m per book, borrow and financing; overlay at 5% volatility; market = size-weighted universe (World in USD).*

- **Low beta** protects in slow sell-offs (2015–16) but not in fast crashes or rate shocks: it fell with the market in the COVID crash and in 2022 in the US, EU and World.
- **Momentum** was positive in the COVID crash in all six markets and mostly lost only a few per cent in the rebound.
- **The overlay** kept every episode within ±8%. It adds little protection to a market portfolio; its job is return per unit of risk (FS18).

### Momentum crashes (Daniel & Moskowitz 2016)

| Sample | Bear months | Bear × market coefficient (t) | Market coefficient |
|---|---|---|---|
| US | 4 | -0.28 (t -1.2) * | -0.28 |
| EU | 7 | +1.44 (t +2.6) * | -0.32 |
| UK | 21 | -0.70 (t -1.4) | -0.07 |
| Denmark | 21 | -0.31 (t -1.9) | -0.11 |
| SCANDI | 10 | -0.20 (t -2.5) * | -0.09 |
| World | 10 | +0.10 (t +0.9) * | -0.24 |
| America 1999–2013 | 51 | -0.47 (t -1.6) | +0.12 |
| Europe 1999–2013 | 68 | -0.42 (t -1.6) | -0.10 |
| UK 1999–2013 | 47 | +0.17 (t +0.4) | -0.17 |
| Denmark 1999–2013 | 43 | -0.23 (t -1.3) | -0.01 |
| ART pooled | 209 | -0.28 (t -1.9) | -0.02 |


*Momentum (beta-neutral, net) regressed on the equal-weight market, a bear dummy (market down over the previous 24 months) and their product; Newey–West t (ART pooled: White). A negative bear × market coefficient means momentum loses when markets rebound after a bear market. \* fewer than 12 bear months: not interpretable (the US t of −12 rests on 3 months).*

2013–2026 has almost no bear-market states, so the crash risk cannot be tested there. In 1999–2013 the sign is the one Daniel & Moskowitz report (pooled coefficient -0.28, t -1.9), and FS15 showed the spring-2009 momentum loss of −42%. The risk is real, it just did not show up in our main sample.

## C. Sector neutrality

| Market | Sector coverage | Shortlist, unrestricted | Shortlist, within sectors (t) | Sector component | Correlation within vs unrestricted | Low beta, within sectors | Momentum, within sectors |
|---|---|---|---|---|---|---|---|
| US | 93% | +4.7% | +2.6% (t +0.9) | +1.6% | 0.89 | +5.3% | -0.1% |
| EU | 70% | +12.4% | +9.6% (t +3.8) | +2.2% | 0.82 | +10.1% | +9.2% |
| UK | 24% | +17.1% | +15.4% (t +3.7) | +1.5% | 0.92 | +18.9% | +11.9% |
| Denmark | 70% | +3.3% | -0.6% (t -0.2) | +2.2% | 0.75 | +2.2% | -3.3% |
| SCANDI | 70% | +2.4% | +2.0% (t +0.9) | +1.4% | 0.76 | +3.4% | +0.5% |
| World | 65% | +8.2% | +8.2% (t +3.0) | +0.1% | 0.94 | +10.0% | +6.4% |


*Net of 10 bp per side, borrow and financing; beta-neutral legs, no buffer. Coverage: share of stocks with a sector label; the rest form one "unclassified" group. UK coverage is low because many FTSE 250 members are investment trusts missing from the sector caches. Sector component: book sorted on the sector-average signal.*

Across the five markets, about two thirds of the shortlist's return comes from picking stocks within sectors, and the sector bets add the rest. The within-sector book is highly correlated with the unrestricted one. The exception is Denmark, where 19 stocks spread over 11 sectors leave nothing to rank within a sector.

## Caveats

- Sector labels are today's, applied to all years.
- The truncation test covers the price library, not the US fundamental composites (their point-in-time logic is the filing-date lag in FS13b).
- The noise test checks the engine's timing and statistics, not the economic content of any signal.
- FS19 adds 44 trials to the ledger (now 825).

## References

- Daniel, K. & Moskowitz, T. J. (2016). Momentum crashes. *Journal of Financial Economics* 122(2), 221–247.
- Frazzini, A. & Pedersen, L. H. (2014). Betting against beta. *Journal of Financial Economics* 111(1), 1–25.
- Moskowitz, T. J. & Grinblatt, M. (1999). Do industries explain momentum? *Journal of Finance* 54(4), 1249–1290.
- Asness, C. S., Frazzini, A. & Pedersen, L. H. (2014). Low-risk investing without industry bets. *Financial Analysts Journal* 70(4), 24–41.
- Bailey, D. H., Borwein, J., López de Prado, M. & Zhu, Q. J. (2014). Pseudo-mathematics and financial charlatanism. *Notices of the AMS* 61(5), 458–471.

## Reproduce

`planning/PREREG_FS19.md` → `code/fs19_engine.py` (→ `results/fs19_engine.json`), `code/fs19.py` (→ `results/fs19.json`; uses `sectors.py`, `fs18.py`) → `code/build_fs19.py`. Sector source files are private.

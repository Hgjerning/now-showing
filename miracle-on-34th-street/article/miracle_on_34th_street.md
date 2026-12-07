# Miracle on 34th Street: does Santa Claus visit Wall Street?

### Three famous calendar effects, tested only on the years after they were published. All three shrank. Santa is the one that still, narrowly, passes its own test.

![Now Showing](../figures/hero_miracle_34th_street.png)

*Henrik Gjerning · Rude Investment Consulting · Project 10, article A10 · Revised 8 October 2026; stress-tested 23 October 2026; publishes 8 December 2026*

<!-- interval:guess -->
> **The teaser asked.** 1) Is it Santa, or just a good week for stocks? 2) Is Santa getting tired? 3) What happened to his siblings once they were published? *Answers at the end, before the verdict.*
<!-- /interval -->

> **In one paragraph.** What happens to a market anomaly once everyone knows about it? I took three famous calendar effects and tested each only on the years after it was published, against 10,000 sets of random windows of the same length. **All three shrank. On average they lost 61% of their edge over a random window (95% interval 14% to 93%),** close to the 58% McLean & Pontiff found for published anomalies; that is reported, not tested. The single estimates are noisy: the Santa Claus rally lost 52%, the turn of the month 57% and the FOMC-day return 73%, and two of the three intervals include zero. **1 of 3 pre-registered tests passed:** Santa beat a random seven-session window by +0.93 pts since 1972 (p = 0.013, gate 0.0167). It passes only its own gate: across all 302 tests in this programme it does not stand out (Benjamini–Hochberg q 0.12). His edge is smaller in recent years (+7.34 pts since 2010), but that decline was not a registered test. The turn of the month narrowly fails (p = 0.026); the FOMC-day return fails after 2011 (p = 0.23). The data show that the effects weakened after publication. They do not show why.

![Figure 1](../figures/fig4_where_the_anomaly_died.png)

**Statistics box.** Pre-registered tests (25 September 2026): mean event-window return against the mean of the same number of random windows of the same length, 10,000 draws, seed 42 (Project3 engine, unchanged), placebo windows drawn from the whole 1928–2026 history. Three trials, one-sided p < 0.0167 plus a positive excess in both halves. A09-1 Santa **pass** (p 0.0128); A09-2 turn of the month fail (p 0.0257); A09-3 FOMC day fail (p 0.2329). **Verdict: 1 of 3**, as registered. These are index series, so the programme's corrected-stock-list rule (23 October) does not apply. All three predictions held. Programme-wide (302 trials, Benjamini–Hochberg): Santa q 0.12, which survives no programme gate. Reported, not tested: the decay and its bootstrap intervals (10,000 draws), the fade, and the robustness checks of the 23 October stress test. S&P 500 price index; FOMC dates 1990–2023 only.

---

## 1. Three effects, three publication dates

Calendar effects are the oldest anomalies in finance and the easiest to test badly. Sullivan, Timmermann & White (2001) searched 9,452 calendar rules and found that none survived once the search itself was accounted for. Santa windows come in many variants (five days or seven, from Christmas or from mid-December). This article uses the canonical Hirsch window, fixed in the pre-registration before any number was computed. Almost any window has a positive average because stocks drift up, so "the market rose in window X" proves nothing. The right question is whether window X beats a *random* window of the same length. The honest sample is also the one the discoverer never saw.

| Effect | Claim | Published | Post-publication sample |
|---|---|---|---|
| Santa Claus rally | the last 5 sessions of December and first 2 of January are strong | Yale Hirsch, *Stock Trader's Almanac* (published since 1968), named in 1972 | Dec 1972 → Jan 2026 |
| Turn of the month | the last day and first 3 days of a month carry most of the month's return | Ariel (1987); Lakonishok & Smidt (1988) | 1988 → 2026 |
| FOMC day | equities rise into scheduled Fed announcements | Lucca & Moench (2015), sample Sep 1994–2011 | 2012 → 2023 |

The publication dates are practical markers for when broad awareness became possible, not the day the market learned. Knowledge spread gradually through newsletters, citations and practice, so every before/after split here is approximate. The "pre-publication period" is also not the discoverers' own sample: Ariel's turn-of-month sample was 1963–81 and his window the first half of the month; the −1 to +3 window used here is Lakonishok & Smidt's.

All three trials were pre-registered with a gate and my predictions (`PREREGISTRATION_A09_2026-09-25.md`): a pass for Santa (about 60%), a narrow fail for the turn of the month, a fail for the FOMC day. All three held.

## 2. The decay: what publication did

**Table 1. Pre-publication period and after publication (excess over placebo, per window), with bootstrap intervals for the decay (reported, not tested)**

| Effect | Pre-publication period | After publication | Decay | 95% interval |
|---|---:|---:|---:|---|
| Santa Claus rally (pre = 1928–1971) | +1.92 pts (p 0.0001) | +0.93 pts (p 0.0128) | **52%** | [-2% to 86%] |
| Turn of the month (pre = 1928–1987) | +0.49 pts (p 0.0001) | +0.21 pts (p 0.0257) | **57%** | [7% to 96%] |
| FOMC-day return (pre = Lucca–Moench's years, 1994–2011) | +0.32 pts (p 0.0005) | +0.09 pts (p 0.2329) | **73%** | [-50% to 158%] |
| **Average of the three** | | | **61%** | **[14% to 93%]** |

![Figure 2](../figures/fig2_publication_decay.png)

McLean & Pontiff (2016) found that 97 published anomalies lost on average 58% of their return after publication. These three lost 61% on average. Read that carefully:

- **The pooled estimate excludes zero; the single ones mostly do not.** Santa's and the FOMC day's intervals reach below zero. The turn of the month's does not.
- **No single anomaly drives the average.** Dropping each in turn gives 54%, 62% and 65% (simple averages of the remaining two point estimates; reported, not tested).
- **Three anomalies are few.** That the average lands near 58% may partly be coincidence.
- **"Decay" is not all arbitrage.** The pre-publication numbers come from the periods in which the effects were found, so they are likely inflated by selection. McLean & Pontiff separate the two parts: returns are already about 26% lower out of sample before publication, and lower still after it. My split cannot separate them. Schwert (2003) and Marquering, Nisser & Valla (2006) also report calendar effects weakening after they became known.

The timing also matters (Figure 1). Santa kept about three-quarters of his pre-1972 edge in the first half of the post-publication sample and lost most of it only later. And the decline began **before** 1972: in the pre-publication Christmases the excess was +2.58 pts in 1928–1949 and +1.26 pts in 1950–1971 (1960s +0.59 pts; reported, not tested). A gradual fade that starts before the Almanac fits slow diffusion of knowledge, or changes in market structure, at least as well as a publication shock. For the FOMC day, several explanations fit: changes in the Fed's communication, more traders aware of it, and plain noise in only 96 meetings (Kurov, Wolfe & Gilbert, 2021, document the same disappearance). This data cannot tell them apart.

## 3. The pre-registered trials

**Table 2. The pre-registered trials**

| Trial | Effect and sample | Events | Mean window return | Placebo mean | Excess | p (one-sided) | Excess, 1st / 2nd half | Hit rate | Verdict |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| A09-1 | Santa Claus rally, Dec 1972 - Jan 2026 | 54 | +1.15% | +0.22% | **+0.93 pts** | 0.0128 | +1.46 pts / +0.40 pts | 72% | **PASS** |
| A09-2 | Turn of the month, 1988-01 - 2026-08 | 464 | +0.33% | +0.12% | **+0.21 pts** | 0.0257 | +0.35 pts / +0.07 pts | 59% | fail (narrow) |
| A09-3 | FOMC-day return (close to close), 2012-2023 | 96 | +0.12% | +0.03% | **+0.09 pts** | 0.2329 | +0.16 pts / +0.01 pts | 50% | fail |

![Figure 3](../figures/fig1_santa_vs_placebo.png)

Santa's window beat 98.7% of placebo draws and was positive in 72% of years. **It passes its own gate, but not comfortably:** p = 0.0128 against 0.0167, where the same test on the Christmases before 1972 gave p = 0.0001. The pass leans on the length of the sample. Since 2000 alone, Santa's excess is +0.58 pts with p = 0.15; since 2010 it is +0.07 pts. The recent decades on their own would not pass.

**Is the fade real? (reported, not tested).** The pre-registration only required both halves to be positive; it did not test whether the second half is smaller. Checked afterwards: the difference between the halves (1.06 pts) has a one-sided permutation p of 0.06; a linear trend across the 54 Christmases has t = -2.15; and Santa's own decay interval ([-2% to 86%]) includes zero. Suggestive, not established. The fall is also not a straight line: the 2000s were stronger than the 1990s (Table 3).

![Figure 4](../figures/fig3_santa_path.png)

**Table 3. Santa by decade (descriptive)**

| Decade | Christmases | Santa window, mean | Excess over placebo |
|---|---:|---:|---:|
| 1970s | 8 | +2.87% | +2.65 pts |
| 1980s | 10 | +1.33% | +1.11 pts |
| 1990s | 10 | +0.50% | +0.28 pts |
| 2000s | 10 | +1.61% | +1.39 pts |
| 2010s | 10 | +0.30% | +0.08 pts |
| 2020s | 6 | +0.28% | +0.06 pts |

The 2010s and 2020s are the weakest decades on record. Santa's gift over a random seven-session window is now close to zero.

## 4. What is Santa worth?

> The excess over a random seven-session window is roughly what an overlay earns, over and above random timing, by adding full equity exposure for the seven Santa sessions once a year and nothing otherwise: **0.93 pts a year** since 1972, before costs. Since 2000 it is 0.58 pts, and over the last ten Christmases 0.26 pts, about a quarter of a percent. Summed over all 54 Christmases, it comes to about 50 percentage points. The window is seven of roughly 252 trading days, under 3% of market time. A futures overlay is cheap to run; the binding constraint is size. A more realistic 10% tilt earns a tenth of the figures above, under 0.1% a year today. The overlay's annual Sharpe ratio is about 0.37: one noisy bet a year. Statistically detectable is not the same as economically useful.

## 5. Santa outside the S&P 500 (reported, not tested)

| Index / period | Christmases | Excess over placebo | p | Hit rate |
|---|---:|---:|---:|---:|
| MSCI World (mostly US stocks), 1972–2025 | 54 | +1.20 pts | 0.0005 | 78% |
| FTSE 100 (iShares ETF, ISF), 2000–2025 | 26 | +1.63 pts | 0.0016 | 85% |

Santa looks stronger in London and in the MSCI World index than in New York. The FTSE 100 row uses the iShares Core FTSE 100 ETF from 2000 (see the data note in section 6). These are post-1972 replications only: neither index was part of the trial, neither was tested before and after publication, and MSCI World is mostly US stocks in US dollars, so it is not independent of the S&P 500. Tax-year and holiday-liquidity stories differ across markets, so the London result is suggestive, nothing more.

## 6. Limits

1. **Publication dates are not sharp breakpoints.** Knowledge spread gradually, so the decay estimates are approximate.
2. **Persistence, not mechanism.** The placebo controls for market drift; it does not say why an effect faded. "Publication caused the decay" is a plausible reading, not a tested one.
3. **Three anomalies, wide intervals.** The average is informative; each single decay is not.
4. **The placebo is not seasonal.** Placebo windows are drawn from every month of 1928–2026, not from December. Against random windows that start in December, Santa's p is 0.038 and would miss the gate; the first four of the last five December sessions alone give p 0.036, so part of the window overlaps the turn-of-the-month and pre-holiday effects (Ariel, 1990). A placebo pool limited to the post-1972 years gives p 0.0075. All reported, not tested (23 October stress test). A02 used a same-season comparison from the start; A09 did not.
5. **Multiple testing.** Three trials in a programme that now counts 302. Santa's q of 0.12 survives no programme-wide gate.
6. **The FOMC-day return is close to close.** It includes the reaction to the statement itself, whereas Lucca & Moench measure 2pm to 2pm, before the announcement, from September 1994 (this test starts in January 1994). "No longer significant" is the right reading for 2012–23, not "gone".
7. **Data.** S&P 500 price index; dividends add about the same to every window, so they do not affect the comparison. *Data note, 2 December 2026:* the first published version took the S&P 500 and the FTSE 100 from Yahoo, whose terms do not allow automated downloads. The S&P 500 is now named from EODHD, which gives the identical series on every day since 1927, so no number changes. EODHD has no FTSE 100 index, so its row now uses the iShares Core FTSE 100 ETF (2000–2025, 26 Christmases) instead of the index from Yahoo (1984–2025, 42 Christmases: +1.50 pts, p 0.0002); on the same years the ETF and the index give +1.63 and +1.64 pts. FOMC dates stop in 2023: I had no verified calendar for 2024–26 and did not type dates from memory. McConnell & Xu (2008) found the turn-of-month effect still present to 2005, which fits its +0.35-pt first half here.

**A forward test.** A forward rule for this December (A09-F, `PREREGISTRATION_A09_F_santa_forward_DRAFT.md`) is drafted; it counts only once Henrik signs it, which must happen before 23 December 2026.

<!-- interval:joke -->
> **The teaser's questions, answered.**
>
> 1. **Is it Santa, or just a good week for stocks?** Santa, narrowly. Since 1972 the seven-session window averaged +1.15% against +0.22% for 54 random seven-session windows: +0.93 pts, p 0.013 against a gate of 0.0167, positive in 72% of years. It passes only its own gate: across the programme's 300 tests it does not stand out (q 0.12), and against random windows that also start in December it would miss the gate (p 0.038, reported, not tested) (section 3, Table 2; Limits).
> 2. **Is Santa getting tired?** Perhaps, but that was not tested. The excess was +1.46 pts in the first half of the post-1972 sample and +0.40 in the second, and +0.07 since 2010. The difference between the halves has a permutation p of 0.06, Santa's own decay interval (-2% to 86%) includes zero, and the decline had already begun before 1972 (+2.58 pts in 1928-49, +1.26 in 1950-71). In money, a 10% tilt now earns under 0.1% a year (sections 2-4, Table 3).
> 3. **What happened to his siblings once they were published?** Both shrank and both fail. Turn of the month: p 0.026, decay 57% [7% to 96%]. The FOMC-day return: p 0.23, decay 73% [-50% to 158%], although it was strong in 1994-2011. The three average 61% [14% to 93%], close to McLean & Pontiff's 58%; reported, not tested. The data show the effects weakened after publication; they do not show why (section 2, Table 1, Figure 2).
<!-- /interval -->

## 7. Verdict

The strongest result is not that Santa survives. It is that all three calendar effects were materially weaker after publication, by on average about as much as the wider anomaly literature reports, though each single estimate is uncertain. Santa still passes his own pre-registered test over fifty years, but across the programme he does not stand out, and his recent gift is small. The turn of the month is hard to tell from noise after publication, and the FOMC-day return is no longer significant. Yes, Virginia, there is still a Santa Claus rally, but a much smaller one. The data show that the effects weakened after publication; they do not show why.

<!-- research -->
## What I would research next

**Not researched here**

- Other calendar effects (Halloween, January, holidays).
- Christmases before 1928 (Lakonishok & Smidt's 1897 Dow data), as A02 did for the midterms.

**With more or better data**

- A verified FOMC calendar for 2024–2026.
- Futures data to test the window net of costs.

**With better analysis**

- A same-season placebo (windows that start in December), registered in advance.
- A registered test of the fade (first vs second half), rather than a reported split.
- An investable version with costs and taxes.
<!-- /research -->

## Reproduce

```bash
python code/run_calendar.py            # A09-1..3 and reported checks, results/summary.json
python code/decay_ci.py                # reported: decay intervals, decay path, Santa's economic size
python code/robustness_2026-10-23.py   # reported: stress-test checks (fade, seasonal placebo, pools)
python code/make_figures.py && python code/make_figures_review.py && python code/make_teaser_drawing.py
python code/build_article.py && python code/make_pdfs.py
```

## References

- Ariel, R. A. (1987). A monthly effect in stock returns. *Journal of Financial Economics*, 18(1).
- Ariel, R. A. (1990). High stock returns before holidays: existence and evidence on possible causes. *Journal of Finance*, 45(5).
- Bouman, S. & Jacobsen, B. (2002). The Halloween indicator, "Sell in May and go away": another puzzle. *American Economic Review*, 92(5).
- Haugen, R. A. & Lakonishok, J. (1988). *The Incredible January Effect*. Dow Jones-Irwin.
- Hirsch, Y. (founder; later editions J. A. Hirsch). *Stock Trader's Almanac*, published annually since 1968. Wiley.
- Kurov, A., Wolfe, M. H. & Gilbert, T. (2021). The disappearing pre-FOMC announcement drift. *Finance Research Letters*, 40.
- Lakonishok, J. & Smidt, S. (1988). Are seasonal anomalies real? A ninety-year perspective. *Review of Financial Studies*, 1(4).
- Lucca, D. O. & Moench, E. (2015). The pre-FOMC announcement drift. *Journal of Finance*, 70(1).
- Marquering, W., Nisser, J. & Valla, T. (2006). Disappearing anomalies: a dynamic analysis of the persistence of anomalies. *Applied Financial Economics*, 16(4).
- McConnell, J. J. & Xu, W. (2008). Equity returns at the turn of the month. *Financial Analysts Journal*, 64(2).
- McLean, R. D. & Pontiff, J. (2016). Does academic research destroy stock return predictability? *Journal of Finance*, 71(1).
- Schwert, G. W. (2003). Anomalies and market efficiency. In *Handbook of the Economics of Finance*, vol. 1B. Elsevier.
- Sullivan, R., Timmermann, A. & White, H. (2001). Dangers of data mining: the case of calendar effects in stock returns. *Journal of Econometrics*, 105(1).

*Not investment advice.*

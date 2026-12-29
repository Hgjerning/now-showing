# The Devil Wears Prada: do investment themes go out of fashion?

### 4.5 million newspaper articles, 18 themes, and what happened to the money

![Now Showing](../figures/hero_the_devil_wears_prada.png)

*Henrik Gjerning · Rude Investment Consulting · October 2026 · Project 10, article A13*

> **Correction of 28 December 2026.** An earlier version of this article, online on 28 December 2026, counted MJ as a cannabis fund from the start, but it held Latin American real estate until 26 December 2017; those prices have been removed and it now counts from January 2018. The average return in the 24 months after a HOT month moves from −4.4% to −4.5% (p from 0.21 to 0.20, observations from 530 to 526), and the text, tables and Figure 3 below show the corrected numbers. No conclusion changes: both tests still fail.

> **Second correction, 29 December 2026.** The return windows overlap (24 months after HOT, 12 after RISING), and simulations of this study show that the published standard errors are too small, by about 31% and 17%. Corrected, p is 0.33 for HOT (published: 0.20) and 0.92 for RISING (published: 0.98), and the 95% intervals are −18.3% to +15.0% and −9.0% to +1.7%. The RISING result is therefore not "right at the edge", as this article said. Both tests still fail.

<!-- interval:guess -->
> **The teaser asked.** 1) Which investment fashion was loudest in the early 1990s, and did it come back? 2) When a theme is at its loudest, is that the moment to sell? 3) Is it better to buy a theme early, while it is still rising? *Answers at the end, before the verdict.*
<!-- /interval -->

> **In one paragraph.** Investment themes move like fashion: they arrive, fill the magazines, fade, and some come back years later in a new cut. I counted how often 18 themes appear in about 4.2 million New York Times articles (1980–2026) and 0.27 million Guardian articles (1999–2026). The cycles are real and easy to see: gold in 1980, defence in the Reagan build-up, biotech around 1992 and 2000, dotcom in 2000, fracking in 2012, crypto and cannabis in 2022, and AI, space and defence again today. AI had a first wave in the early 1980s, smaller revivals around 2009 and 2017–19, and is now about 20 times as loud as in the 1980s. Then I asked whether the money follows the fashion. I pre-registered two tests (TH-1, signed 27 Oct 2026) using a real-time attention signal and 36 theme ETFs. **H1: themes lose after they are HOT.** The average return over the next 24 months was 4.5% below the developed-market index, but the uncertainty is larger than the effect (p 0.20, corrected 0.33): fail. **H2: themes win while they are RISING.** The average went the other way, 4.1% below the index over 12 months (p 0.98, corrected 0.92): fail, and not proof of the opposite either. Most HOT months were followed by a shortfall (61% trailed the index), but the average rests on a few collapses: without cannabis alone it turns positive. The cycles are real. That the money follows them, this test could not show.

**Statistics box.** Attention: share of articles whose headline or abstract matches each theme's keyword list (v2 keywords; NYT Archive API and Guardian Open Platform). Signal (frozen, no look-ahead): z-score of the 12-month average share against its own expanding history, mean of NYT and Guardian; HOT = top 20% of the theme's own history and z > 1; RISING = not HOT and the 12-month average up over 6 months in both sources. Returns: equal-weighted ETFs per theme (36 US-listed ETFs, list frozen before any return was read), minus French developed-market total return, 10 bp per side on each change of state. Signal from Nov 2001; with ETF returns available, the tested formation months are Apr 2005 → Aug 2024 for H1 (215 months) and Oct 2002 → Aug 2025 for H2 (224 months). Returns cover the 24 or 12 months after each, so both windows end in Aug 2026. The bootstrap resamples blocks of the months that have observations (on all calendar months p is 0.21 and 0.98, practically the same); the 10 bp cost is charged once at each change of state. Inference: circular block bootstrap of calendar months (blocks 24 / 12, 10,000 draws), one-sided, Holm over two trials (first gate 0.025). "Corrected" p-values and intervals allow for the overlapping return windows, which this bootstrap covers only in part. **Both failed.** Reported, not gated: 12/24/36-month horizons, by theme, HOT vs other months, a replication of Ben-David et al. (2023), and today's signal.

---

## 1. Why this matters now

Environment was the investment fashion of the early 1990s, came back in the 2010s, and may be on its way out again. Do themes have seasons? The fund industry behaves as if they do. New thematic ETFs cluster where attention is: Ben-David, Franzoni, Kim & Moussawi (2023) find that specialised ETFs launch when their stocks are already expensive and lose about 30% (risk-adjusted) over their first five years. Attention itself moves prices: individual investors buy the stocks that are in the news (Barber & Odean 2008), and a jump in internet searches for a stock is followed by higher prices and a later reversal (Da, Engelberg & Gao 2011). In 2026 three themes are at or near record attention at the same time: AI, space and defence. If loud themes reliably disappoint, that is worth knowing now.

## 2. The cycles (no returns used)

![Figure 1](../figures/fig1_attention_heatmap.png)

Each row is one theme, scaled to its own peak year (●). Read across a row to see a theme's seasons; read down a column to see what was in fashion that year.

**Table 1. Peak years and waves (NYT 1980–2026, share of all articles)**

| Theme | Peak year | Share at peak | Years above half the peak | Now (2026) |
|---|---:|---:|---|---:|
| Gold | 1980 | 0.30% | 1980 | 0.01% |
| Defence | 1982 | 0.39% | 1981–86, 1991–92 | 0.14% |
| Biotech & genomics | 2000 | 0.27% | 1991–93, 2000–03, 2005–06 | 0.06% |
| Dotcom / internet | 2000 | 0.69% | 2000 | 0.04% |
| Shale / fracking | 2012 | 0.13% | 2011–13 | 0.01% |
| Fintech & payments | 2014 | 0.06% | 2012, 2014–16, 2022 | 0.01% |
| Metaverse & VR | 2016 | 0.11% | 2015–17, 2021–22 | 0.00% |
| Cybersecurity | 2017 | 0.28% | 2012–21, 2024, 2026 | 0.18% |
| Climate & green energy | 2021 | 1.15% | 2007, 2009, 2017–25 | 0.57% |
| Crypto & blockchain | 2022 | 0.56% | 2021–23, 2025 | 0.24% |
| Cannabis | 2022 | 0.11% | 2018–19, 2021–26 | 0.06% |
| EVs & batteries | 2024 | 0.46% | 2018, 2021–26 | 0.24% |
| Space | 2026 | 0.36% | 2026 | 0.36% |
| AI & robotics | 2026 | 3.97% | 2025–26 | 3.97% |

Nuclear (peak 1981, 0.68%, mostly accident and protest news), emerging markets, ageing and food tech are in Figure 1.

Four patterns:

- **One-season wonders.** Gold 1980, dotcom 2000, fracking 2012: one sharp peak, then never back.
- **Comebacks.** Defence peaked in the Reagan build-up (1981–86), returned briefly with the Gulf War (1991–92) and is back now. AI had a first wave in 1981–86 (factory robots and expert systems), faded through the "AI winter", had smaller revivals around 2009 and 2017–19, and in 2026 is about 20 times its 1980s level and 10 times its 2009 level.
- **Two-wave themes.** Climate rose in 2007–09, dipped after the financial crisis, and came back far bigger in 2017–24. It is now at about half its 2021 peak in the NYT, and about 40% of it in the Guardian.
- **The 1990s environment wave was there, in other words.** With today's climate vocabulary the early 1990s barely register (0.09–0.12% of articles). The debate then used different words: recycling, cleaner technology, cleaner water and air, landfill, acid rain, ozone. Counted with those words (Figure 2), environment had two waves before climate: 1981–86 (about 0.3% of articles) and a peak in 1990–92 that stayed high until 1996. The 12-month average reached 0.59% in September 1991, four times the climate words at the time and half of climate's 2022 peak (1.20%). Then it fell and never came back under those words: by 1998 it was below 0.2%, and today it is 0.06%. The fashion did return, but in a new cut and with a new name: climate change, renewables, net zero.

![Figure 2](../figures/fig2_environment_two_waves.png)

*The 1990s word list was added on 28 Oct 2026, after looking at the climate series. It describes the cycle only; it is not part of TH-1, whose signal starts in November 2001 and which has no ETF for the 1990s wave.*

## 3. Results: does the money follow the fashion?

**Table 2. The pre-registered trials (TH-1)**

| Trial | Hypothesis | Months | Mean excess return | Bootstrap SE | p (one-sided) | Gate | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| TH-1 H1 | After a HOT month, the theme trails the index over 24 months | 526 theme-months, 17 themes | **−4.5%** | 5.5% | 0.20 (corrected 0.33) | 0.025 | fail |
| TH-1 H2 | After a RISING month, the theme beats the index over 12 months | 518 theme-months, 18 themes | **−4.1%** | 2.2% | 0.98 (corrected 0.92) | 0.025 | fail (opposite sign) |

Returns are cumulative over the horizon, not per year.

**Table 3. All horizons (reported, not gated; before costs)**

| Excess return after… | 12 months | 24 months | 36 months |
|---|---:|---:|---:|
| HOT months | −0.2% | −4.5% | −5.7% |
| RISING months | −4.0% | −6.5% | −9.1% |
| All other months | +0.8% | +1.2% | −0.7% |
| All theme-months | −0.2% | −1.1% | −2.9% |

The direction is what the fashion story predicts for HOT months, but part of the drift is common to all theme ETFs: compared with all theme-months, HOT months were 0.0, 3.4 and 2.8 points further behind at 12, 24 and 36 months. But the bootstrap standard error of the 24-month number is larger than the number itself. Few independent episodes sit behind 526 theme-months: about 23 waves in 17 themes (see the note below).

The surprise is RISING. On point estimates, buying a theme while its attention was still climbing was the worst entry in every horizon, worse than buying at the peak. The shortfall is about 1.9 standard errors from zero, worth about 1.5 once overlapping windows are allowed for, and in the direction nobody registered: a weak lead for a new test, not a finding. "Get in early" did not pay in this sample.

![Figure 3](../figures/fig3_th1_by_theme.png)

**The average hides two stories.** Weighting each theme equally, 10 of the 16 themes with at least 5 HOT months beat the index over the next 24 months, and the median theme was about +6%. Counting HOT months instead, 61% trailed the index (median −8.0%). The average is carried by a few collapses: cannabis (−74%), gold (−44%, with few newspaper mentions behind its HOT months), fintech (−30%) and space (−24%). Without cannabis alone the average turns positive (+2.1%). In practice H1 rests on about three episodes: cannabis 2018–23, gold 2011–14 and space 2019–22. Climate was +20% after its HOT months.

> **Added 28 December 2026, after a review.** Read from the saved results, updated on 28 December 2026 for the correction above; not pre-registered, and no verdict changes. 95% bootstrap intervals: H1 −15.1% to +6.0%; H2 −8.0% to +0.4% (another common method gives −8.6% to −0.2%). Corrected for overlapping windows they are −18.3% to +15.0% and −9.0% to +1.7%. Leaving out one theme at a time, H1 stays between −7.9% and −3.0%, except without cannabis: +2.1%, with an interval from −9.8% to +15.3% (not corrected, so too narrow). HOT months of one theme no more than 24 months apart form 23 waves; counting each wave once, the average is +1.2%, and 13 of 23 beat the index.

## 4. Do new theme funds lose money? (Ben-David et al. 2023, reported, not gated)

For each of the 36 ETFs, the return over its first 60 months minus the developed-market index: mean **−5.6 percentage points** over five years, median −2.9, t −0.4; 53% negative. The worst were uranium (URA, −145 points), cannabis (MJ), food tech (KROP), lithium (LIT), solar (TAN), space (UFO) and clean energy (ICLN); the best were emerging markets (EEM), gold (GLD), fintech (FINX), aerospace and defence (XAR) and payments (IPAY). That is the Ben-David pattern in direction, but much weaker, and the comparison is not like for like: this is raw excess return, not risk-adjusted; the list mixes broad funds (QQQ, EEM, GLD, IBB) with specialised ones; and it holds only ETFs that still exist today. Funds that closed after losing money are missing.

## 5. What the signal says today (description only, September 2026)

| HOT | Score (z) | Percentile of own history |
|---|---:|---:|
| Space | 5.0 | 99% |
| AI & robotics | 4.3 | 98% |
| Defence | 2.0 | 94% |

Nothing is RISING. Gold (z 0.95, 87th percentile) is just below the HOT line. Given Section 3, this is not a sell signal: the test could not tell HOT themes from the rest.

> **Dated note, 27 November 2026 (added after the test; nothing in it was tested).** Two months after this table, AI stocks fell sharply in November 2026; the sell-off is the subject of No. 1½ *A Night to Remember* (25 November). AI & robotics was the second-hottest theme here, at the 98th percentile of its own history. That is one episode, not evidence: Section 3 found that HOT themes did not do reliably worse over the following one to three years, and a single fall a few weeks later cannot change that. The registered tests, the signal and every number above are unchanged.

## 6. What this does and does not show

- **Shows:** theme attention has clear seasons in four decades of newspapers, with one-off peaks, comebacks and two-wave themes.
- **Does not show** that loud themes lose money, or that rising themes make money. The HOT result has the predicted sign but could be luck (p 0.20, corrected 0.33). The RISING result has the wrong sign; its shortfall is worth about 1.5 standard errors once overlapping windows are allowed for, a weak lead for a new pre-registered test, not a finding.
- **The biggest bubble is not in the test.** The signal needs 36 months of history; the archive used for TH-1 starts in 1998, so the first scores are from late 2001, after dotcom, and with ETF returns the H1 sample starts in April 2005. Biotech was never HOT in the sample.
- **Survivorship.** The ETF list was chosen in 2026 and holds only funds that survived. Funds that closed after a theme collapsed would probably have made H1 more likely to pass, so I expect the bias to work against H1; I have not measured it. The theme list itself was also chosen in 2026, knowing which fashions became famous; that hindsight probably works against H1 too, also unmeasured.
- **Two English-language newspapers.** Attention is measured from headlines and abstracts in the NYT and the Guardian, not from investors' searches or fund flows. The keyword lists were cleaned once (v2, 27 Oct) after looking at the attention series, but before any return was read.
- **A late ledger entry.** The pre-registration, with the ETF list, was signed on 27 Oct 2026 before any theme return was computed, and the tests were run once the same day. It asked for a trial-log row before the run; none was written. The two trials were entered in the programme ledger on 28 Oct 2026, after the run, with the results as run. The attention file used in the run was overwritten on 28 Oct by a longer version and rebuilt the same day; the results here are from the original run, corrected on 28 December 2026 for the MJ prices (see the note at the top).
- **Two trials, programme now at 302.** Neither survives the programme-wide corrections (Benjamini–Hochberg q 0.73 and 1.00); sections 2, 4 and 5 add none.
- **Nuclear in the 1980s** is mostly news about Three Mile Island and Chernobyl, not about investing. It shows in Figure 1, but it did not enter TH-1: the test starts in 2001.

<!-- interval:joke -->
> **The teaser's questions, answered.**
>
> 1. **Which investment fashion was loudest in the early 1990s, and did it come back?** The environment, in the words of the day: recycling, cleaner technology, cleaner water and air, landfill. NYT attention peaked in September 1991 (0.59% of articles), stayed high until 1996 and never came back under those words. It returned from 2007 in a new cut, as climate change and renewables, and by 2022 was twice as loud (Figure 2).
> 2. **When a theme is at its loudest, is that the moment to sell?** Not reliably. After a HOT month a theme trailed the index by 4.5% over two years on average, but that could be luck (p 0.20, corrected 0.33). 61% of HOT months were followed by a shortfall, yet the average rests on a few collapses, led by cannabis (−74%): without cannabis alone it turns positive (Table 2, Figure 3).
> 3. **Is it better to buy a theme early, while it is still rising?** Not in this test. Themes whose attention was still RISING had the lowest average: 4.1% behind the index over 12 months (p 0.98 for the pre-registered 'they win', corrected 0.92), and 9.1% behind over 36 (Tables 2 and 3). That is a weak lead for a new test, not proof that buying early loses.
<!-- /interval -->

## 7. Verdict

**TH-1: 0 of 2.** Themes go in and out of fashion, and the newspapers record it clearly. Following the fashion, in or out, did not make or lose money reliably in this test (returns from late 2002 to August 2026). Under the pre-registration, themes stay a communication subject: no risk flag in the rating engine and no theme-rotation book. My registered prediction was 40% for H1 and 25% for H2; both failed.

<!-- research -->
## What I would research next

**Not researched here**

- Theme returns before 2005: the attention signal starts in late 2001 and most theme ETFs came later, so dotcom 2000 and the 1990s environment wave are outside the test.
- What happened to the early-1990s environmental funds after the wave faded (size, performance, closures).

**With more or better data**

- Dead theme funds: rebuild the ETF list with closed funds (early clean-tech, 3D printing, social media) to remove survivorship bias.
- Investor attention instead of newspaper attention. Google Trends (from 2004) was downloaded on 28 Oct 2026: it tracks the newspapers closely for themes with specific search terms (crypto, EVs, defence: correlation 0.8 or more with the NYT), but not for everyday words (e-commerce, gold price, ESG), and Google's 2016 and 2022 data-collection changes move its levels. A search-attention sequel would use only the specific themes. Theme-fund flows are the other candidate.

**With better analysis**

- A pre-registered sequel on the 1980-2026 archive with stock baskets per theme instead of ETFs, so gold 1980, defence 1981-86, the 1990s environment wave and dotcom 2000 enter the test.
- Pool HOT episodes rather than theme-months, so the test counts independent fashions, not overlapping months.
<!-- /research -->

## Reproduce

```bash
python code/make_figures.py && python code/make_teaser_drawing.py && python code/build_article.py
```

- `Research/themes/theme_attention.py` (attention counts; v2 keywords; v3 adds the NYT 1980–1997 backfill)
- `Research/themes/th1_run.py`, `th1_summary.json`, `th1_panel.csv` (TH-1, run once on 27 Oct 2026); the corrected numbers in this article are in `th1_summary_corrected.json` and `th1_panel_corrected.csv`, the originals are kept
- `Research/themes/PREREGISTRATION_TH1_THEME_CYCLES.md` (signed 27 Oct 2026; note of 28 Oct in section 9)
- Frozen TH-1 input: `D:\RudeData\text\theme_attention\v2_2026-10-27_rebuilt\`; attention figures: `v4_2026-10-28\` (v3 plus the environment_1990s word list; the other 20 lists are identical: the 18 themes in this article, plus ESG and water, which were counted but left out of it)

## References

- Ben-David, I., Franzoni, F., Kim, B. & Moussawi, R. (2023). Competition for attention in the ETF space. *Review of Financial Studies* 36(3), 987–1042.
- Barber, B. & Odean, T. (2008). All that glitters: the effect of attention and news on the buying behavior of individual and institutional investors. *Review of Financial Studies* 21(2), 785–818.
- Da, Z., Engelberg, J. & Gao, P. (2011). In search of attention. *Journal of Finance* 66(5), 1461–1499.

*Not investment advice. Film title used as a cultural reference only; no film imagery or dialogue is used.*

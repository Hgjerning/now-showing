import re
# -*- coding: utf-8 -*-
"""Render A09 'Miracle on 34th Street' (teaser + deep article). Single source since the 23 Oct 2026 stress test: carries the
8 Oct revision (v2) plus the stress-test fixes. article/miracle_on_34th_street_v2.* are kept as history."""
import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_shared", "lib10"))
from common import click_layout, make_pdfs, write_article, write_readme, write_teaser  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES, FIG = os.path.join(ROOT, "results"), os.path.join(ROOT, "figures")
S = json.load(open(os.path.join(RES, "summary.json"))); R = S["reported"]
C = json.load(open(os.path.join(RES, "decay_ci.json"))); W = C["santa_worth"]
RB = json.load(open(os.path.join(RES, "robustness_2026-10-23.json")))
dec = pd.read_csv(os.path.join(RES, "santa_by_decade.csv"), index_col=0)
REPO = "hgjerning.github.io/now-showing/miracle-on-34th-street"; STEM = "miracle_on_34th_street"
f2 = lambda v: f"{v * 100:+.2f}%"
pts = lambda v: f"{v * 100:+.2f} pts"
a, b, c = S["A09-1"], S["A09-2"], S["A09-3"]
ci = lambda k: f"[{C[k]['decay_ci'][0] * 100:.0f}% to {C[k]['decay_ci'][1] * 100:.0f}%]"
dcy = lambda k: C[k]["decay"]
import csv as _csv   # 23 Oct 2026: programme count and q-values read from the rebuilt gate (one source for every article)
_G = {r["trial"]: r for r in _csv.DictReader(open(os.path.join(ROOT, "..", "PROGRAMME_GATE.csv"), encoding="utf-8"))}
_GM = open(os.path.join(ROOT, "..", "PROGRAMME_GATE.md"), encoding="utf-8").read()
N_PROG = int(re.search(r"counted as (\d+) for the multiple-testing", _GM).group(1))
Q = float(_G["A09-1"]["q_BH"]); NPROG = N_PROG   # all-in count for the programme gate (PROGRAMME_LEDGER.md, 23 Oct 2026)
s2000 = RB["excess_2000_2025_pts"]; s2010 = RB["excess_2010_2025_pts"]

T1 = "| Effect | Pre-publication period | After publication | Decay | 95% interval |\n|---|---:|---:|---:|---|\n"
for n, pre, post, key in (("Santa Claus rally (pre = 1928–1971)", R["santa_pre"], a, "Santa Claus rally"), ("Turn of the month (pre = 1928–1987)", R["tom_pre"], b, "Turn of the month"),
                          ("FOMC-day return (pre = Lucca–Moench's years, 1994–2011)", R["fomc_insample"], c, "Pre-FOMC day")):
    T1 += f"| {n} | {pts(pre['excess'])} (p {pre['p']:.4f}) | {pts(post['excess'])} (p {post['p']:.4f}) | **{dcy(key):.0%}** | {ci(key)} |\n"
T1 += f"| **Average of the three** | | | **{C['average_decay']:.0%}** | **[{C['average_decay_ci'][0] * 100:.0f}% to {C['average_decay_ci'][1] * 100:.0f}%]** |\n"


def row(tid, r, verdict):
    return f"| {tid} | {r['label']} | {r['n']} | {f2(r['mean'])} | {f2(r['placebo_mean'])} | **{pts(r['excess'])}** | {r['p']:.4f} | {pts(r['excess_h1'])} / {pts(r['excess_h2'])} | {r['hit'] * 100:.0f}% | {verdict} |"


T2 = "| Trial | Effect and sample | Events | Mean window return | Placebo mean | Excess | p (one-sided) | Excess, 1st / 2nd half | Hit rate | Verdict |\n|---|---|---:|---:|---:|---:|---:|---|---:|---|\n"
T2 += "\n".join([row("A09-1", a, "**PASS**" if a["passed"] else "fail"), row("A09-2", b, "fail (narrow)"),
                 row("A09-3", {**c, "label": "FOMC-day return (close to close), 2012-2023"}, "fail")])
T3 = "| Decade | Christmases | Santa window, mean | Excess over placebo |\n|---|---:|---:|---:|\n" + "\n".join(f"| {int(y)}s | {int(r['count'])} | {f2(r['mean'])} | {pts(r['excess'])} |" for y, r in dec.iterrows() if y >= 1970)
T4 = "| Index / period | Christmases | Excess over placebo | p | Hit rate |\n|---|---:|---:|---:|---:|\n"
FE = json.load(open(os.path.join(RES, "santa_ftse_etf.json")))   # 2026-12-02: FTSE row from the iShares ETF (santa_ftse_etf.py)
for k, lab in (("santa_MSCI World", "MSCI World (mostly US stocks)"), ("santa_FTSE 100 ETF", "FTSE 100 (iShares ETF, ISF)")):
    r = R[k] if k in R else FE[k]; T4 += f"| {lab}, {r['first']}–{r['last']} | {r['n']} | {pts(r['excess'])} | {r['p']:.4f} | {r['hit'] * 100:.0f}% |\n"
loo = sorted([round((sum(dcy(k) for k in C if k in ("Santa Claus rally", "Turn of the month", "Pre-FOMC day")) - dcy(x)) / 2 * 100) for x in ("Santa Claus rally", "Turn of the month", "Pre-FOMC day")])

md = f"""# Miracle on 34th Street: does Santa Claus visit Wall Street?

### Three famous calendar effects, tested only on the years after they were published. All three shrank. Santa is the one that still, narrowly, passes its own test.

![Now Showing](../figures/hero_miracle_34th_street.png)

*Henrik Gjerning · Rude Investment Consulting · Project 10, article A09 · Revised 8 October 2026; stress-tested 23 October 2026; publishes 8 December 2026*

> **In one paragraph.** What happens to a market anomaly once everyone knows about it? I took three famous calendar effects and tested each only on the years after it was published, against 10,000 sets of random windows of the same length. **All three shrank. On average they lost {C['average_decay']:.0%} of their edge over a random window (95% interval {C['average_decay_ci'][0] * 100:.0f}% to {C['average_decay_ci'][1] * 100:.0f}%),** close to the 58% McLean & Pontiff found for published anomalies; that is reported, not tested. The single estimates are noisy: the Santa Claus rally lost {dcy('Santa Claus rally'):.0%}, the turn of the month {dcy('Turn of the month'):.0%} and the FOMC-day return {dcy('Pre-FOMC day'):.0%}, and two of the three intervals include zero. **1 of 3 pre-registered tests passed:** Santa beat a random seven-session window by {pts(a['excess'])} since 1972 (p = {a['p']:.3f}, gate 0.0167). It passes only its own gate: across all {NPROG} tests in this programme it does not stand out (Benjamini–Hochberg q {Q:.2f}). His edge is smaller in recent years ({pts(s2010)} since 2010), but that decline was not a registered test. The turn of the month narrowly fails (p = {b['p']:.3f}); the FOMC-day return fails after 2011 (p = {c['p']:.2f}). The data show that the effects weakened after publication. They do not show why.

![Figure 1](../figures/fig4_where_the_anomaly_died.png)

**Statistics box.** Pre-registered tests (25 September 2026): mean event-window return against the mean of the same number of random windows of the same length, 10,000 draws, seed 42 (Project3 engine, unchanged), placebo windows drawn from the whole 1928–2026 history. Three trials, one-sided p < 0.0167 plus a positive excess in both halves. A09-1 Santa **pass** (p {a['p']:.4f}); A09-2 turn of the month fail (p {b['p']:.4f}); A09-3 FOMC day fail (p {c['p']:.4f}). **Verdict: 1 of 3**, as registered. These are index series, so the programme's corrected-stock-list rule (23 October) does not apply. All three predictions held. Programme-wide ({NPROG} trials, Benjamini–Hochberg): Santa q {Q:.2f}, which survives no programme gate. Reported, not tested: the decay and its bootstrap intervals (10,000 draws), the fade, and the robustness checks of the 23 October stress test. S&P 500 price index; FOMC dates 1990–2023 only.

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

{T1}
![Figure 2](../figures/fig2_publication_decay.png)

McLean & Pontiff (2016) found that 97 published anomalies lost on average 58% of their return after publication. These three lost {C['average_decay']:.0%} on average. Read that carefully:

- **The pooled estimate excludes zero; the single ones mostly do not.** Santa's and the FOMC day's intervals reach below zero. The turn of the month's does not.
- **No single anomaly drives the average.** Dropping each in turn gives {loo[0]}%, {loo[1]}% and {loo[2]}% (simple averages of the remaining two point estimates; reported, not tested).
- **Three anomalies are few.** That the average lands near 58% may partly be coincidence.
- **"Decay" is not all arbitrage.** The pre-publication numbers come from the periods in which the effects were found, so they are likely inflated by selection. McLean & Pontiff separate the two parts: returns are already about 26% lower out of sample before publication, and lower still after it. My split cannot separate them. Schwert (2003) and Marquering, Nisser & Valla (2006) also report calendar effects weakening after they became known.

The timing also matters (Figure 1). Santa kept about three-quarters of his pre-1972 edge in the first half of the post-publication sample and lost most of it only later. And the decline began **before** 1972: in the pre-publication Christmases the excess was {RB['pre1972_h1_pts']:+.2f} pts in {RB['pre1972_h1_years'].replace('-', '–')} and {RB['pre1972_h2_pts']:+.2f} pts in {RB['pre1972_h2_years'].replace('-', '–')} (1960s {RB['excess_1960s_pts_vs_pre_placebo']:+.2f} pts; reported, not tested). A gradual fade that starts before the Almanac fits slow diffusion of knowledge, or changes in market structure, at least as well as a publication shock. For the FOMC day, several explanations fit: changes in the Fed's communication, more traders aware of it, and plain noise in only 96 meetings (Kurov, Wolfe & Gilbert, 2021, document the same disappearance). This data cannot tell them apart.

## 3. The pre-registered trials

**Table 2. The pre-registered trials**

{T2}

![Figure 3](../figures/fig1_santa_vs_placebo.png)

Santa's window beat {100 - a['p'] * 100:.1f}% of placebo draws and was positive in {a['hit'] * 100:.0f}% of years. **It passes its own gate, but not comfortably:** p = {a['p']:.4f} against 0.0167, where the same test on the Christmases before 1972 gave p = {R['santa_pre']['p']:.4f}. The pass leans on the length of the sample. Since 2000 alone, Santa's excess is {s2000:+.2f} pts with p = {R['santa_since_2000']['p']:.2f}; since 2010 it is {s2010:+.2f} pts. The recent decades on their own would not pass.

**Is the fade real? (reported, not tested).** The pre-registration only required both halves to be positive; it did not test whether the second half is smaller. Checked afterwards: the difference between the halves ({RB['fade_halves_diff_pts']:.2f} pts) has a one-sided permutation p of {RB['fade_halves_perm_p_one_sided']:.2f}; a linear trend across the {a['n']} Christmases has t = {RB['fade_trend_t']:.2f}; and Santa's own decay interval ({ci('Santa Claus rally')}) includes zero. Suggestive, not established. The fall is also not a straight line: the 2000s were stronger than the 1990s (Table 3).

![Figure 4](../figures/fig3_santa_path.png)

**Table 3. Santa by decade (descriptive)**

{T3}

The 2010s and 2020s are the weakest decades on record. Santa's gift over a random seven-session window is now close to zero.

## 4. What is Santa worth?

> The excess over a random seven-session window is roughly what an overlay earns, over and above random timing, by adding full equity exposure for the seven Santa sessions once a year and nothing otherwise: **{W['per_year_post'] * 100:.2f} pts a year** since 1972, before costs. Since 2000 it is {s2000:.2f} pts, and over the last ten Christmases {W['per_year_last10'] * 100:.2f} pts, about a quarter of a percent. Summed over all {a['n']} Christmases, it comes to about {W['sum_post'] * 100:.0f} percentage points. The window is seven of roughly 252 trading days, under 3% of market time. A futures overlay is cheap to run; the binding constraint is size. A more realistic 10% tilt earns a tenth of the figures above, under 0.1% a year today. The overlay's annual Sharpe ratio is about {W['sharpe_overlay_ann']:.2f}: one noisy bet a year. Statistically detectable is not the same as economically useful.

## 5. Santa outside the S&P 500 (reported, not tested)

{T4}
Santa looks stronger in London and in the MSCI World index than in New York. The FTSE 100 row uses the iShares Core FTSE 100 ETF from 2000 (see the data note in section 6). These are post-1972 replications only: neither index was part of the trial, neither was tested before and after publication, and MSCI World is mostly US stocks in US dollars, so it is not independent of the S&P 500. Tax-year and holiday-liquidity stories differ across markets, so the London result is suggestive, nothing more.

## 6. Limits

1. **Publication dates are not sharp breakpoints.** Knowledge spread gradually, so the decay estimates are approximate.
2. **Persistence, not mechanism.** The placebo controls for market drift; it does not say why an effect faded. "Publication caused the decay" is a plausible reading, not a tested one.
3. **Three anomalies, wide intervals.** The average is informative; each single decay is not.
4. **The placebo is not seasonal.** Placebo windows are drawn from every month of 1928–2026, not from December. Against random windows that start in December, Santa's p is {RB['dec_start_placebo_p']:.3f} and would miss the gate; the first four of the last five December sessions alone give p {RB['dec_last5_first4_p']:.3f}, so part of the window overlaps the turn-of-the-month and pre-holiday effects (Ariel, 1990). A placebo pool limited to the post-1972 years gives p {RB['post1972_pool_p']:.4f}. All reported, not tested (23 October stress test). A02 used a same-season comparison from the start; A09 did not.
5. **Multiple testing.** Three trials in a programme that now counts {NPROG}. Santa's q of {Q:.2f} survives no programme-wide gate.
6. **The FOMC-day return is close to close.** It includes the reaction to the statement itself, whereas Lucca & Moench measure 2pm to 2pm, before the announcement, from September 1994 (this test starts in January 1994). "No longer significant" is the right reading for 2012–23, not "gone".
7. **Data.** S&P 500 price index; dividends add about the same to every window, so they do not affect the comparison. *Data note, 2 December 2026:* the first published version took the S&P 500 and the FTSE 100 from Yahoo, whose terms do not allow automated downloads. The S&P 500 is now named from EODHD, which gives the identical series on every day since 1927, so no number changes. EODHD has no FTSE 100 index, so its row now uses the iShares Core FTSE 100 ETF (2000–2025, 26 Christmases) instead of the index from Yahoo (1984–2025, 42 Christmases: +1.50 pts, p 0.0002); on the same years the ETF and the index give {FE['santa_FTSE 100 ETF']['excess'] * 100:+.2f} and {FE['santa_FTSE 100 index, 2000-2025']['excess'] * 100:+.2f} pts. FOMC dates stop in 2023: I had no verified calendar for 2024–26 and did not type dates from memory. McConnell & Xu (2008) found the turn-of-month effect still present to 2005, which fits its +{b['excess_h1'] * 100:.2f}-pt first half here.

**A forward test.** A forward rule for this December (A09-F, `PREREGISTRATION_A09_F_santa_forward_DRAFT.md`) is drafted; it counts only once Henrik signs it, which must happen before 23 December 2026.

## 7. Verdict

The strongest result is not that Santa survives. It is that all three calendar effects were materially weaker after publication, by on average about as much as the wider anomaly literature reports, though each single estimate is uncertain. Santa still passes his own pre-registered test over fifty years, but across the programme he does not stand out, and his recent gift is small. The turn of the month is hard to tell from noise after publication, and the FOMC-day return is no longer significant. Yes, Virginia, there is still a Santa Claus rally, but a much smaller one. The data show that the effects weakened after publication; they do not show why.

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
"""
write_article(ROOT, STEM, md, "Miracle on 34th Street")

post = f"""MIRACLE ON 34TH STREET: does Santa Claus visit Wall Street?

Every December the "Santa Claus rally" comes back: the last five trading days of the year plus the first two of January. Yale Hirsch named it in his Stock Trader's Almanac in 1972.

The claim: those seven sessions beat the rest of the year. I tested it only on the {a['n']} Christmases since, each against 10,000 sets of random seven-session windows, with the test written down first. At first sight: {f2(a['mean'])} in seven sessions, about five times a random seven-day stretch ({f2(a['placebo_mean'])}).

Three questions before you buy in December:
1. Is it Santa, or just a good week for stocks?
2. Is Santa getting tired?
3. What happened to his siblings once they were published?

Your answer to question 1 in the comments, then check it here, with tables, code and the pre-registration: {REPO} · Not investment advice.

#investing #markets #statistics #christmas
"""
write_teaser(ROOT, post, "hero_miracle_34th_street_teaser.png", "Miracle on 34th Street", "8 December 2026")   # teaser poster asks, article poster answers
click_layout(ROOT, "teaser_sleigh.png", alt="Drawing: a sleigh carrying three numbered presents, one per question")   # code/make_teaser_drawing.py
write_readme(ROOT, "A09 Miracle on 34th Street: does Santa Claus visit Wall Street?",
             ["run_calendar.py", "decay_ci.py", "robustness_2026-10-23.py", "make_figures.py", "make_figures_review.py", "make_teaser_drawing.py", "build_article.py"])
rd = os.path.join(ROOT, "README.md"); txt = open(rd, encoding="utf-8").read()
txt = txt.replace("Raw Sharadar prices and fundamentals are licensed and are **not** included. Results files hold only derived statistics.",
                  "Index prices (S&P 500, MSCI World) and the FTSE 100 ETF are not redistributed: see data/README.md. Results files hold only derived window returns and statistics.")
txt = "\n".join(l for l in txt.splitlines() if not l.startswith("Publication slot:"))
open(rd, "w", encoding="utf-8").write(txt.rstrip("\n") + "\nPublication slot: Tuesday 8 December 2026 (Now Showing No. 9).\n")
try:
    make_pdfs(ROOT, STEM)
except Exception as e:  # no browser here: print the PDFs elsewhere
    print("PDFs not built here:", type(e).__name__)
print(post); print("words", len(post.split()))

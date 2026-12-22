# -*- coding: utf-8 -*-
"""Render A11 'Money for Nothing' (teaser + deep article + PDFs).
23 Oct 2026 stress test: single source carrying the 8 Oct revision (v2) plus the stress-test fixes. Verdict of record is the
corrected point-in-time list (SEASON1_RERUN_SCOPE_2026-10-01.md amendment); the registered run is shown beside it."""
import csv
import json
import os
import re
import sys

import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_shared", "lib10"))
from common import click_layout, make_pdfs, write_article, write_readme, write_teaser  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RES = os.path.join(ROOT, "results")
S = json.load(open(os.path.join(RES, "summary.json"))); R = S["reported"]; a1, a2 = S["A11-1"], S["A11-2"]
T = pd.read_csv(os.path.join(RES, "rules_table.csv"), index_col=0)
# Corrected universe (actual S&P 500 members on each date; re-run 7 Oct 2026). Verdict of record since 23 Oct 2026.
RP = os.path.join(ROOT, "results_pit"); PS = json.load(open(os.path.join(RP, "summary.json"))); PR = PS["reported"]; p1, p2 = PS["A11-1"], PS["A11-2"]
TP = pd.read_csv(os.path.join(RP, "rules_table.csv"), index_col=0)
G = {r["trial"]: r for r in csv.DictReader(open(os.path.join(ROOT, "..", "PROGRAMME_GATE.csv"), encoding="utf-8"))}
N_PROG = int(re.search(r"counted as (\d+) for the multiple-testing", open(os.path.join(ROOT, "..", "PROGRAMME_GATE.md"), encoding="utf-8").read()).group(1))
q1, q2 = float(G["A11-1"]["q_BH"]), float(G["A11-2"]["q_BH"])
REPO = "hgjerning.github.io/now-showing/money-for-nothing"
STEM = "money_for_nothing"
nm = {"M": "Monthly rebalance", "B": "Buffer band (in at top 10%, out below top 30%)", "Q": "Quarterly rebalance"}


def basic(r):  # basic (centred) bootstrap interval, consistent with the centred one-sided test: [2d - hi, 2d - lo]
    return 2 * r["diff"] - r["hi"], 2 * r["diff"] - r["lo"]


def ci(r):
    lo, hi = basic(r); return f"[{lo:+.3f}, {hi:+.3f}]"


def full(r): return f"{r['diff']:+.3f} {ci(r)}, p {r['p']:.3f}"


T1 = f"""| Trial | Hypothesis | Stock list | Net Sharpe gain at 25 bp per side | 95% interval (basic bootstrap) | p (one-sided) | Gate | Verdict |
|---|---|---|---:|---|---:|---:|---|
| A11-1 | Buffer band beats monthly | **corrected (record)** | **{p1['diff']:+.3f}** | {ci(p1)} | **{p1['p']:.3f}** | 0.025 | **fail** |
| | | registered | {a1['diff']:+.3f} | {ci(a1)} | {a1['p']:.3f} | 0.025 | fail |
| A11-2 | Quarterly beats monthly | **corrected (record)** | **{p2['diff']:+.3f}** | {ci(p2)} | **{p2['p']:.3f}** | 0.025 | **fail** |
| | | registered | {a2['diff']:+.3f} | {ci(a2)} | {a2['p']:.3f} | 0.025 | fail |
"""


def rules_table(D):
    return ("| Rule | Names held | Turnover a year (two-sided) | Gross return (arithmetic, a year) | Gross Sharpe | Net Sharpe 10 bp | 25 bp | 50 bp | Net return 25 bp |\n"
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|\n" + "\n".join(
                f"| {nm[k]} | {r.avg_names:.0f} | {r.turnover_ann:.0%} | {r.gross_ann:.1%} | {r.sharpe_gross:.2f} | {r.sharpe_net_10:.2f} | **{r.sharpe_net_25:.2f}** | {r.sharpe_net_50:.2f} | {r.ret_net_25:.1%} |"
                for k, r in D.iterrows()))


T2 = rules_table(TP)
T2r = rules_table(T)
T3 = "| Cost per unit traded, per side | Band − monthly, net Sharpe (corrected list) | 95% interval (basic) | p | Registered list |\n|---|---:|---|---:|---|\n"
for lab, r, rr in (("0 bp (gross)", PR["B_vs_M_gross"], R["B_vs_M_gross"]), ("10 bp (closest to institutional large-cap costs)", PR["B_vs_M_10bp"], R["B_vs_M_10bp"]),
                   ("**25 bp (the trial)**", p1, a1), ("50 bp", PR["B_vs_M_50bp"], R["B_vs_M_50bp"])):
    T3 += f"| {lab} | {r['diff']:+.3f} | {ci(r)} | {r['p']:.3f} | {full(rr)} |\n"
T4 = "| Cost per unit traded, per side | Monthly: cost a year | Band: cost a year | Band saves a year | Net return: monthly / band / quarterly |\n|---|---:|---:|---:|---|\n"
for c, col in ((10, "ret_net_10"), (25, "ret_net_25"), (50, "ret_net_50")):
    cm, cb = TP.loc["M", "turnover_ann"] * c / 100, TP.loc["B", "turnover_ann"] * c / 100
    T4 += f"| {c} bp | {cm:.1f} pp | {cb:.1f} pp | {cm - cb:.1f} pp | {TP.loc['M', col]:.1%} / {TP.loc['B', col]:.1%} / {TP.loc['Q', col]:.1%} |\n"
T5 = "| Measure | Registered list (top 500 among every company ever in the S&P 500) | Corrected list (actual S&P 500 members on each date): record |\n|---|---:|---:|\n" + "\n".join(f"| {a} | {b} | {c} |" for a, b, c in [
    ("Monthly momentum, gross return a year", f"{T.loc['M', 'gross_ann']:.1%}", f"{TP.loc['M', 'gross_ann']:.1%}"),
    ("Monthly momentum, gross Sharpe", f"{T.loc['M', 'sharpe_gross']:.2f}", f"{TP.loc['M', 'sharpe_gross']:.2f}"),
    ("Monthly momentum minus equal-weighted universe, net 25 bp (NW t)", f"{R['mom_minus_ew_nw']['mean'] * 12:+.1%} a year (t {R['mom_minus_ew_nw']['t']:.2f})", f"{PR['mom_minus_ew_nw']['mean'] * 12:+.1%} a year (t {PR['mom_minus_ew_nw']['t']:.2f})"),
    ("Names held: monthly / band", f"{T.loc['M', 'avg_names']:.0f} / {T.loc['B', 'avg_names']:.0f}", f"{TP.loc['M', 'avg_names']:.0f} / {TP.loc['B', 'avg_names']:.0f}"),
    ("Turnover cut by the band", f"{R['turnover_cut_B']:.0%}", f"{PR['turnover_cut_B']:.0%}"),
    ("**A11-1** band − monthly, net Sharpe at 25 bp", full(a1), "**" + full(p1) + "**"),
    ("**A11-2** quarterly − monthly, net Sharpe at 25 bp", full(a2), full(p2)),
    ("Band − monthly, gross Sharpe", f"{R['B_vs_M_gross']['diff']:+.3f}", f"{PR['B_vs_M_gross']['diff']:+.3f}"),
    ("Band − monthly, net Sharpe at 50 bp", full(R['B_vs_M_50bp']), full(PR['B_vs_M_50bp'])),
    ("Break-even cost per unit traded, per side", f"{R['breakeven_cost_bp']:.0f} bp", f"{PR['breakeven_cost_bp']:.0f} bp")])
NM = len(pd.read_csv(os.path.join(RP, "strategy_M.csv")))
rep = TP.loc["M", "turnover_ann"] / 2

md = f"""# Money for Nothing: does trading less pay?

### A buffer band halved a momentum book's trading and lifted its net Sharpe at every cost, but not by enough to prove it

![Now Playing](../figures/hero_money_for_nothing.png)

*Henrik Gjerning · Rude Investment Consulting · Revised 8 October 2026; stress-tested 23 October 2026; publishes 22 December 2026 · Project 10, article A11*

> **In one paragraph.** Every systematic strategy has a hidden cost line that grows with how often you trade. I took a plain 50-stock momentum portfolio of America's 500 largest companies (2013–2026) and ran it three ways: rebalanced monthly, rebalanced quarterly, and with a **buffer band** that buys the top 10% but sells only when a stock drops out of the top 30%. On the list of record, the companies actually in the S&P 500 on each date, the band **cut turnover by {PR['turnover_cut_B']:.0%}** ({TP.loc['M', 'turnover_ann']:.0%} → {TP.loc['B', 'turnover_ann']:.0%} a year, two-sided) and kept the gross Sharpe ({TP.loc['M', 'sharpe_gross']:.2f} → {TP.loc['B', 'sharpe_gross']:.2f}). At the pre-registered 25 bp per side its net Sharpe gain was **{p1['diff']:+.2f}, not enough to pass** (p {p1['p']:.3f}, gate 0.025); on the registered list it was {a1['diff']:+.2f} (p {a1['p']:.3f}). Quarterly rebalancing gained nothing ({p2['diff']:+.3f}). Two cautions travel with the result. The band held more names ({TP.loc['B', 'avg_names']:.0f} against {TP.loc['M', 'avg_names']:.0f}), so part of its gain may be diversification rather than trading less. And 25 bp per side is about three times what large institutions pay: at a more realistic 10 bp the gain is {PR['B_vs_M_10bp']['diff']:+.2f} (p {PR['B_vs_M_10bp']['p']:.2f}), and in money the monthly book was not beaten. Fixing the stock list also took most of momentum's own edge away. Trading less looks consistently promising. It is not proven.

**Statistics box.** Net Sharpe difference, paired stationary bootstrap (Politis & Romano 1994; mean block 6 months, 10,000 draws; 2,000 for the reported cost rows), one-sided, centred. Intervals are basic bootstrap intervals (2 × estimate − percentile bounds), which match the centred test; a plain percentile interval can exclude zero while p is above the gate, because the bootstrap distribution is skewed. Sharpe ratios on raw monthly returns. Two trials, gate p < 0.025. **Both failed**, on both stock lists. **Verdict of record: the corrected list** (actual S&P 500 members on each date, from Sharadar's point-in-time membership history), the programme's rule since 23 October 2026; that rule was adopted after the corrected numbers were known, and it does not change this article's verdict. Registered list: the top 500 among every company ever in the index. Cost = c × Σ|w_target − w_drifted| per month, linear, so **c is a cost per side** (25 bp a side, 50 bp a round trip) and turnover counts buys and sells ({TP.loc['M', 'turnover_ann']:.0%} a year means the monthly book replaced its holdings about {rep:.1f} times a year). 12-1 momentum, equal weight, Feb 2013 → Aug 2026, {NM} months. Programme-wide ({N_PROG} trials, Benjamini–Hochberg on the record p): A11-1 q {q1:.2f}, A11-2 q {q2:.2f}; neither survives any programme gate. US large caps, one strategy, one market era.

---

## 1. Why this matters

Momentum is one of the most expensive anomalies to trade. Lesmond, Schill & Zhou (2004) and Korajczyk & Sadka (2004) argued that trading costs eat much of its profit. Novy-Marx & Velikov (2016) showed that simple cost-mitigation rules, such as buy/hold spreads, recover a large part of what is lost. The theory is old: with proportional costs the optimal policy has a no-trade region (Constantinides 1986; Davis & Norman 1990), and Gârleanu & Pedersen (2013) showed that when trading is costly you should trade *partially* towards the target rather than jump to it. Leland (2000) and Donohue & Yip (2003) turned the idea into rebalancing bands; DeMiguel, Martín-Utrera, Nogales & Uppal (2020) show that combining characteristics lowers trading costs further, and Detzel, Novy-Marx & Velikov (2023) measure how much of factor premia survives realistic costs. A buffer band is the simplest version of that idea.

A later article in this series, A17 (*Back to the Future*, forthcoming), measures a different design, a trade-size band on a weekly ten-name book, in sample, at about +0.16 Sharpe. It is a different portfolio and design, not a confirmation. This article asks whether the idea survives a clean, pre-registered test on a textbook strategy.

## 2. Design (pre-registered)

- **Signal:** 12-1 momentum (Jegadeesh & Titman 1993), US large caps.
- **M:** hold the top decile (about 50 names), rebalanced to equal weight every month.
- **B:** buy names entering the top 10%; hold until they fall below the top 30%; equal weight.
- **Q:** as M, but trade only in March, June, September and December.
- **Cost:** 25 bp per unit of weight traded, per side (pre-registered); 10 and 50 bp reported. Frazzini, Israel & Moskowitz (2018) report average market impact of about 9 bp for large institutional trades, so 25 bp is roughly three times what a large institution pays; it is closer to what a small investor pays in spreads and commissions.

## 3. Results

**Table 1. The pre-registered trials**

{T1}

I gave A11-1 about a 50% chance of passing; it is a coin flip that came down on the wrong side, on both lists. A11-2 failed as predicted.

**Table 2. The three rules (corrected list, the record)**

{T2}

On the registered list the same table reads:

{T2r}

![Figure 2](../figures/fig2_turnover.png)

The band holds more names ({TP.loc['B', 'avg_names']:.0f} on average against {TP.loc['M', 'avg_names']:.0f}), trades half as much and gives up some gross return. Its gross Sharpe is higher. Whether that is because the extra names diversify, or because trading less keeps the signal fresh for longer, is not tested here: the missing control is a monthly book of the same {TP.loc['B', 'avg_names']:.0f} names, or a placebo rule with the same turnover cut (reported, not tested).

![Figure 1](../figures/fig1_sharpe_vs_cost.png)

**Table 3. The band's edge rises with costs**

{T3}

Only the 25 bp row is a test; the others are reported. On the registered list the 50 bp row has p 0.028, just above the 0.025 gate; on the corrected list p {PR['B_vs_M_50bp']['p']:.3f}. The estimate rises steadily with cost, as the mechanism predicts.

## 4. In money, not Sharpe

Sharpe ratios hide the trade-off. In plain return terms (reported, derived from Table 2; cost drag = cost per side × annual two-sided turnover):

**Table 4. The trading bill and what the band saves (corrected list)**

{T4}

At 25 bp the band saves about {TP.loc['M', 'turnover_ann'] * 0.25 - TP.loc['B', 'turnover_ann'] * 0.25:.1f} percentage points a year, but it starts {(TP.loc['M', 'gross_ann'] - TP.loc['B', 'gross_ann']) * 100:.1f} points behind on gross return. The **break-even cost**, where the monthly book's extra gross return exactly pays for its extra trading, is **{PR['breakeven_cost_bp']:.0f} bp per side** on the corrected list ({R['breakeven_cost_bp']:.0f} bp on the registered list). Below that the band wins only on risk-adjusted terms; above it, on raw return too. At realistic institutional costs (about 9 bp) the monthly book keeps its lead in money. The **quarterly book had the highest net return** at every cost level ({TP.loc['Q', 'ret_net_25']:.1%} at 25 bp), though its Sharpe gain failed the test. The practical question: is your own cost per unit traded above or below the break-even?

## 5. What changed when the stock list was fixed

A bias found after registration (Season 1 re-run scope, 1 October 2026): the registered "500 largest" were picked from every company that was in the S&P 500 at any time in 2012–2026. A stock that rallied in 2015 and joined the index in 2019 can sit in the 2015 sample, exactly the kind of stock momentum buys. I re-ran both trials on the companies actually in the index on each date, from Sharadar's point-in-time membership history. Same code, costs and seed; the original list on today's data reproduces the registered numbers, so the differences come from the list alone. Since 23 October 2026 the corrected list is the record.

**Table 5. Registered list vs corrected list**

{T5}

The verdicts do not move: A11-1 misses the 0.025 gate on both lists, and A11-2 fails on both. Two things change, in opposite directions.

- **Momentum was flattered by the survivor list.** Its gross return falls from {T.loc['M', 'gross_ann']:.0%} to {TP.loc['M', 'gross_ann']:.0%} a year, and after 25 bp costs the monthly book no longer beats an equal-weighted portfolio of the same index (t {PR['mom_minus_ew_nw']['t']:.2f}).
- **The case for trading less gets stronger.** The band's net Sharpe gain rises from {a1['diff']:+.3f} to {p1['diff']:+.3f}, its gross Sharpe gain more than doubles, and the break-even cost falls from {R['breakeven_cost_bp']:.0f} to {PR['breakeven_cost_bp']:.0f} bp. At 25 bp the band now roughly matches the monthly book on raw return as well ({TP.loc['B', 'ret_net_25']:.1%} vs {TP.loc['M', 'ret_net_25']:.1%} a year). The quarterly book's edge disappears ({p2['diff']:+.3f}).

The data show that the survivor list inflated the signal more than the implementation gain; they do not show why.

## 6. What this does and does not show

- **A narrow fail is still a fail.** The point estimate favours the band at every cost level and on both lists, but at 25 bp the interval includes zero on both, and p {p1['p']:.3f} on the corrected list is above the gate. Two trials in a programme that counts {N_PROG}; programme-wide q {q1:.2f}.
- **Power is limited.** {NM} months is a short sample for detecting Sharpe differences of 0.05–0.10. A real but modest gain and noise are hard to tell apart here.
- **The cost model drives the story.** Costs are linear and the same for every stock, at 25 bp per side. Real costs rise with trade size and fall with liquidity (Frazzini, Israel & Moskowitz 2018; Patton & Weller 2020 estimate what fund managers actually pay); for a large book that should favour the band. But at the 10 bp that is closer to institutional large-cap impact, the band's edge is {PR['B_vs_M_10bp']['diff']:+.3f} (p {PR['B_vs_M_10bp']['p']:.3f}).
- **Trading less is mixed with holding more.** The band held about {TP.loc['B', 'avg_names'] - TP.loc['M', 'avg_names']:.0f} more names than the monthly book. A 79–81-name monthly book or a placebo with the same turnover cut was not run.
- **One band, one signal.** Only the 10%/30% band was tested, and only on large-cap momentum.
- **Taxes not studied.** A band and a quarterly book also defer realised gains, which matters for a taxable investor; nothing here measures that.
- **Housekeeping.** The corrected-list run's log (`results_pit/_run_turnover.py.log`) shows the trial codes the pre-registration was signed with (A09-1/2); `results_pit/summary.json` uses the current codes (A11-1/2) after the 14 October renumbering.

## 7. Verdict

A buffer band cut turnover by half, kept the gross Sharpe, and improved the estimated net Sharpe at every cost level tested, on both stock lists. At the pre-registered 25 bp per side the gain did not clear the bar, so the band is not proven better; at realistic institutional costs the gain is smaller still, and in money the monthly book was not beaten. The stronger result is what the stock-list fix did: it took most of momentum's apparent edge away and made the case for trading less larger, with a break-even cost of {PR['breakeven_cost_bp']:.0f} bp per side. If you run a systematic book, a buffer band is a cheap, low-risk thing to try before searching for a better signal. Just do not expect this test to have proven it for you.

## Reproduce

```bash
python code/run_turnover.py   # A11-1..2 + reported, results/summary.json (registered list)
P10_UNIVERSE=sp500_pit P10_RESULTS=results_pit python code/run_turnover.py   # corrected list (the record)
python code/make_figures.py && python code/make_teaser_drawing.py && python code/build_article.py
```

## References

- Constantinides, G. M. (1986). Capital market equilibrium with transaction costs. *Journal of Political Economy*, 94(4).
- Davis, M. H. A. & Norman, A. R. (1990). Portfolio selection with transaction costs. *Mathematics of Operations Research*, 15(4).
- DeMiguel, V., Martín-Utrera, A., Nogales, F. J. & Uppal, R. (2020). A transaction-cost perspective on the multitude of firm characteristics. *Review of Financial Studies*, 33(5).
- Detzel, A., Novy-Marx, R. & Velikov, M. (2023). Model comparison with transaction costs. *Journal of Finance*, 78(3).
- Donohue, C. & Yip, K. (2003). Optimal portfolio rebalancing with transaction costs. *Journal of Portfolio Management*, 29(4).
- Frazzini, A., Israel, R. & Moskowitz, T. J. (2018). Trading costs. Working paper, SSRN 3229719.
- Gârleanu, N. & Pedersen, L. H. (2013). Dynamic trading with predictable returns and transaction costs. *Journal of Finance*, 68(6).
- Jegadeesh, N. & Titman, S. (1993). Returns to buying winners and selling losers. *Journal of Finance*, 48(1).
- Korajczyk, R. A. & Sadka, R. (2004). Are momentum profits robust to trading costs? *Journal of Finance*, 59(3).
- Leland, H. E. (2000). Optimal portfolio implementation with transactions costs and capital gains taxes. Working paper, University of California, Berkeley.
- Lesmond, D. A., Schill, M. J. & Zhou, C. (2004). The illusory nature of momentum profits. *Journal of Financial Economics*, 71(2).
- Novy-Marx, R. & Velikov, M. (2016). A taxonomy of anomalies and their trading costs. *Review of Financial Studies*, 29(1).
- Patton, A. J. & Weller, B. M. (2020). What you see is not what you get: the costs of trading market anomalies. *Journal of Financial Economics*, 137(2).
- Politis, D. N. & Romano, J. P. (1994). The stationary bootstrap. *Journal of the American Statistical Association*, 89(428).

*Not investment advice. Song title used as a cultural reference only; no lyrics are quoted.*
"""
write_article(ROOT, STEM, md, "Money for Nothing")

# 23 Oct 2026: click teaser (00_Planning/TEASER_STYLE_2026-10-21.md, as A04-A10). The post asks; the article answers.
post = f"""MONEY FOR NOTHING: does trading less pay?

Every systematic strategy has a hidden cost line, and it grows every time you trade. Novy-Marx & Velikov (2016) showed that simple "trade less" rules recover much of what trading costs eat.

I tested the simplest one, with the tests written down first: a 50-stock momentum book of US large caps, 2013–2026, with a buffer band that buys the top 10% and sells only below the top 30%. At first sight it cut trading in half: turnover fell from {TP.loc['M', 'turnover_ann']:.0%} to {TP.loc['B', 'turnover_ann']:.0%} a year.

Three questions before you trade less:
1. Did trading half as much pay?
2. What happened to momentum on a clean stock list?
3. At what cost does trading less pay in money?

Your answer to question 1 in the comments, then check it here, with tables, code and the pre-registration: {REPO} · Not investment advice.

#investing #quant #portfoliomanagement #tradingcosts
"""
write_teaser(ROOT, post, "hero_money_for_nothing_teaser.png", "Money for Nothing", "22 December 2026")   # teaser poster asks, article poster answers
click_layout(ROOT, "teaser_calendar.png", alt="Drawing: a lazy month on a calendar, three days circled, one per question")   # code/make_teaser_drawing.py
write_readme(ROOT, "A12 Money for Nothing: does trading less pay?", ["run_turnover.py", "make_figures.py", "make_teaser_drawing.py", "build_article.py"])
rd = os.path.join(ROOT, "README.md"); txt = open(rd, encoding="utf-8").read()
txt = "\n".join(l for l in txt.splitlines() if not l.startswith("Publication slot:"))
txt += ("\n\nCorrected-list results (the record) are in `results_pit/`; its run log shows the signed trial codes A09-1/2 (now A11-1/2)."
        "\nPublication slot: Tuesday 22 December 2026 (Now Showing No. 12).\n")
open(rd, "w", encoding="utf-8").write(txt)
try:
    make_pdfs(ROOT, STEM)
except Exception as e:  # no browser here: the PDFs are printed elsewhere
    print("PDFs not built here:", type(e).__name__)
print(post); print("words", len(post.split()))

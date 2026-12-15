# -*- coding: utf-8 -*-
"""Render A10 'Inception' (teaser + deep article + PDFs). Single source since the 23 Oct 2026 stress test: carries the
8 Oct revision (v2) plus the stress-test fixes. article/inception_v2.md is kept as history."""
import csv
import json
import os
import re
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_shared", "lib10"))
from common import click_layout, make_pdfs, write_article, write_readme, write_teaser  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RES = os.path.join(ROOT, "results"); RR = os.path.join(ROOT, "results_a10r")
S = json.load(open(os.path.join(RES, "summary.json"))); R = S["reported"]; a1, a2 = S["A10-1"], S["A10-2"]
AC = json.load(open(os.path.join(RES, "autocorr.json")))
A3 = json.load(open(os.path.join(RR, "summary_a10_3.json"))); A4 = json.load(open(os.path.join(RR, "summary_a10_4.json")))
RB = json.load(open(os.path.join(RES, "robustness_2026-10-23.json"))); P0 = RB["phi0_null"]; AR = RB["ar1_null_a10_3"]
T = pd.read_csv(os.path.join(RES, "rules_is_oos.csv"), index_col=0)
# programme gate: one source for every article (PROGRAMME_GATE.csv, rebuilt 23 Oct 2026)
G = {r["trial"]: r for r in csv.DictReader(open(os.path.join(ROOT, "..", "PROGRAMME_GATE.csv"), encoding="utf-8"))}
N_PROG = int(re.search(r"counted as (\d+) for the multiple-testing", open(os.path.join(ROOT, "..", "PROGRAMME_GATE.md"), encoding="utf-8").read()).group(1))
q = {k: float(G[k]["q_BH"]) for k in ("A10-1", "A10-2", "A10-3", "A10-4")}
REPO = "hgjerning.github.io/now-showing/inception"; STEM = "inception"; best = S["best_rule"]
phi_mean = float(np.mean(list(A3["phi_by_year"].values()))); phi_70 = float(np.mean([v for k, v in A3["phi_by_year"].items() if 1970 <= int(k) <= 1979]))
turn = A4["turnover_per_year_top10"]; t_lo, t_hi = min(turn.values()), max(turn.values())
c10, c0, c25 = A4["10bp"], A4["0bp"], A4["25bp"]; be = A4["breakeven_cost_best_rule_bp"]
fl = lambda p, n: f"≤ {p:.4f}" if abs(p - 1 / (n + 1)) < 1e-9 else f"{p:.4f}"     # smallest attainable p printed as a bound

# Table 3 and family checks, computed from results/rules_is_oos.csv (descriptive)
T["dec"] = pd.qcut(T.diff_is.rank(method="first"), 10, labels=False) + 1
D = T.groupby("dec").agg(is_=("diff_is", "mean"), oos=("diff_oos", "mean"), beat=("diff_oos", lambda s: (s > 0).mean()))
sp = lambda d: float(d.diff_is.rank().corr(d.diff_oos.rank()))
no_rsi2 = T[~T.index.str.contains("RSI2")]; no_rsi = T[~T.index.str.contains("RSI")]
top100 = T.sort_values("diff_is", ascending=False).head(100)
T3 = "| In-sample decile | Mean Sharpe gain 1929–1986 | Mean Sharpe gain 1987–2026 | Share beating buy-and-hold 1987–2026 |\n|---|---:|---:|---:|\n" + "\n".join(
    f"| {i}{' (worst 100)' if i == 1 else (' (best 100)' if i == 10 else '')} | {r.is_:+.2f} | {r.oos:+.2f} | {('**' + format(r.beat, '.0%') + '**') if i == 10 else format(r.beat, '.0%')} |"
    for i, r in D.iterrows())

T1 = f"""| Trial | Registered | Hypothesis | Estimate | p | Gate | Programme q | Verdict |
|---|---|---|---|---:|---:|---:|---|
| A10-1 | 25 Sep | In-sample (1929–1986), the best of 1,000 rules beats buy-and-hold after correcting for the search | best Sharpe **{a1['best_is_sharpe']:.2f}** vs {a1['bh_is_sharpe']:.2f} | Reality Check {fl(a1['rc_p'], 2000)} | 0.025 | {q['A10-1']:.3f} | **PASS** (before costs) |
| A10-2 | 25 Sep | The in-sample winner beats buy-and-hold out of sample (1987–2026) | Sharpe **{a2['oos_sharpe_best']:.2f}** vs {a2['oos_sharpe_bh']:.2f}, diff {a2['diff']:+.2f} [{a2['lo']:+.2f}, {a2['hi']:+.2f}] | {a2['p']:.3f} | 0.025 | {q['A10-2']:.2f} | fail |
| A10-3 | 8 Oct | The best rule's advantage ({a1['best_is_diff']:.2f}) is more than year-by-year autocorrelation produces (500 simulated markets) | simulated best: median {A3['sim_max_p50']:.2f}, 97.5th percentile {A3['sim_max_p975']:.2f}, largest {AR['sim_max_max']:.2f} | {fl(A3['p'], 500)} | 0.025 | {q['A10-3']:.3f} | **PASS** |
| A10-4 | 8 Oct | A10-1 survives 0.1% (10 bp) a trade, T-bill cash and excess-return Sharpe ratios | best advantage {c10['best_diff']:.2f} | {c10['p']:.2f} | 0.025 | {q['A10-4']:.2f} | fail |
"""
T2 = "| In-sample rank | Rule | Sharpe gain 1929–1986 | Sharpe gain 1987–2026 |\n|---:|---|---:|---:|\n" + "\n".join(
    f"| {i + 1} | `{t['rule']}` | {t['is_diff']:+.2f} | {t['oos_diff']:+.2f} |" for i, t in enumerate(R["top10"]))

md = f"""# Inception: what happens when you mine 1,000 trading rules?

### The best of 1,000 rules passed the search correction before costs, then was ordinary for the next 40 years

![Now Showing](../figures/hero_inception.png)

*Henrik Gjerning · Rude Investment Consulting · Project 10, article A10 · Revised 8 October 2026; stress-tested 23 October 2026; publishes 15 December 2026*

> **In one paragraph.** I generated 1,000 trading rules for the US stock index and searched 1929–1986 for the best one. The winner, `{best}`, had a Sharpe of {a1['best_is_sharpe']:.2f} against {a1['bh_is_sharpe']:.2f} for buy-and-hold, and to my surprise it **survived White's Reality Check** (p {fl(a1['rc_p'], 2000)}, the smallest the test can give), the standard correction for having searched. That makes it unlikely to be luck *before costs*: with 0.1% a trade and interest on cash, the pass disappears (p {c10['p']:.2f}); the winner breaks even at {be:.0f} bp, and the top ten rules switch position {t_lo:.0f}–{t_hi:.0f} times a year. Then came the next 40 years. From 1987 to 2026 the same rule had a Sharpe of {a2['oos_sharpe_best']:.2f} against {a2['oos_sharpe_bh']:.2f} for buy-and-hold and ranked {a2['oos_rank_of_is_winner']} of 1,000: ordinary, not a disaster (the difference is not significant). The leaderboard turned upside down: the rank correlation between in-sample and out-of-sample results was **{R['spearman_is_oos']:+.2f}**, and **none of the 100 best in-sample rules beat buy-and-hold afterwards**. {R['share_beat_bh_is']:.0%} of all rules beat buy-and-hold in-sample; {R['share_beat_bh_oos']:.0%} did out of sample. This is a replication: Sullivan, Timmermann & White (1999) found the same pattern for the Brock, Lakonishok & LeBaron rules. A follow-up test showed that the old index's year-by-year autocorrelation cannot produce the winner's advantage on its own (A10-3, p {fl(A3['p'], 500)}). Why the pattern was there, and why it went, is not settled here. **2 of 4 registered tests passed.**

**Statistics box.** *Trial codes: the signed pre-registrations call these trials A12-1 to A12-4; they are A10-1 to A10-4 here, after the 14 Oct renumbering.* S&P 500 daily closes 1928–2026 (EODHD `GSPC.INDX`, identical on every day to the Yahoo series the results were computed on; checked 2 Dec 2026): the S&P 90 daily index to March 1957, the S&P 500 after; price index (no dividends); no Saturday sessions before 1952. Main tests: cash earns 0, no costs. The signal at close t sets the position for t+1. Monthly returns; Sharpe annualised. In-sample 1929-01 → 1986-12 ({R['months_is']} months), out of sample 1987-01 → 2026-08 ({R['months_oos']} months); the 1987 split follows Brock, Lakonishok & LeBaron (1992), whose data end in 1986, and was fixed in the pre-registration. A10-1: White (2000) Reality Check on the maximum of 1,000 Sharpe differences, stationary bootstrap (block 6, 2,000 draws; the smallest attainable p is 0.0005). A10-2: paired stationary bootstrap (10,000 draws). A10-3 and A10-4 registered 8 Oct 2026 (`PREREGISTRATION_A10_R_2026-10-08.md`), before they were run. Four trials, gate 0.025 each; family gate for the six October replications 0.0083. **A10-1 and A10-3 passed; A10-2 and A10-4 failed.** Programme-wide ({N_PROG} trials, Benjamini–Hochberg): A10-1 q {q['A10-1']:.3f}, A10-3 q {q['A10-3']:.3f} (both pass at a 5% false discovery rate), A10-2 and A10-4 fail; none survives Holm at 5%. The 23 October point-in-time stock-list rule does not apply: this is an index series. Deviation from the pre-registration: the generator produced 88 base rules, not the 150 I wrote down, so 912 random combinations make up the 1,000. Section 3's tables and checks marked "reported" are descriptive and were not pre-registered.

---

## 1. Why this matters now

Cheap computing and AI coding assistants make it trivial to test thousands of strategy variants in an afternoon. The best in-sample backtest becomes noise quickly as the number of trials grows (Bailey, Borwein, López de Prado & Zhu 2014), so the bar for a discovery must rise with the number of things tried (Harvey, Liu & Zhu 2016; Harvey & Liu 2015). White (2000), Hansen (2005) and Romano & Wolf (2005) built the tools to correct for the search. This article runs the experiment on purpose, with the correction, and then looks at the next 40 years. It is a replication on a new rule set: Brock, Lakonishok & LeBaron (1992) found that simple trading rules beat the Dow up to 1986; Sullivan, Timmermann & White (1999) showed the best of their rules passed the Reality Check on 1897–1986 and then failed from 1987. A rule that fits 1929–1986 well explains that period; only the out-of-sample test says whether it forecasts.

## 2. Results

**Table 1. The pre-registered trials**

{T1}

![Figure 1](../figures/fig1_is_vs_oos.png)

**Table 2. The ten best in-sample rules**

{T2}

On average the top ten gained {R['top10_is_mean_diff_is']:+.2f} in Sharpe in-sample and {R['top10_is_mean_diff_oos']:+.2f} out of sample. Not one of them beat buy-and-hold after 1986.

![Figure 2](../figures/fig2_best_rule_growth.png)

## 3. The upside-down leaderboard

**Table 3. All 1,000 rules by in-sample decile (reported, descriptive)**

{T3}

The in-sample ranking was misleading at the top: the two best deciles did worst afterwards. The best rule out of sample, `{R['best_oos_rule']}` ({R['best_oos_diff']:+.2f}), was unremarkable before 1987. Bailey et al. (2014) predict exactly this negative relation when a pattern has "memory" and then reverts. Two checks (reported):

- **It is not only one family.** All ten top rules contain a two-day RSI above 50 or 60, which means "stay in after up days": short-term momentum in the daily index. Removing the {len(T) - len(no_rsi2)} rules that contain it, the rank correlation among the remaining {len(no_rsi2)} is still {sp(no_rsi2):+.2f}; removing every RSI rule, it is {sp(no_rsi):+.2f}. Weaker, but the same sign.
- **The 1,000 rules are not 1,000 independent ideas.** Many are near-copies (`RSI2>50 AND RSI2>40` is simply `RSI2>50`); there are 923 distinct result pairs. The Reality Check allows for this correlation, but "1,000 tries" overstates the variety searched. The Reality Check is also conservative (Hansen 2005), so the pass does not come from a lenient test.

## 4. Why did the dream end? Autocorrelation and costs

I predicted A10-1 would fail. It passed. Any story about why is written after the fact, so treat this section as a candidate explanation, reported, not tested. The winning ingredient, short-term momentum, fits a known feature of the old index. Before 1987 the index's daily returns were slightly positively autocorrelated (lag-1 autocorrelation {AC['is']:+.2f}); since 1987 they have been negatively autocorrelated ({AC['oos']:+.2f}). Index returns were long known to be positively autocorrelated at short horizons (Lo & MacKinlay 1988). Part of that can come from stocks that did not all trade at the close, so the index's moves were spread over several days, but Lo & MacKinlay (1990) find that this nontrading effect explains only a small part; Ahn, Boudoukh, Richardson & Whitelaw (2002) find index autocorrelation that futures do not share. In the 1940s, 5.3% of the daily index returns are exactly zero. Investors could hold the index through index funds from the 1970s, whose prices were struck from the same closes; the barrier to using this pattern was cost: switching {t_lo:.0f}–{t_hi:.0f} times a year in a 500-stock portfolio.

**Tested in October 2026 (`PREREGISTRATION_A10_R_2026-10-08.md`).** The full-period lag-1 autocorrelation of {AC['is']:+.2f} hides large swings: fitted year by year, it averaged {phi_mean:+.2f} and reached {phi_70:+.2f} in the 1970s. A10-3 simulated 500 markets that keep each year's mean, volatility and autocorrelation and nothing else, and ran all 1,000 rules on each. None of the 500 reached the real advantage of {a1['best_is_diff']:.2f} (p {fl(A3['p'], 500)}; median {A3['sim_max_p50']:.2f}, 97.5th percentile {A3['sim_max_p975']:.2f}, largest {AR['sim_max_max']:.2f}). I predicted that test would fail; it passed. On {A3['share_best_is_rsi2']:.0%} of those simulated markets the best rule was also an RSI2 rule.

**What the autocorrelation does, checked in the stress test (reported, not tested).** A null with each year's mean and volatility but *no* autocorrelation (each year's days resampled at random, 500 paths, seed 42) already gives a best-of-1,000 advantage of median {P0['sim_max_p50']:.2f} (97.5th percentile {P0['sim_max_p975']:.2f}): searching 1,000 rules on a market with no memory at all produces most of what the autocorrelated markets produce. What autocorrelation changes is *which* rule wins: an RSI2 rule is the best on {A3['share_best_is_rsi2']:.0%} of the autocorrelated paths and on {P0['share_best_is_rsi2']:.0%} of the memoryless ones. Neither null reaches {a1['best_is_diff']:.2f}. (A variant with one constant autocorrelation for the whole period, reported on 8 Oct, also dropped each year's mean and volatility, so it cannot isolate the effect of the year-to-year swings and is not used here.)

**Costs settle the practical question (A10-4).** With 0.1% a trade and T-bill interest on cash, the search-corrected pass disappears (p {c10['p']:.2f}). The winner's advantage is gone at {be:.0f} bp a trade, a low cost for trading a 500-stock index before futures existed. With T-bill cash and no costs the advantage is slightly *larger* ({RB['tbill_cash_0bp_gap']:.3f} against {RB['no_cost_cash0_gap']:.3f}; p {fl(c0['p'], 2000)}); at 25 bp it is p {c25['p']:.2f}.

The lesson does not depend on the mechanism. A search correction guards against trying too many things in one sample. It does not guard against costs, or against a world that changes.

## 5. What this does and does not show

- **The rule family is my own.** Price, moving-average, momentum, breakout, RSI and calendar rules on one index. Other families, such as volume or cross-asset signals, might behave differently. Bajgrowicz & Scaillet (2012) reach the same verdict on the Dow from 1897 with a false-discovery approach, once costs are included.
- **The correction covers the 1,000 rules, not my other choices:** the rule family, the 1987 split (which follows the earlier literature) and this article's place in a programme of {N_PROG} trials.
- **Which assumptions favour the rules.** No costs and price-only returns favour them. Cash at 0 works *against* them: with T-bill interest the advantage rises from {RB['no_cost_cash0_gap']:.2f} to {RB['tbill_cash_0bp_gap']:.2f}. Adding approximate decade dividend yields (a stress-test check) gives an advantage of 0.88–0.93; it still fails at 10 bp.
- **Data.** The series is the S&P 90 to March 1957; Saturday sessions before 1952 are missing; 5.3% of 1940s days show no change. Calendar rules exit one day late (out on day 2 of the next month, not day 1); the 250- and 300-day moving-average rules sit in cash in early 1929 for lack of history.
- **Untested.** Costs were tested in-sample only (A10-4); whether costs would make the out-of-sample picture worse is not tested.
- **One index.** The same experiment on other markets would be a new set of trials.
- **What would change the conclusion:** a top in-sample decile that also led out of sample on other indices or with costs.

## 6. Verdict

In-sample, a short-term pattern in the old index survived a proper correction for 1,000 tries, before costs; at 0.1% a trade it did not. Out of sample, the winner was ordinary, the top hundred rules all trailed buy-and-hold, and the leaderboard was upside down, as it was for Sullivan, Timmermann & White's rules. The old index's autocorrelation cannot produce the winner's advantage on its own, and the data cannot say why the pattern was there or why it went. For this rule family on this index, the in-sample winner told me nothing useful about the next 40 years. Before trusting a mined strategy, ask three questions. How many tries did it take? What does it cost to trade? Does the world that produced it still exist?

## What I would research next

- Run the same 1,000 rules on index futures from 1982, where stale closing prices play no role.
- Test whether a costs-aware search (rules that trade rarely) keeps any out-of-sample edge.

## Reproduce

```bash
python code/run_mining.py            # A10-1..2 + reported (about 30 s)
python code/run_a10r.py a10_3        # A10-3, 500 simulated markets (about 10 min)
python code/run_a10r.py a10_4        # A10-4, costs and T-bill cash (needs the Ken French factors file)
python code/make_figures.py && python code/make_teaser_drawing.py && python code/build_article.py
```

Table 3 and the family checks in section 3 are computed directly from `results/rules_is_oos.csv`; the stress-test checks are in `results/robustness_2026-10-23.json`. The price file is not redistributed (`data/README.md`).

## References

- Ahn, D.-H., Boudoukh, J., Richardson, M. & Whitelaw, R. F. (2002). Partial adjustment or stale prices? Implications from stock index and futures return autocorrelations. *Review of Financial Studies*, 15(2).
- Bailey, D. H., Borwein, J. M., López de Prado, M. & Zhu, Q. J. (2014). Pseudo-mathematics and financial charlatanism: the effects of backtest overfitting on out-of-sample performance. *Notices of the American Mathematical Society*, 61(5).
- Bailey, D. H., Borwein, J. M., López de Prado, M. & Zhu, Q. J. (2017). The probability of backtest overfitting. *Journal of Computational Finance*, 20(4).
- Bajgrowicz, P. & Scaillet, O. (2012). Technical trading revisited: false discoveries, persistence tests, and transaction costs. *Journal of Financial Economics*, 106(3).
- Brock, W., Lakonishok, J. & LeBaron, B. (1992). Simple technical trading rules and the stochastic properties of stock returns. *Journal of Finance*, 47(5).
- Hansen, P. R. (2005). A test for superior predictive ability. *Journal of Business & Economic Statistics*, 23(4).
- Harvey, C. R. & Liu, Y. (2015). Backtesting. *Journal of Portfolio Management*, 42(1).
- Harvey, C. R., Liu, Y. & Zhu, H. (2016). … and the cross-section of expected returns. *Review of Financial Studies*, 29(1).
- Lo, A. W. & MacKinlay, A. C. (1988). Stock market prices do not follow random walks: evidence from a simple specification test. *Review of Financial Studies*, 1(1).
- Lo, A. W. & MacKinlay, A. C. (1990). An econometric analysis of nonsynchronous trading. *Journal of Econometrics*, 45(1–2).
- Politis, D. N. & Romano, J. P. (1994). The stationary bootstrap. *Journal of the American Statistical Association*, 89(428).
- Romano, J. P. & Wolf, M. (2005). Stepwise multiple testing as formalized data snooping. *Econometrica*, 73(4).
- Sullivan, R., Timmermann, A. & White, H. (1999). Data-snooping, technical trading rule performance, and the bootstrap. *Journal of Finance*, 54(5).
- White, H. (2000). A reality check for data snooping. *Econometrica*, 68(5).

*Not investment advice. Film title used as a cultural reference only.*
"""
write_article(ROOT, STEM, md, "Inception")

# 23 Oct 2026: click teaser (00_Planning/TEASER_STYLE_2026-10-21.md, as A04-A09). The post asks; the article answers.
post = f"""INCEPTION: what happens when you mine 1,000 trading rules?

With AI coding tools, anyone can test a thousand trading ideas in an afternoon. The danger is old: try enough rules and one will look brilliant by luck. White's Reality Check (2000) was built to correct for exactly that.

So I did it on purpose: 1,000 rules for the US stock index, searched on 1929–1986, with the tests written down first. At first sight the winner had a Sharpe of {a1['best_is_sharpe']:.2f} against {a1['bh_is_sharpe']:.2f} for buy-and-hold.

Three questions before you trust the backtest:
1. Was the winner just lucky?
2. What happened after 1987?
3. A real pattern, or a quirk of the old index?

Your answer to question 1 in the comments, then check it here, with tables, code and the pre-registration: {REPO} · Not investment advice.

#quant #backtesting #datascience #investing
"""
write_teaser(ROOT, post, "hero_inception_teaser.png", "Inception", "15 December 2026")   # teaser poster asks, article poster answers
click_layout(ROOT, "teaser_top.png", alt="Drawing: a spinning top with three numbered layers, one per question")   # code/make_teaser_drawing.py
write_readme(ROOT, "A10 Inception: what happens when you mine 1,000 trading rules?",
             ["rules.py", "run_mining.py", "run_a10r.py", "make_figures.py", "make_teaser_drawing.py", "build_article.py"])
rd = os.path.join(ROOT, "README.md"); txt = open(rd, encoding="utf-8").read()
txt = txt.replace("Raw Sharadar prices and fundamentals are licensed and are **not** included.", "Raw prices (S&P 500 daily closes, EODHD `GSPC.INDX`) are **not** redistributed; see `data/README.md`.")
txt = "\n".join(l for l in txt.splitlines() if not l.startswith("Publication slot:"))
txt += ("\n\nThe Storm P. drawing in `figures/` (1920) is in the public domain and is not covered by this folder's CC BY licence."
        "\nPublication slot: Tuesday 15 December 2026 (Now Showing No. 10).\n")
open(rd, "w", encoding="utf-8").write(txt)
try:
    make_pdfs(ROOT, STEM)
except Exception as e:  # no browser here: the PDFs are printed elsewhere
    print("PDFs not built here:", type(e).__name__)
print(post); print("words", len(post.split()))

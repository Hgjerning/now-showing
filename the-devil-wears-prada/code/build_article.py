# -*- coding: utf-8 -*-
"""Render A62 'The Devil Wears Prada' (teaser + deep article + PDFs). Reads results/ and code/article_template.md only.
Before rendering, every key number quoted in the template is checked against the results files (a mismatch stops the build)."""
import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_shared", "lib10"))
from common import click_layout, make_pdfs, write_article, write_readme, write_teaser  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RES = os.path.join(ROOT, "results")
REPO = "hgjerning.github.io/now-showing/the-devil-wears-prada"; STEM = "the_devil_wears_prada"
S = json.load(open(os.path.join(RES, "th1_summary_corrected.json"))); H1, H2, REP, BD, BT = (S["H1_hot_24m_excess"], S["H2_rising_12m_excess"],
                                                                               S["reported"], S["ben_david_first60m"], S["by_theme"])
md = open(os.path.join(ROOT, "code", "article_template.md"), encoding="utf-8").read()

# ---- number check: the template's figures must equal the results files
Y = pd.read_csv(os.path.join(RES, "theme_attention_yearly.csv"))
ny = Y[Y.source == "nyt"].pivot(index="year", columns="theme", values="share") * 100
M = pd.read_csv(os.path.join(RES, "theme_attention_monthly.csv")); M = M[M.source == "nyt"]; M["month"] = pd.PeriodIndex(M.month, freq="M")
r12 = (M.pivot(index="month", columns="theme", values="share").sort_index() * 100).rolling(12).mean().dropna()
r12 = r12[r12.index <= pd.Period("2026-09", "M")]
PN = pd.read_csv(os.path.join(RES, "th1_panel_corrected.csv")); H = PN[PN.hot].dropna(subset=["x24"])
hx = sorted(v["hot_x24"] for v in BT.values() if v["hot_x24"] is not None and v["hot_months_with_24m"] >= 5)
p = lambda v, d=1: f"{v * 100:+.{d}f}%".replace("+-", "−").replace("-", "−")
want = {
    "H1 mean": (f"**{p(H1['mean'])}**".replace("+", ""), True), "H1 p": (f"| {H1['p_one_sided']:.2f} |", True),
    "H2 mean": (f"**{p(H2['mean'])}**".replace("+", ""), True), "H2 p": (f"| {H2['p_one_sided']:.2f} |", True),
    "H1 n": (f"{H1['n_obs']} theme-months, {H1['n_themes']} themes", True), "H2 n": (f"{H2['n_obs']} theme-months, {H2['n_themes']} themes", True),
    "hot36": (p(REP["hot_36m"]), True), "rising36": (p(REP["rising_36m"]), True), "other24": (p(REP["other_24m"]), True),
    "BD mean": (f"**{BD['mean_excess'] * 100:.1f} percentage points**".replace("-", "−"), True), "BD t": (f"t {BD['t']:.1f}".replace("-", "−"), True),
    "BD n": (f"{BD['n_etfs']} ETFs", True), "median hot": (f"median theme was about {pd.Series(hx).median() * 100:+.0f}%", True),
    "positives": (f"{sum(v > 0 for v in hx)} of the {len(hx)} themes", True),
    "AI 2026": (f"{ny.loc[2026, 'ai_robotics']:.2f}%", True), "climate 2021": (f"{ny.loc[2021, 'climate_green']:.2f}%", True),
    "env peak": (f"{r12.environment_1990s.max():.2f}% in {r12.environment_1990s.idxmax().strftime('%B %Y')}", True),
    "climate 12m peak": (f"({r12.climate_green.max():.2f}%)", True),
    "hot median per month": (f"(median {p(float(H.x24.median()))})", True),
    "hot share trailing": (f"{(H.x24 < 0).mean():.0%} trailed the index", True),
    "without cannabis": (f"({p(float(H[H.theme != 'cannabis'].x24.mean()))})", True),
    "nyt n": (f"{Y[Y.source == 'nyt'].groupby('year').articles.first().sum() / 1e6:.1f} million New York Times", True),
}
bad = [k for k, (s, _) in want.items() if s not in md]
if bad:
    for k in bad: print("NUMBER CHECK FAILED:", k, "expected text:", want[k][0])
    sys.exit(1)
print(f"number check: {len(want)} of {len(want)} agree with results/")

write_article(ROOT, STEM, md, "The Devil Wears Prada")

post = f"""THE DEVIL WEARS PRADA: do investment themes go out of fashion?

Every season has its theme: gold in 1980, the environment in 1991, dotcom in 2000, crypto in 2022, AI, space and defence now. In 4.5 million newspaper articles from 1980 to 2026, the cycles are easy to see. The question is whether the money follows the fashion.

I wrote two tests down before looking at a single return, on 36 theme ETFs (returns from 2002).

Three questions:
1. Which investment fashion was loudest in the early 1990s, and did it come back?
2. When a theme is at its loudest, is that the moment to sell?
3. Is it better to buy a theme early, while it is still rising?

Your answer to question 3 in the comments, then check it here, with tables, code and the pre-registration: {REPO}

#investing #thematicinvesting #ETF #statistics
"""
write_teaser(ROOT, post, "hero_the_devil_wears_prada_teaser.png", "The Devil Wears Prada", "December 2026")
click_layout(ROOT, "teaser_rail.png", alt="Drawing: a clothes rail of investment fashions, each tagged with its peak season")
write_readme(ROOT, "A13 The Devil Wears Prada: do investment themes go out of fashion?",
             ["make_figures.py", "make_teaser_drawing.py", "build_article.py"],
             extra="\nNo. 13, Tue 29 Dec 2026. Trial TH-1 (H1, H2), signed and run 27 Oct 2026; code in `Research/themes/` "
                   "(theme_attention.py, th1_run.py). results/ holds newspaper attention counts (no prices) and the TH-1 summary.\n")
_rp = os.path.join(ROOT, "README.md"); _rt = open(_rp, encoding="utf-8").read()  # 28 Dec 2026: the shared footer carries the wrong date for this article
open(_rp, "w", encoding="utf-8").write(_rt.replace("Pipeline run: 25 September 2026.", "Tests run once: 27 October 2026."))
make_pdfs(ROOT, STEM)
print(post); print("words", len(post.split()))

# -*- coding: utf-8 -*-
"""A62 figures + posters (film: The Devil Wears Prada, 2006). Reads results/ only.
results/theme_attention_yearly.csv, theme_attention_monthly.csv = D:\\RudeData\\text\\theme_attention\\v4_2026-10-28 (attention counts, no prices);
results/th1_summary.json = TH-1 run of 27 Oct 2026 (Research/themes/th1_run.py)."""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_shared", "lib10"))
from common import BLUE, GREY, ORANGE, RED, mpl_style  # noqa: E402
from poster import BOLD, DIM, poster  # noqa: E402
from poster import INK as PINK  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RES, FIG = os.path.join(ROOT, "results"), os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True); mpl_style(plt)
INK, INK2, GREEN = "#0b0b0b", "#52514e", "#1b7837"
NAMES = {"gold": "Gold", "nuclear_uranium": "Nuclear & uranium*", "defense": "Defence", "emerging_bric": "Emerging markets / BRIC",
         "ageing": "Ageing", "biotech_genomics": "Biotech & genomics", "dotcom_internet": "Dotcom / internet", "shale_fracking": "Shale / fracking",
         "fintech_payments": "Fintech & payments", "metaverse_vr": "Metaverse & VR", "cybersecurity": "Cybersecurity", "food_agtech": "Food tech",
         "climate_green": "Climate & green energy", "cannabis": "Cannabis", "crypto_blockchain": "Crypto & blockchain", "ev_batteries": "EVs & batteries",
         "space": "Space", "ai_robotics": "AI & robotics"}
Y = pd.read_csv(os.path.join(RES, "theme_attention_yearly.csv"))
M = pd.read_csv(os.path.join(RES, "theme_attention_monthly.csv")); M = M[M.source == "nyt"]
M["month"] = pd.PeriodIndex(M.month, freq="M")
R12 = (M.pivot(index="month", columns="theme", values="share").sort_index() * 100).rolling(12).mean().dropna()
R12 = R12[R12.index <= pd.Period("2026-09", "M")]
S = json.load(open(os.path.join(RES, "th1_summary_corrected.json")))   # MJ from January 2018; th1_summary.json = run of record

# Figure 1: NYT attention heatmap, each theme scaled to its own peak year
P = Y[(Y.source == "nyt")].pivot(index="theme", columns="year", values="share").loc[list(NAMES)]
P = P.loc[P.idxmax(axis=1).sort_values(kind="stable").index]; Sc = P.div(P.max(axis=1), axis=0)
fig, ax = plt.subplots(figsize=(12, 7.2), dpi=160)
ax.imshow(Sc.values, aspect="auto", cmap="YlOrRd", vmin=0, vmax=1); ax.grid(False)
ax.set_yticks(range(len(Sc))); ax.set_yticklabels([NAMES[t] for t in Sc.index], fontsize=10)
yrs = list(Sc.columns); ax.set_xticks([i for i, y in enumerate(yrs) if y % 5 == 0]); ax.set_xticklabels([y for y in yrs if y % 5 == 0])
for i, t in enumerate(Sc.index):
    ax.text(int(np.argmax(Sc.loc[t].values)), i, "●", ha="center", va="center", fontsize=7, color="black")
ax.set_title("Theme attention in the New York Times, 1980–2026", loc="left", fontsize=13, fontweight="bold", color=INK, pad=22)
ax.text(0, 1.01, "share of articles mentioning each theme, scaled to the theme's own peak year (●)", transform=ax.transAxes, fontsize=9.5, color=INK2)
fig.text(0.01, 0.01, "Source: NYT Archive API, headlines + abstracts, 4.2 million articles. *Nuclear in the 1980s is mostly accident and protest news, "
         "not investment. 2026 = January to early October.", fontsize=8, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(os.path.join(FIG, "fig1_attention_heatmap.png")); plt.close(fig)

# Figure 2: two environment fashions, two vocabularies, 
x = R12.index.to_timestamp()
fig, ax = plt.subplots(figsize=(11, 5.2), dpi=160)
ax.plot(x, R12.environment_1990s, color=GREEN, lw=2, label="Environment, 1990s words (recycling, cleaner tech/water/air, landfill, acid rain, ozone)")
ax.plot(x, R12.climate_green, color=BLUE, lw=2, label="Climate & green energy, today's words (climate change, renewables, net zero)")
ax.set_ylim(0, 1.35); ax.set_ylabel("% of NYT articles, 12-month average")
ax.set_title("Two environment fashions, two vocabularies (New York Times, 1980–2026)", loc="left", fontsize=13, fontweight="bold", color=INK)
ax.legend(loc="upper left", fontsize=8.5, frameon=False)
fig.text(0.01, 0.01, "Source: NYT Archive API, headlines + abstracts. The 1990s word list was added on 28 Oct 2026 after looking at the climate series; "
         "description only, not tested on returns.", fontsize=7.5, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(os.path.join(FIG, "fig2_environment_two_waves.png")); plt.close(fig)

# Figure 3: TH-1 by theme, mean 24-month excess after HOT months (reported, not gated)
bt = S["by_theme"]
b = pd.Series({NAMES[k]: v["hot_x24"] for k, v in bt.items() if v["hot_x24"] is not None and v["hot_months_with_24m"] >= 5}).sort_values()
n = {NAMES[k]: v["hot_months_with_24m"] for k, v in bt.items()}
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=160)
ax.barh(b.index, b.values * 100, color=[ORANGE if v < 0 else BLUE for v in b.values])
for i, (k, v) in enumerate(b.items()):
    ax.text(v * 100 + (1.5 if v >= 0 else -1.5), i, f"{v * 100:+.0f}%  (n={n[k]})", va="center", ha="left" if v >= 0 else "right", fontsize=8.5, color=INK)
ax.axvline(0, color=INK2, lw=.8); ax.set_xlim(-97, 45); ax.grid(axis="y", visible=False)
ax.set_xlabel("Return over the next 24 months minus the developed-market index, % (cumulative)")
ax.set_title("After a HOT month: what the theme's ETFs did next (2005–2024)", loc="left", fontsize=13, fontweight="bold", color=INK)
H1 = S["H1_hot_24m_excess"]
fig.text(0.01, 0.01, f"Mean over HOT months; n = HOT months with 24 months of returns. Themes with at least 5 HOT months (dotcom 1, biotech 0 not shown). "
         f"Pre-registered H1: mean {H1['mean'] * 100:+.1f}%, p {H1['p_one_sided']:.2f}, fail.", fontsize=7.5, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(os.path.join(FIG, "fig3_th1_by_theme.png")); plt.close(fig)

# Posters: four fashions on one runway (12-month attention, each scaled to its own peak)
NO, REL = os.environ.get("A62_NO", "13"), os.environ.get("A62_RELEASE", "IN CINEMAS 29 DECEMBER 2026")
LOOKS = [("environment_1990s", "ENVIRONMENT", "#1baf7a"), ("dotcom_internet", "DOTCOM", "#f5b301"), ("crypto_blockchain", "CRYPTO", "#eb6834")]
CR = ("FEATURING  18 THEMES, 4.5 MILLION NEWSPAPER ARTICLES (NYT 1980–2026, GUARDIAN 1999–2026)\n"
      "AND 36 THEME ETFs, 2002–2026")


def runway(ax, acc, final):
    for k, lab, c in LOOKS:
        s = R12[k] / R12[k].max(); t = s.idxmax()
        ax.plot(x, s.values, color=c, lw=3)
        ax.text(t.to_timestamp(), 1.04, lab, color=c, fontproperties=BOLD, fontsize=15, ha="center")
    s = R12["ai_robotics"] / R12["ai_robotics"].max()
    ax.plot(x, s.values, color=acc, lw=4.5)
    ax.text(x[-1], 1.0, final, color=PINK, fontproperties=BOLD, fontsize=22 if "?" in final else 15, va="center", ha="left")
    ax.text(x[0], -0.12, "Share of New York Times articles, each fashion scaled to its own peak", color=DIM, fontsize=13)
    ax.set_xlim(x[0], x[-1] + pd.Timedelta(days=1100)); ax.set_ylim(-0.17, 1.15)
    ax.set_yticks([]); ax.grid(False); ax.tick_params(labelsize=13)


poster(os.path.join(FIG, "hero_the_devil_wears_prada.png"), NO, "THE DEVIL\nWEARS PRADA", "The cycles are real. No reliable link to returns.",
       lambda ax, acc: runway(ax, acc, "  AI\n  peak\n  now"), CR, "RATED  0 OF 2  ·  THE CYCLES ARE REAL, NO RELIABLE LINK TO RETURNS", REL,
       accent="#e34948", title_size=74)
poster(os.path.join(FIG, "hero_the_devil_wears_prada_teaser.png"), NO, "THE DEVIL\nWEARS PRADA", "Every season has its theme. Which one is next out?",
       lambda ax, acc: runway(ax, acc, "  AI ?"), CR, "RATED  TWO PRE-REGISTERED TESTS  ·  THE VERDICT IS IN THE ARTICLE", REL,
       accent="#e34948", title_size=74)
print("figures written")

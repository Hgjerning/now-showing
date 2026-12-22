# -*- coding: utf-8 -*-
"""A11 figures + hero card (song) + teaser poster.
23 Oct 2026 stress test: figures lead with the corrected list (the record), registered list dashed; band colour = blue in
every figure and on the posters; costs labelled per side."""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_shared", "lib10"))
from common import AQUA, BLUE, GREY, INK, INK2, mpl_style  # noqa: E402
from poster import BOLD, DIM, poster  # noqa: E402
from poster import INK as PINK  # noqa: E402
try:
    from stats import sharpe  # noqa: E402
except ImportError:  # scipy missing on this machine: same definition as lib10/stats.sharpe
    def sharpe(x, per=12):
        x = pd.Series(x).dropna(); return float(x.mean() / x.std(ddof=1) * np.sqrt(per))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FIG = os.path.join(ROOT, "figures")
RES, RP = os.path.join(ROOT, "results"), os.path.join(ROOT, "results_pit")
os.makedirs(FIG, exist_ok=True); mpl_style(plt)
S = json.load(open(os.path.join(RES, "summary.json"))); PS = json.load(open(os.path.join(RP, "summary.json")))
T = pd.read_csv(os.path.join(RES, "rules_table.csv"), index_col=0); TP = pd.read_csv(os.path.join(RP, "rules_table.csv"), index_col=0)
St = {k: pd.read_csv(os.path.join(RES, f"strategy_{k}.csv"), index_col=0) for k in "MBQ"}
SP = {k: pd.read_csv(os.path.join(RP, f"strategy_{k}.csv"), index_col=0) for k in "MBQ"}
lab = {"M": "monthly rebalance", "B": "buffer band (buy top 10%, sell below top 30%)", "Q": "quarterly rebalance"}
col = {"M": GREY, "B": BLUE, "Q": AQUA}

cs = np.arange(0, 101, 5)
curve = pd.DataFrame({k: [sharpe(d.gross - c / 1e4 * d.turnover) for c in cs] for k, d in St.items()}, index=cs)
curve.to_csv(os.path.join(RES, "sharpe_vs_cost.csv"))
cp = pd.DataFrame({k: [sharpe(d.gross - c / 1e4 * d.turnover) for c in cs] for k, d in SP.items()}, index=cs)
cp.to_csv(os.path.join(RP, "sharpe_vs_cost.csv"))
fig, ax = plt.subplots(figsize=(10, 4.6), dpi=200)
for k in "MBQ":
    ax.plot(cs, cp[k], color=col[k], lw=2.6 if k == "B" else 1.8, label=lab[k] + " (corrected list)")
    ax.plot(cs, curve[k], color=col[k], lw=1.0, ls="--", alpha=0.6)
ax.plot([], [], color=INK2, lw=1.0, ls="--", label="dashed: registered list")
ax.axvline(25, color=INK2, lw=0.8, ls=":"); ax.text(26, max(cp.values.max(), curve.values.max()), "pre-registered cost, 25 bp per side", fontsize=9.5, color=INK2, va="top")
ax.set_xlabel("Trading cost per unit traded, per side, basis points"); ax.set_ylabel("Net Sharpe ratio"); ax.legend(frameon=False, loc="lower left", fontsize=9)
ax.set_title("The band's estimated edge grows with cost", loc="left", fontsize=13, fontweight="bold", color=INK)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig1_sharpe_vs_cost.png")); plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 4.0), dpi=200)
ax.barh([2, 1, 0], [TP.loc[k, "turnover_ann"] * 100 for k in "MBQ"], color=[col[k] for k in "MBQ"], height=0.55)
for y, k in zip([2, 1, 0], "MBQ"):
    ax.text(TP.loc[k, "turnover_ann"] * 100 + 8, y, f"{TP.loc[k, 'turnover_ann'] * 100:.0f}% a year  ·  {TP.loc[k, 'avg_names']:.0f} names  ·  gross Sharpe {TP.loc[k, 'sharpe_gross']:.2f}", va="center", fontsize=10.5)
ax.set_yticks([2, 1, 0]); ax.set_yticklabels(["monthly", "buffer band", "quarterly"]); ax.set_xlim(0, 1150)
ax.set_xlabel("Turnover: Σ|weight change| per year (buys and sells), %, corrected list")
ax.set_title("Half the trading, more names, a slightly higher gross Sharpe", loc="left", fontsize=13, fontweight="bold", color=INK)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig2_turnover.png")); plt.close(fig)


def draw(ax, acc):
    ks = ["M", "B"]; to = [TP.loc[k, "turnover_ann"] * 100 for k in ks]; sr = [TP.loc[k, "sharpe_net_25"] for k in ks]
    ax.bar([0, 1], to, color=[DIM, acc], width=0.55)
    for i in range(2):
        ax.text(i, to[i] + 25, f"{to[i]:.0f}%", ha="center", color=PINK, fontproperties=BOLD, fontsize=44)
        ax.text(i, to[i] / 2, f"net Sharpe\n{sr[i]:.2f}", ha="center", va="center", color="#150f1c", fontproperties=BOLD, fontsize=22)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["TRADE EVERY MONTH", "BUFFER BAND"], fontsize=16)
    ax.grid(False); ax.set_yticks([]); ax.set_ylim(0, max(to) * 1.3); ax.set_xlim(-0.6, 1.6)
    ax.text(1.55, max(to) * 1.22, "yearly turnover, actual index members", color=DIM, fontsize=14, ha="right")


p1 = PS["A11-1"]
poster(os.path.join(FIG, "hero_money_for_nothing.png"), 11, "MONEY FOR\nNOTHING", "Half the trades, a smaller bill, nothing proven", draw,
       f"FEATURING  A 50-STOCK MOMENTUM BOOK  ·  25 BP PER SIDE\n{len(SP['M'])} MONTHS  ·  ACTUAL S&P 500 MEMBERS  ·  2013-2026",
       f"RATED  0 OF 2  ·  +{p1['diff']:.2f} SHARPE  ·  p {p1['p']:.3f} vs 0.025", "ON REPEAT FROM 22 DECEMBER 2026", accent=BLUE, kind="song", title_size=70)


# 23 Oct 2026 (click teaser): a teaser poster that asks instead of answering -- turnover only, no Sharpe, no verdict.
def draw_teaser(ax, acc):
    ks = ["M", "B"]; to = [TP.loc[k, "turnover_ann"] * 100 for k in ks]
    ax.bar([0, 1], to, color=[DIM, acc], width=0.55)
    for i in range(2):
        ax.text(i, to[i] + 25, f"{to[i]:.0f}%", ha="center", color=PINK, fontproperties=BOLD, fontsize=44)
    ax.text(1, to[1] / 2, "WORTH\nIT?", ha="center", va="center", color="#150f1c", fontproperties=BOLD, fontsize=26)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["TRADE EVERY MONTH", "BUFFER BAND"], fontsize=16)
    ax.grid(False); ax.set_yticks([]); ax.set_ylim(0, max(to) * 1.3); ax.set_xlim(-0.6, 1.6)
    ax.text(1.55, max(to) * 1.22, "yearly turnover (at first sight)", color=DIM, fontsize=14, ha="right")


poster(os.path.join(FIG, "hero_money_for_nothing_teaser.png"), 11, "MONEY FOR\nNOTHING", "Half the trades. Does it pay?", draw_teaser,
       f"FEATURING  A 50-STOCK MOMENTUM BOOK  ·  25 BP PER SIDE\n{len(SP['M'])} MONTHS  ·  ACTUAL S&P 500 MEMBERS  ·  2013-2026",
       "RATED  TWO PRE-REGISTERED TESTS  ·  THE VERDICT IS IN THE ARTICLE", "ON REPEAT FROM 22 DECEMBER 2026", accent=BLUE, kind="song", title_size=70)
print(cp.round(3).iloc[[0, 2, 5, 10, 20]])

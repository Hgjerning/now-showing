# -*- coding: utf-8 -*-
"""A10 figures + hero card (film)."""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_shared", "lib10"))
from common import BLUE, GREY, INK, INK2, ORANGE, RED, mpl_style  # noqa: E402
from poster import BOLD, DIM, poster  # noqa: E402
from poster import INK as PINK  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RES, FIG = os.path.join(ROOT, "results"), os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True); mpl_style(plt)
S = json.load(open(os.path.join(RES, "summary.json"))); R = S["reported"]
T = pd.read_csv(os.path.join(RES, "rules_is_oos.csv"), index_col=0)
best = S["best_rule"]

# autocorrelation check (reported): lag-1 daily autocorrelation, in-sample vs out-of-sample
px = pd.read_csv(os.path.join(ROOT, "data", "GSPC_daily_close.csv"), index_col=0, parse_dates=True)["close"].sort_index()
r = px[~px.index.duplicated()].pct_change()
ac = {"is": float(r.loc["1929":"1986"].autocorr()), "oos": float(r.loc["1987":"2026"].autocorr())}
json.dump(ac, open(os.path.join(RES, "autocorr.json"), "w"), indent=2)

fig, ax = plt.subplots(figsize=(10, 4.8), dpi=200)
ax.scatter(T.diff_is, T.diff_oos, s=9, color=GREY, alpha=0.6, lw=0)
ax.scatter([T.loc[best, "diff_is"]], [T.loc[best, "diff_oos"]], s=90, color=RED, zorder=3)
ax.annotate(f"in-sample winner:\n{best}", (T.loc[best, "diff_is"], T.loc[best, "diff_oos"]), xytext=(-150, -45), textcoords="offset points", fontsize=9.5, arrowprops=dict(arrowstyle="-", color=INK2))
ax.axhline(0, color=INK2, lw=0.8); ax.axvline(0, color=INK2, lw=0.8)
ax.set_xlabel("Sharpe gain over buy and hold, 1929-1986 (in-sample)"); ax.set_ylabel("Sharpe gain, 1987-2026 (out of sample)")
ax.set_title(f"1,000 rules: the better they looked before 1987, the worse they did after (rank corr. {R['spearman_is_oos']:+.2f})", loc="left", fontsize=12, fontweight="bold", color=INK)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig1_is_vs_oos.png")); plt.close(fig)

G = pd.read_csv(os.path.join(RES, "best_vs_bh_growth.csv"), index_col=0); G.index = pd.PeriodIndex(G.index, freq="M").to_timestamp()
# 23 Oct 2026 stress test: the full-period chart hides that after 1987 the winner trails; right panel rebased to 1 at end-1986
O = G.loc["1987-01-01":] / G.loc[:"1986-12-31"].iloc[-1]
fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=200, gridspec_kw={"width_ratios": [1.5, 1]})
ax.plot(G.index, G.bh, color=GREY, lw=1.8, label="buy and hold"); ax.plot(G.index, G.best, color=BLUE, lw=2.2, label=f"in-sample winner ({best})")
ax.axvspan(pd.Timestamp("1987-01-01"), G.index[-1], color=ORANGE, alpha=0.08, lw=0); ax.text(pd.Timestamp("1989-01-01"), 0.35, "out of sample", color=ORANGE, fontsize=10)
ax.set_yscale("log"); ax.legend(frameon=False, loc="upper left", fontsize=9); ax.set_ylabel("Growth of $1 (log; price only, no costs, cash 0)")
ax.set_title("1929-2026", loc="left", fontsize=11, color=INK2)
ax2.plot(O.index, O.bh, color=GREY, lw=1.8); ax2.plot(O.index, O.best, color=BLUE, lw=2.2); ax2.set_yscale("log")
ax2.text(O.index[-1], O.bh.iloc[-1], f" {O.bh.iloc[-1]:.1f}x", color=INK2, va="center", fontsize=10); ax2.text(O.index[-1], O.best.iloc[-1], f" {O.best.iloc[-1]:.1f}x", color=BLUE, va="center", fontsize=10)
ax2.set_title("From 1987, rebased to 1", loc="left", fontsize=11, color=INK2); ax2.set_xlim(O.index[0], O.index[-1] + pd.Timedelta(days=2600))
fig.suptitle(f"After 1987 the winner grew {O.best.iloc[-1]:.1f}x, buy and hold {O.bh.iloc[-1]:.1f}x (price only, cash 0, no costs)", x=0.01, ha="left", fontsize=12.5, fontweight="bold", color=INK)
fig.tight_layout(rect=(0, 0, 1, 0.93)); fig.savefig(os.path.join(FIG, "fig2_best_rule_growth.png")); plt.close(fig)
# published copy without the index path (Yahoo data are not redistributed)
G[["best"]].to_csv(os.path.join(RES, "best_rule_growth.csv"))


def draw(ax, acc):
    ax.scatter(T.diff_is, T.diff_oos, s=14, color=acc, alpha=0.45, lw=0)
    ax.scatter([T.loc[best, "diff_is"]], [T.loc[best, "diff_oos"]], s=420, color="#f5b301", zorder=3, edgecolor=PINK, lw=2)
    ax.axhline(0, color=DIM, lw=1.2); ax.axvline(0, color=DIM, lw=1.2); ax.grid(False)
    ax.text(T.loc[best, "diff_is"] - 0.04, T.loc[best, "diff_oos"], "THE WINNER", ha="right", va="center", color="#f5b301", fontproperties=BOLD, fontsize=18)
    ax.set_xlabel("in the dream (1929-1986)", color=DIM, fontsize=15); ax.set_ylabel("awake (1987-2026)", color=DIM, fontsize=15)
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(T.diff_is.min(), T.diff_oos.max() * 0.95, "1,000 trading rules:\nSharpe gain over buy and hold", color=DIM, fontsize=13, va="top")


poster(os.path.join(FIG, "hero_inception.png"), 10, "INCEPTION", "A strategy inside a strategy inside a backtest", draw,
       f"STARRING  1,000 TRADING RULES  ·  THE S&P 90 AND S&P 500, 1929-2026\nWITH WHITE'S REALITY CHECK AS THE TOTEM",
       "RATED  2 OF 4  ·  IN-SAMPLE PASS GONE AT 0.1% A TRADE  ·  RANK 540 AFTER", "IN CINEMAS 15 DECEMBER 2026", accent="#8f7cf0", title_size=86)
print(ac)


# 23 Oct 2026 (click teaser, as A04-A09): a teaser poster that asks; no p-values, no verdict
def draw_teaser(ax, acc):
    ax.scatter(T.diff_is, np.zeros(len(T)) + np.random.default_rng(1).normal(0, 0.06, len(T)), s=14, color=acc, alpha=0.45, lw=0)
    ax.scatter([T.loc[best, "diff_is"]], [0], s=420, color="#f5b301", zorder=3, edgecolor=PINK, lw=2)
    ax.text(T.loc[best, "diff_is"] - 0.04, 0.0, "THE WINNER", ha="right", va="center", color="#f5b301", fontproperties=BOLD, fontsize=18)
    ax.axvline(0, color=DIM, lw=1.2); ax.grid(False); ax.set_yticks([]); ax.set_ylim(-0.6, 0.6)
    ax.set_xlabel("Sharpe gain over buy and hold, 1929-1986 (at first sight)", color=DIM, fontsize=14); ax.set_xticks([])
    ax.text((T.diff_is.min() + T.diff_is.max()) / 2, 0.42, "AND AFTER 1987?", ha="center", color=PINK, fontproperties=BOLD, fontsize=24)


poster(os.path.join(FIG, "hero_inception_teaser.png"), 10, "INCEPTION", "1,000 trading rules. One winner. 58 years of dreams.", draw_teaser,
       "STARRING  1,000 TRADING RULES  ·  THE S&P 90 AND S&P 500, 1929-2026\nWITH WHITE'S REALITY CHECK AS THE TOTEM",
       "RATED  FOUR PRE-REGISTERED TESTS  ·  THE VERDICT IS IN THE ARTICLE", "IN CINEMAS 15 DECEMBER 2026", accent="#8f7cf0", title_size=86)
print("teaser poster written")

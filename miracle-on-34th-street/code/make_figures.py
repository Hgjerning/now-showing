# -*- coding: utf-8 -*-
"""A09 figures + hero card."""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES, FIG = os.path.join(ROOT, "results"), os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
SURF, INK, INK2, MUTED, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#8a8984", "#e6e5e0"
BLUE, RED, GREY, AQUA = "#2a78d6", "#e34948", "#8a8984", "#1baf7a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": GRID, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.facecolor": SURF, "figure.facecolor": SURF,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 1, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.spines.left": False, "axes.axisbelow": True})
S = json.load(open(os.path.join(RES, "summary.json"))); R = S["reported"]
pf = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:.1f}%")

# decade excess for Santa (reported, descriptive)
ev = pd.read_csv(os.path.join(RES, "A09-1_events.csv"), index_col=0)["ret"]
pre = None
plc_mean = S["A09-1"]["placebo_mean"]
dec = ev.groupby((ev.index // 10) * 10).agg(["mean", "count"])
dec["excess"] = dec["mean"] - plc_mean
dec.to_csv(os.path.join(RES, "santa_by_decade.csv"))

# ---------- fig1 placebo histogram
plc = np.load(os.path.join(RES, "santa_placebo.npy")) * 100
a = S["A09-1"]
fig, ax = plt.subplots(figsize=(10, 4.6), dpi=200)
ax.hist(plc, bins=60, color=GREY, edgecolor=SURF, linewidth=0.8)
ax.axvline(a["mean"] * 100, color=RED, lw=2.5)
ax.text(a["mean"] * 100 + 0.02, ax.get_ylim()[1] * 0.85, f"the Santa window\n{a['mean'] * 100:+.2f}%\np = {a['p']:.3f}", fontsize=10.5, color=INK)
ax.xaxis.set_major_formatter(pf)
ax.set_xlabel(f"Mean 7-day S&P 500 return over {a['n']} randomly placed windows (10,000 draws)")
ax.set_title("The Santa window against 10,000 sets of 54 random seven-session windows (1972-2025)", loc="left", fontsize=12.5, fontweight="bold", color=INK)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig1_santa_vs_placebo.png")); plt.close(fig)

# ---------- fig2 publication decay: three effects, before vs after
eff = [("Santa Claus rally", R["santa_pre"]["excess"], S["A09-1"]["excess"]),
       ("Turn of the month", R["tom_pre"]["excess"], S["A09-2"]["excess"]),
       ("FOMC day", R["fomc_insample"]["excess"], S["A09-3"]["excess"])]
fig, ax = plt.subplots(figsize=(10, 4.6), dpi=200)
x = np.arange(len(eff)); w = 0.36
ax.bar(x - w / 2, [e[1] * 100 for e in eff], w, color=GREY, label="before publication")
ax.bar(x + w / 2, [e[2] * 100 for e in eff], w, color=BLUE, label="after publication (the trials)")
for i, (n, b, af) in enumerate(eff):
    ax.text(i - w / 2, b * 100 + 0.03, f"{b * 100:+.2f}", ha="center", fontsize=10)
    ax.text(i + w / 2, af * 100 + 0.03, f"{af * 100:+.2f}", ha="center", fontsize=10)
    ax.text(i, max(b, af) * 100 + 0.28, f"decay {1 - af / b:.0%}", ha="center", fontsize=11, fontweight="bold", color=INK)
ax.set_xticks(x); ax.set_xticklabels([e[0] for e in eff]); ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:.1f}"))
ax.set_ylabel("Excess over placebo, % points per window"); ax.legend(frameon=False)
ax.set_ylim(0, max(e[1] for e in eff) * 100 + 0.6)
ax.set_title("After publication, every calendar effect shrank", loc="left", fontsize=13, fontweight="bold", color=INK)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig2_publication_decay.png")); plt.close(fig)

# ---------- fig3 Santa average path
path = pd.read_csv(os.path.join(RES, "santa_path.csv"), index_col=0)["cum"] * 100
# 23 Oct 2026 (stress test): placebo band = 5th-95th percentile of the mean path over 54 random start days, same base (close before day 0)
_px = pd.read_csv(os.path.join(ROOT, "data", "GSPC_daily_close.csv"), index_col=0, parse_dates=True)["close"].sort_index().dropna()
_P = _px[~_px.index.duplicated()].to_numpy(float); _rng = np.random.default_rng(42); _rel = np.arange(-11, 12)
_st = _rng.choice(np.arange(12, len(_P) - 12), size=(2000, a["n"]))
_band = np.stack([(_P[_st + k] / _P[_st - 1] - 1).mean(axis=1) for k in _rel], axis=1) * 100
_lo, _hi = np.percentile(_band, 5, axis=0), np.percentile(_band, 95, axis=0)
fig, ax = plt.subplots(figsize=(10, 4.2), dpi=200)
ax.fill_between(_rel, _lo, _hi, color=GREY, alpha=0.22, lw=0, label="90% band of 54 random start days")
ax.axvspan(-0.5, 6.5, color=RED, alpha=0.08, lw=0); ax.text(3, path.max() * 1.05, "the Santa window (7 sessions)", ha="center", fontsize=10, color=INK2)
ax.plot(path.index, path.values, color=RED, lw=2.4, marker="o", ms=4, label="average Santa path")
ax.legend(frameon=False, loc="upper left", fontsize=9)
ax.axhline(0, color=INK2, lw=0.8); ax.yaxis.set_major_formatter(pf)
ax.set_xticks([-10, -5, 0, 6, 10]); ax.set_xticklabels(["-10 sessions", "-5", "0: 5th-last Dec session", "+6: 2nd Jan session", "+10"], fontsize=9.5)
ax.set_title("The average December-January path, 1972-2025", loc="left", fontsize=13, fontweight="bold", color=INK)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig3_santa_path.png")); plt.close(fig)

# ---------- hero
sys.path.insert(0, os.path.join(ROOT, "..", "_shared", "lib10"))
from poster import poster, DIM, INK as PINK, BOLD, GOLD  # noqa: E402
def draw(ax, acc):
    d = dec[dec.index >= 1970]
    xs = np.arange(len(d))
    ax.bar(xs, d.excess * 100, width=0.62, color=acc)
    for i, v in enumerate(d.excess * 100):
        ax.text(i, v + (0.08 if v >= 0 else -0.08), f"{v:+.1f}", ha="center", va="bottom" if v >= 0 else "top", color=PINK, fontproperties=BOLD, fontsize=20)
    ax.axhline(0, color=DIM, lw=1.5)
    ax.set_xticks(xs); ax.set_xticklabels([f"{int(y)}s" for y in d.index], fontsize=15)
    ax.set_yticks([]); ax.set_ylim(min(0, (d.excess * 100).min()) - 0.5, (d.excess * 100).max() + 0.8)
    ax.text(len(d) - 0.6, (d.excess * 100).max() + 0.55, "Santa's excess over random seven-session windows, % pts", color=DIM, fontsize=13, ha="right")
poster(os.path.join(FIG, "hero_miracle_34th_street.png"), 9, "MIRACLE ON\n34TH STREET", "Does Santa Claus visit Wall Street?", draw,
       f"STARRING  {a['n']} CHRISTMASES  ·  10,000 DRAWS OF {a['n']} RANDOM WINDOWS\nWITH THE TURN OF THE MONTH AND THE FED AS THEMSELVES",
       f"RATED  1 OF 3  ·  SANTA p = {a['p']:.3f}  ·  NOT PROGRAMME-WIDE (q 0.12)", "IN CINEMAS 8 DECEMBER 2026", accent="#e34948", title_size=70)

# 23 Oct 2026 (click teaser, as A04-A08): a teaser poster that asks. The first-sight numbers only; no p, no verdict.
def draw_teaser(ax, acc):
    vals = [a["mean"] * 100, a["placebo_mean"] * 100]
    ax.bar([0, 1], vals, width=0.55, color=[acc, DIM])
    for i, v in enumerate(vals):
        ax.text(i, v + 0.05, f"{v:+.2f}%", ha="center", va="bottom", color=PINK, fontproperties=BOLD, fontsize=30)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["THE SANTA WINDOW", "A RANDOM SEVEN-DAY STRETCH"], fontsize=14); ax.set_yticks([]); ax.grid(False)
    ax.set_ylim(0, vals[0] * 1.75); ax.text(0.5, vals[0] * 1.5, "SANTA, OR JUST\nA GOOD WEEK?", ha="center", va="center", color=PINK, fontproperties=BOLD, fontsize=26)
    ax.text(0.5, -0.12 * vals[0], f"S&P 500, average over {a['n']} Christmases since 1972 (at first sight)", ha="center", color=DIM, fontsize=12, transform=ax.transData)
poster(os.path.join(FIG, "hero_miracle_34th_street_teaser.png"), 9, "MIRACLE ON\n34TH STREET", "Does Santa Claus visit Wall Street?", draw_teaser,
       f"STARRING  {a['n']} CHRISTMASES  ·  10,000 DRAWS OF {a['n']} RANDOM WINDOWS\nWITH THE TURN OF THE MONTH AND THE FED AS THEMSELVES",
       "RATED  THREE PRE-REGISTERED TESTS  ·  THE VERDICT IS IN THE ARTICLE", "IN CINEMAS 8 DECEMBER 2026", accent="#e34948", title_size=70)
print(dec)

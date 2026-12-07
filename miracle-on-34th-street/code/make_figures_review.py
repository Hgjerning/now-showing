# -*- coding: utf-8 -*-
"""A09 figure added 7 Oct 2026 after external review: where the anomaly died. Reads ../results/decay_ci.json."""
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
C = json.load(open(os.path.join(RES, "decay_ci.json")))
eff = [("Santa Claus rally", BLUE), ("Turn of the month", AQUA), ("Pre-FOMC day", RED)]
fig, ax = plt.subplots(figsize=(10, 6.0), dpi=200)
xs = [0, 1, 2, 3]; labs = ["Before\npublication", "After:\nfirst half", "After:\nsecond half", "After:\nlast ten years*"]
for name, col in eff:
    c = C[name]; base = c["excess_pre"]
    ys = [100, c["excess_post_h1"] / base * 100, c["excess_post_h2"] / base * 100, c["excess_recent"] / base * 100]
    ax.plot(xs, ys, "-o", color=col, lw=2.4, ms=7, zorder=3)
    lo, hi = c["decay_ci"]
    ax.annotate(f"{name}\ndecay {c['decay'] * 100:.0f}% [{lo * 100:.0f}% to {hi * 100:.0f}%]", (3, ys[-1]), xytext=(12, 0), textcoords="offset points",
                va="center", fontsize=9.5, color=col, fontweight="bold")
ax.axhline(0, color=INK2, lw=0.8); ax.axhline(42, color=GREY, lw=1, ls="--")
ax.text(2.12, 44.5, "McLean & Pontiff: 58% average decay leaves 42", fontsize=9, color=INK2)
ax.set_xticks(xs); ax.set_xticklabels(labs); ax.set_xlim(-0.2, 4.6)
ax.set_ylabel("Excess over random windows, before publication = 100")
fig.suptitle("Where the anomalies faded", x=0.06, ha="left", fontsize=19, fontweight="bold", color=INK, y=0.975)
ax.set_title(f"All three shrank after publication; Santa still passes its own test. Average decay {C['average_decay'] * 100:.0f}% "
             f"[95% interval {C['average_decay_ci'][0] * 100:.0f}% to {C['average_decay_ci'][1] * 100:.0f}%].", loc="left", fontsize=10.5, color=INK2, pad=8)
fig.text(0.06, 0.012, "S&P 500. Decay = 1 - excess after / excess before, whole post-publication sample; [ ] bootstrap 95% interval, 10,000 draws.\n"
         "*Santa 2016-25, turn of the month 2016-26, FOMC 2018-23 (the same as its second half). Henrik Gjerning", fontsize=8, color=MUTED)
fig.tight_layout(rect=(0, 0.05, 1, 1)); fig.subplots_adjust(top=0.85)
fig.savefig(os.path.join(FIG, "fig4_where_the_anomaly_died.png")); plt.close(fig)

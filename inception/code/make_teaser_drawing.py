# -*- coding: utf-8 -*-
"""A10 teaser drawing (23 Oct 2026, click teaser): a spinning top whose three layers hold the teaser's three questions.
Original drawing, no third-party artwork. Writes figures/teaser_top.png."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Polygon

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, INK2, ACC, GOLD, BG = "#0b0b0b", "#52514e", "#2a78d6", "#c9a227", "#fcfcfb"
LAYER = ["#e8e2f7", "#d6ccf2", "#c3b5ec"]
fig, ax = plt.subplots(figsize=(4.2, 5.0), dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.set_xlim(0, 10); ax.set_ylim(0, 12); ax.axis("off")
ax.text(5, 11.3, "LUCK OR LEGEND?", ha="center", va="center", fontsize=14, fontweight="bold", color=INK)
ax.plot([5, 5], [9.9, 10.7], color=INK, lw=3)                                   # spindle
bands = [(9.9, 8.1, 4.3, "1", "just\nlucky?"), (8.1, 6.2, 3.3, "2", "after\n1987?"), (6.2, 4.3, 2.2, "3", "old\nindex?")]
for (top, bot, half, n, lab), col in zip(bands, LAYER):
    nxt = half * (bot - 2.2) / (top - 2.2) if top > 2.2 else 0
    ax.add_patch(Polygon([(5 - half, top), (5 + half, top), (5 + nxt, bot), (5 - nxt, bot)], closed=True, fc=col, ec=INK, lw=1.6))
    ax.add_patch(Circle((5 - half * 0.62, (top + bot) / 2), 0.33, fc=GOLD, ec=INK, lw=1.1))
    ax.text(5 - half * 0.62, (top + bot) / 2, n, ha="center", va="center", fontsize=9, fontweight="bold", color=INK)
    ax.text(5 + half * 0.15, (top + bot) / 2, lab, ha="center", va="center", fontsize=8.4, color=ACC, fontweight="bold", linespacing=1.05)
ax.add_patch(Ellipse((5, 9.9), 8.6, 0.7, fc=LAYER[0], ec=INK, lw=1.6))
ax.add_patch(Polygon([(5 - 1.32, 4.3), (5 + 1.32, 4.3), (5, 2.2)], closed=True, fc="#b0a0e6", ec=INK, lw=1.6))   # tip
ax.add_patch(Ellipse((5, 2.0), 3.6, 0.45, fc="none", ec=INK2, lw=0.9, ls=(0, (3, 3))))                          # spin trail
for dx in (-2.6, 2.6):
    ax.plot([5 + dx, 5 + dx * 1.25], [7.0, 7.6], color=INK2, lw=1.0)
ax.text(5, 0.7, "Is it still spinning? The answers are in the article", ha="center", va="center", fontsize=8, color=INK2)
fig.savefig(os.path.join(ROOT, "figures", "teaser_top.png"), facecolor=BG, bbox_inches="tight", pad_inches=0.05)
print("wrote figures/teaser_top.png")

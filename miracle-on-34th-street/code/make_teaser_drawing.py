# -*- coding: utf-8 -*-
"""A09 teaser drawing (23 Oct 2026, click teaser): a sleigh carrying three numbered presents, one per teaser question.
Original drawing, no third-party artwork. Writes figures/teaser_sleigh.png."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, INK2, ACC, GOLD, RED, GREEN, BG = "#0b0b0b", "#52514e", "#2a78d6", "#c9a227", "#b3261e", "#1f7a4d", "#fcfcfb"
fig, ax = plt.subplots(figsize=(4.2, 5.0), dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.set_xlim(0, 10); ax.set_ylim(0, 12); ax.axis("off")
ax.text(5.0, 11.4, "SANTA'S SLEIGH", ha="center", va="center", fontsize=14, fontweight="bold", color=INK, family="DejaVu Sans")
rng = np.random.default_rng(7)
for x, y in zip(rng.uniform(0.3, 9.7, 26), rng.uniform(8.6, 10.8, 26)):
    ax.plot(x, y, marker="*", ms=3.5, color="#c9b79c")
# three presents stacked on the sleigh
boxes = [(1.4, 4.6, 2.3, 2.1, RED, "1", "Santa or a\ngood week?"), (3.95, 4.6, 2.3, 2.9, GREEN, "2", "getting\ntired?"), (6.5, 4.6, 2.2, 2.4, ACC, "3", "his\nsiblings?")]
for x, y, w, h, col, n, lab in boxes:
    ax.add_patch(Rectangle((x, y), w, h, fc=col, ec=INK, lw=1.6))
    ax.add_patch(Rectangle((x + w / 2 - 0.12, y), 0.24, h, fc=GOLD, ec="none"))
    ax.add_patch(Rectangle((x, y + h / 2 - 0.12), w, 0.24, fc=GOLD, ec="none"))
    ax.plot([x + w / 2 - 0.5, x + w / 2, x + w / 2 + 0.5], [y + h + 0.45, y + h, y + h + 0.45], color=GOLD, lw=3)
    ax.add_patch(FancyBboxPatch((x + 0.15, y + h + 0.95), w - 0.3, 1.05, boxstyle="round,pad=0.02,rounding_size=0.2", fc="white", ec=INK, lw=1.1))
    ax.text(x + w / 2, y + h + 1.47, f"{n}. {lab}", ha="center", va="center", fontsize=6.6, color=ACC, fontweight="bold", linespacing=1.0)
# sleigh body and runner
ax.add_patch(Polygon([[0.8, 4.6], [9.2, 4.6], [8.7, 2.9], [1.6, 2.9]], closed=True, fc="#7a1f1f", ec=INK, lw=2))
ax.plot([1.2, 8.9], [3.75, 3.75], color=GOLD, lw=1.6)
for x in (2.4, 7.6):
    ax.plot([x, x], [2.9, 2.0], color=INK, lw=2.2)
t = np.linspace(0, np.pi / 2, 30)
ax.plot(np.r_[1.2, 8.8, 8.8 + 0.8 * np.sin(t)], np.r_[2.0, 2.0, 2.0 + 0.8 * (1 - np.cos(t))], color=INK, lw=2.6)
ax.plot([0.3, 9.7], [1.55, 1.55], color="#d9d6cc", lw=6, solid_capstyle="round")
ax.text(5.0, 0.6, "Three presents. Unwrap them in the article", ha="center", va="center", fontsize=8, color=INK2)
fig.savefig(os.path.join(ROOT, "figures", "teaser_sleigh.png"), facecolor=BG, bbox_inches="tight", pad_inches=0.05)
print("wrote figures/teaser_sleigh.png")

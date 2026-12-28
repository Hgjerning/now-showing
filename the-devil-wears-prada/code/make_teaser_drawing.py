# -*- coding: utf-8 -*-
"""A62 teaser drawing: a clothes rail of investment fashions, each tagged with its peak season, and the three questions.
Original drawing, no third-party artwork. Writes figures/teaser_rail.png."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, INK2, GOLD, BG = "#0b0b0b", "#52514e", "#c9a227", "#fcfcfb"
fig, ax = plt.subplots(figsize=(4.4, 5.0), dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.set_xlim(0, 10); ax.set_ylim(0, 12); ax.axis("off")
ax.plot([0.6, 9.4], [9.6, 9.6], color=INK, lw=2.4, solid_capstyle="round")          # the rail
for xx in (0.9, 9.1):
    ax.plot([xx, xx], [9.6, 2.6], color=INK, lw=2.0)
    ax.plot([xx - 0.5, xx + 0.5], [2.6, 2.6], color=INK, lw=2.0)
looks = [("GOLD", "1980", "#e8d48a"), ("GREEN", "1991", "#9fd9b9"), ("DOTCOM", "2000", "#f3c46b"), ("CRYPTO", "2022", "#f2a27f"), ("AI", "2026", "#f08f8e")]
for i, (lab, yr, c) in enumerate(looks):
    cx = 1.9 + i * 1.55
    ax.plot([cx, cx], [9.6, 9.15], color=INK2, lw=1.2)                                 # hook
    ax.add_patch(Polygon([(cx, 9.15), (cx - 0.65, 8.65), (cx + 0.65, 8.65)], closed=True, fc="none", ec=INK2, lw=1.2))
    ax.add_patch(Polygon([(cx - 0.62, 8.65), (cx + 0.62, 8.65), (cx + 0.72, 5.2), (cx - 0.72, 5.2)], closed=True, fc=c, ec=INK, lw=1))
    ax.text(cx, 7.4, lab, ha="center", va="center", fontsize=6.2 if len(lab) > 4 else 7.5, fontweight="bold", color=INK, rotation=90)
    ax.add_patch(FancyBboxPatch((cx - 0.62, 4.45), 1.24, 0.45, boxstyle="round,pad=0.02,rounding_size=0.08", fc="white", ec=INK, lw=0.9))
    ax.text(cx, 4.67, yr if lab != "AI" else "2026 ?", ha="center", va="center", fontsize=6.3, fontweight="bold", color=INK)
labels = [("1", "the 1990s\nfashion?"), ("2", "sell at\nthe peak?"), ("3", "buy\nearly?")]
for i, (nm, lab) in enumerate(labels):
    xx = 1.2 + i * 3.1
    ax.add_patch(Circle((xx, 1.25), 0.32, fc=GOLD, ec=INK, lw=1.1)); ax.text(xx, 1.25, nm, ha="center", va="center", fontsize=8.5, fontweight="bold")
    ax.text(xx + 0.45, 1.25, lab, ha="left", va="center", fontsize=7.2, color=INK2, style="italic")
ax.text(5.0, 11.4, "This season's theme", ha="center", fontsize=12, fontweight="bold", color=INK)
ax.text(5.0, 10.75, "The answers are in the article", ha="center", fontsize=8, color=INK2)
fig.savefig(os.path.join(ROOT, "figures", "teaser_rail.png"), facecolor=BG, bbox_inches="tight", pad_inches=0.05)
print("wrote figures/teaser_rail.png")

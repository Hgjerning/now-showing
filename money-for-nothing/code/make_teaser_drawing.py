# -*- coding: utf-8 -*-
"""A11 teaser drawing (23 Oct 2026, click teaser): a lazy month on a calendar, three days circled, one per question.
Original drawing, no third-party artwork. Writes figures/teaser_calendar.png."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, INK2, ACC, GOLD, BG, RED = "#0b0b0b", "#52514e", "#2a78d6", "#c9a227", "#fcfcfb", "#b3261e"
fig, ax = plt.subplots(figsize=(4.2, 5.0), dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.set_xlim(0, 10); ax.set_ylim(0, 12); ax.axis("off")
# calendar page
ax.add_patch(FancyBboxPatch((0.6, 1.2), 8.8, 9.4, boxstyle="round,pad=0.02,rounding_size=0.4", fc="white", ec=INK, lw=2.0))
ax.add_patch(Rectangle((0.6, 9.0), 8.8, 1.6, fc=RED, ec=INK, lw=2.0))
ax.text(5.0, 9.8, "TRADE LESS?", ha="center", va="center", fontsize=15, fontweight="bold", color="white", family="DejaVu Sans")
for x in (2.2, 7.8):  # rings
    ax.add_patch(Circle((x, 10.6), 0.28, fc=BG, ec=INK, lw=1.6))
# 5 x 7 grid of days
x0, y0, w, h = 1.0, 1.6, 8.0 / 7, 7.0 / 5
for r in range(5):
    for c in range(7):
        ax.add_patch(Rectangle((x0 + c * w, y0 + (4 - r) * h), w, h, fc="none", ec="#d9d7d0", lw=0.8))
        d = r * 7 + c + 1
        if d <= 31:
            ax.text(x0 + c * w + 0.12, y0 + (4 - r) * h + h - 0.22, str(d), fontsize=6.5, color=INK2, va="top")
marks = [((1, 2), "1", "pay?"), ((2, 5), "2", "clean\nlist?"), ((4, 1), "3", "in\nmoney?")]
for (r, c), n, lab in marks:
    cx, cy = x0 + c * w + w / 2, y0 + (4 - r) * h + h / 2 - 0.08
    ax.add_patch(Circle((cx, cy), 0.62, fc="none", ec=ACC, lw=2.2))
    ax.add_patch(Circle((cx + 0.5, cy + 0.5), 0.2, fc=GOLD, ec=INK, lw=1.0))
    ax.text(cx + 0.5, cy + 0.5, n, ha="center", va="center", fontsize=6.5, fontweight="bold", color=INK)
    ax.text(cx, cy - 0.05, lab, ha="center", va="center", fontsize=6.3, color=ACC, fontweight="bold", linespacing=0.95)
ax.text(5.0, 0.55, "Three days that matter. The answers are in the article", ha="center", va="center", fontsize=7.8, color=INK2)
fig.savefig(os.path.join(ROOT, "figures", "teaser_calendar.png"), facecolor=BG, bbox_inches="tight", pad_inches=0.05)
print("wrote figures/teaser_calendar.png")

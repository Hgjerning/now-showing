# A09 Miracle on 34th Street: does Santa Claus visit Wall Street?

Project 10 article series *Now Showing / Now Playing*. Pre-registered (see PREREGISTRATION_*.md, TRIAL_LEDGER.md).

| path | what |
|---|---|
| figures/hero_*.png | the poster card, which is the LinkedIn picture and opens the one-pager |
| linkedin/post.txt, teaser.html, *_teaser.pdf | one-pager |
| article/*.md / .html / .pdf | deep article with tables, figures and references |
| code/ | run_calendar.py → decay_ci.py → robustness_2026-10-23.py → make_figures.py → make_figures_review.py → make_teaser_drawing.py → build_article.py |
| results/ | every number in the article (summary.json and CSVs) |

Shared helpers (`panel.py`, `features.py`, `stats.py`, `common.py`, `poster.py`) are in `Articles/_shared/lib10/`.
Index prices (S&P 500, FTSE 100, MSCI World) are not redistributed: see data/README.md. Results files hold only derived window returns and statistics.

Pipeline run: 25 September 2026.
Publication slot: Tuesday 1 December 2026 (Now Showing No. 9).

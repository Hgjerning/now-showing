# A11 Inception: what happens when you mine 1,000 trading rules?

Project 10 article series *Now Showing / Now Playing*. Pre-registered (see PREREGISTRATION_*.md, TRIAL_LEDGER.md).

| path | what |
|---|---|
| figures/hero_*.png | the poster card, which is the LinkedIn picture and opens the one-pager |
| linkedin/post.txt, teaser.html, *_teaser.pdf | one-pager |
| article/*.md / .html / .pdf | deep article with tables, figures and references |
| code/ | rules.py → run_mining.py → run_a10r.py → make_figures.py → make_teaser_drawing.py → build_article.py |
| results/ | every number in the article (summary.json and CSVs) |

Shared helpers (`panel.py`, `features.py`, `stats.py`, `common.py`, `poster.py`) are in `Articles/_shared/lib10/`.
Raw prices (S&P 500 daily closes, EODHD `GSPC.INDX`) are **not** redistributed; see `data/README.md`. Results files hold only derived statistics.

Pipeline run: 25 September 2026.

The Storm P. drawing in `figures/` (1920) is in the public domain and is not covered by this folder's CC BY licence.
Publication slot: Tuesday 15 December 2026 (Now Showing No. 11).

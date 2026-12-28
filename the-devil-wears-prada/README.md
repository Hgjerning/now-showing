# A13 The Devil Wears Prada: do investment themes go out of fashion?

Project 10 article series *Now Showing / Now Playing*. Pre-registered (see PREREGISTRATION_*.md, TRIAL_LEDGER.md).

| path | what |
|---|---|
| figures/hero_*.png | the poster card, which is the LinkedIn picture and opens the one-pager |
| linkedin/post.txt, teaser.html, *_teaser.pdf | one-pager |
| article/*.md / .html / .pdf | deep article with tables, figures and references |
| code/ | make_figures.py → make_teaser_drawing.py → build_article.py |
| results/ | every number in the article (summary.json and CSVs) |

Shared helpers (`panel.py`, `features.py`, `stats.py`, `common.py`, `poster.py`) are in `Articles/_shared/lib10/`.
Raw Sharadar prices and fundamentals are licensed and are **not** included. Results files hold only derived statistics.

No. 13, Tue 29 Dec 2026. Trial TH-1 (H1, H2), signed and run 27 Oct 2026; code in `Research/themes/` (theme_attention.py, th1_run.py). results/ holds newspaper attention counts (no prices) and the TH-1 summary. Corrected 28 December 2026: the `_corrected` files hold the article's numbers (MJ from January 2018); the original run is kept beside them.

Tests run once: 27 October 2026.

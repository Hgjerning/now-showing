# Re-check of FS01–FS21 on the cleaned European panels — 3 October 2026

**Why.** The UK/EU/SCANDI/DK point-in-time price panels held 275 EODHD-only series that had not passed
`Project2/eodhd_clean.py`. `_data_private/build_pit_v2.py` now applies it (TIFS.L, WTAN.L, SCV-B.ST rejected; NAIT.L, VLX.L
added). FS22–FS24 corrections are recorded in their pre-registrations.

**What was re-run** (same code and rules; old results in `results/_archive_2026-10-03_raw_eodhd/`): FS01 Turtle and fixes,
FS02 Lottery and fixes, FS03–FS12 cross-sectional sorts, FS13 price battery, FS13c Fama-MacBeth, common ground, FS14, FS18,
FS19, FS21; then `code/ledger.py`. Not affected: FS13b and FS20 (US Sharadar), FS15 (ART), FS17 (JKP/ART factors).
`lottery.py` max-5 signal vectorised (identical output, verified on DK).

**Result.** 825 trials, same rows. 291 rows moved by more than 0.01 in t, 20 by more than 0.5. Verdict flips:

| Factsheet | Row | t before → after | Change |
|---|---|---|---|
| FS07 Size | long-only alpha vs EW, UK | 4.07 → 3.88 | loses programme Bonferroni; still BH and factsheet gate |
| FS04 Low volatility | long-only alpha vs EW, EU | 2.63 → 2.78 | **gains** BH |
| FS13 Low skewness | beta-neutral, 6-market average | −2.91 → −2.69 | loses BH and the factsheet gate (negative result) |
| FS13c Momentum 12-1 | multivariate slope, World | 2.79 → 2.76 | loses BH |
| FS01 Turtle | L/S net mean, SCANDI | −3.22 → −2.85 | loses the factsheet gate (negative result) |

BH survivors 93 → 92 (60 positive unchanged); Bonferroni 29 → 28 (programme bar |t| > 4.01).

**Caveat.** Some stored results predated the 2 October panel rebuild and other later input changes, so not every move is due
to today's cleaning — e.g. FS19's US rows moved (12-1 momentum within sectors, US: 1.17 → −0.03) although US data were not
touched by it. The re-run figures are the current ones.

**Not yet done.** The factsheet documents (md/html/pdf) still carry the old numbers; the five rows above need their text
checked before any article quotes them.

**Factsheet rebuild (evening, 3 Oct).** `code/rebuild_2026-10-03.py` ran on Windows: 87 of 88 steps ok; all factsheets carry
the "What changed on 3 October 2026" box; new FS22 factsheet built. `fs19.py` failed on `results/battery_art.pkl` (the ART
battery is not on this PC). Fixed: `fs19.py` part B now computes the point-in-time markets and carries the ART rows (unaffected
by these panels) over from the previous run when that file is absent; FS19 re-run and rebuilt (md/html; PDF via make_pdfs.py).

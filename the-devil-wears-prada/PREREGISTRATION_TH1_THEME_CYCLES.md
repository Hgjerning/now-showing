# Pre-registration TH-1 (SIGNED 27 Oct 2026): do investment themes lose after their attention peak?

Drafted 27 Oct 2026 by Claude (Henrik: "ja tak"). **Signed by Henrik in chat, 27 Oct 2026 ("th-1 signed").** No theme return computed before signature (coverage.csv: dates only).

## 1. Why
Henrik's hypothesis: themes have years where they play out, fade, and may come back, like fashion. The return-free step
(`theme_attention.py` v2, 27 Oct) confirms the attention side: in ~2.6 million NYT and ~0.3 million Guardian articles
1998-2026 the known bubbles show up as single peaks (dotcom 2000, fracking 2011-13, crypto 2021-22, metaverse 2016 and
2022), climate has two waves (2007-09, 2017-24) and is now at about half its peak, defence peaks in 2025-26.
The literature on the return side: Ben-David, Franzoni, Kim & Moussawi (Review of Financial Studies 2023) find
specialised ETFs lose about 30% risk-adjusted over their first five years, because they are launched when the
underlying stocks are already overvalued. TH-1 asks whether high attention, measured in real time, marks the same thing.

## 2. Attention signal (frozen; no look-ahead)
- Monthly theme share per source from `D:\RudeData\text\theme_attention\theme_attention_monthly.csv` (v2 keywords).
- For each theme, source and month-end t: z = (12-month average share up to t minus its expanding mean) / expanding
  standard deviation, both from the start of the archive to t (at least 36 months of history). Theme score = mean of the
  NYT and Guardian z (NYT alone where Guardian has no history).
- HOT at t: score in the top 20% of that theme's own expanding history AND above 1.0.
- RISING at t: not HOT, and the 6-month change in the 12-month average share is positive in both sources (or NYT alone).
- Water and ESG are excluded (too thin, or not a theme with its own stocks).

## 3. Theme returns (frozen ETF list; prices downloaded by `fetch_theme_etfs.py`, not yet looked at)
| Theme | ETFs (US-listed) |
|---|---|
| Dotcom / internet | QQQ, FDN |
| Biotech and genomics | IBB, XBI, ARKG |
| BRIC / emerging markets | EEM, BKF |
| Shale / fracking | XOP, IEO |
| Climate and green energy | ICLN, PBW, TAN |
| Cybersecurity | HACK, CIBR |
| Metaverse and VR | METV |
| Cannabis | MJ |
| Fintech and payments | FINX, IPAY |
| Food tech | KROP, VEGI |
| Crypto and blockchain | BLOK, BITQ |
| EVs and batteries | LIT, DRIV |
| Nuclear and uranium | URA, NLR |
| Gold | GDX, GLD |
| Space | UFO, ARKX |
| Defence | ITA, XAR |
| AI and robotics | BOTZ, ROBO, AIQ |
| Ageing | AGNG |
- Theme return = equal-weighted monthly total return (adjusted close) of the theme's ETFs alive in the month; an ETF
  enters from its first full month. A ticker the vendor does not have is dropped before any return is read
  (`coverage.csv`, written by the download, lists first and last date only).
- Benchmark: developed-market total return, French Developed Mkt-RF + RF (`french_developed_3f_daily.csv`), monthly.
  Excess = theme minus benchmark, net of 10 bp per side on each change in HOT status.

## 4. Hypotheses and gates
Panel of theme-months, formation month-ends Jan 2001 - the last month with 24 months of returns.
- H1 (fashion fades): the mean excess return over the 24 months after a HOT month-end is negative.
- H2 (early wave): the mean excess return over the 12 months after a RISING month-end is positive.
- Inference: mean over theme-months; standard error by a block bootstrap of calendar months (blocks of 24 for H1, 12 for
  H2, 10,000 draws), resampling whole months across themes so cross-theme correlation is kept; one-sided p.
- Holm over H1 and H2 at 5% (first p < 0.025).
- Reported, not gated: HOT minus all other theme-months; excess at 12, 24 and 36 months; by theme; the Ben-David
  replication (each ETF's excess over its first 60 months, mean and t); themes that came back (nuclear, gold, climate):
  second wave vs first; what the signal says today (Oct 2026) per theme, as a description only.
- Prediction (Claude): H1 ~40% pass (direction likely, but few independent episodes), H2 ~25%.

## 5. What the result decides
H1 passes: theme attention becomes a risk flag in the rating engine and the articles (stocks with heavy exposure to a HOT
theme are marked); a forward record of the signal starts. H2 passes: a theme-rotation book is drafted (separate
pre-registration). Both fail: themes stay a communication subject (the cycles are real, the money is not), no further
theme-return test without a new idea. No book before 12 Mar 2027 either way.

## 6. Ledger
One trial (TH-1) in the factsheet ledger; row added to TRIAL_LOG.md before the run.

## 7. Weaknesses
- Few independent episodes: about 18 themes, most with one or two waves.
- The ETF list is chosen today, so it favours themes that survived (closed funds such as early clean-tech or 3D-printing
  ETFs are missing); this biases H1 against passing.
- Before about 2006 several themes have no ETF, so the early dotcom/biotech episodes rest on QQQ and IBB.
- Keyword attention reflects two English-language newspapers; the keyword lists were cleaned once (v2) after looking at
  the attention series, not at returns.

## 8. Sign-off
Henrik Gjerning: signed in chat ("th-1 signed")  date: 2026-10-27

## 9. Note after the run (28 Oct 2026, Claude)
The frozen input `theme_attention_monthly.csv` (v2, NYT 1998-, Guardian 1999-) was overwritten on 28 Oct 2026 when
`theme_attention.py` was rerun with the NYT 1980-1997 backfill (v3). Keywords and the Guardian series are unchanged; only the
NYT history is longer, which changes the expanding NYT mean and standard deviation and so the HOT/RISING flags.
The TH-1 verdict of record is the 27 Oct run: `th1_summary.json` and `th1_panel.csv` (H1 p = 0.21, H2 p = 0.98; both fail).
The v2 input has been rebuilt (same keywords, NYT months before 1998 dropped) in
`D:\RudeData\text\theme_attention\v2_2026-10-27_rebuilt\`; any rerun of `th1_run.py` must point there. The v3 file is used only for the
return-free attention description (the article), not to re-test TH-1.

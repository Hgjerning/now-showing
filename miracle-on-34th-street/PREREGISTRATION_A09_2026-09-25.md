> **Note added 14 October 2026, not part of the signed text below.** The articles were renumbered to match the Now Showing feature numbers. This pre-registration keeps the codes it was signed with: A05 is now A09 (trial IDs follow, e.g. A05-1 is now A09-1). Full map: `Articles/RENUMBERING_2026-10-14.md`.

# Pre-registration: A05 "Miracle on 34th Street": does Santa Claus visit Wall Street? (2026-09-25)

**Written before any number below was computed.** Three of the most-quoted calendar effects,
each tested only on the years **after** it was published. That is the sample the discoverer
never saw. Method: Project3's placebo engine (`code/eventstudies/core.py`, unchanged). Each
statistic is compared with the same statistic on the same number of randomly placed windows
of the same length: 10,000 draws, seed 42.

## 1. Data (fixed)

- S&P 500 `^GSPC` daily close, 1927-12-30 → 2026-09-11 (Project3 copy). Price returns.
- FOMC scheduled meeting dates 1990-02 → 2023-12, 272 dates (Project1 course file
  `fed_days_long.csv`). No dates after 2023 are added: I don't have a verified source for them
  here, and typing them from memory is how errors get in.
- Reported only: FTSE 100 (1984→) and MSCI World (1972→) daily closes, Project3.

## 2. Trials (three; one-sided gate p < 0.0167 = 0.05/3, and a positive excess in both halves)

| trial | effect | window | post-publication sample | literature |
|---|---|---|---|---|
| **A05-1** | Santa Claus rally | last 5 trading days of December + first 2 of January (7 days) | Dec 1972 → Jan 2026 | Hirsch, *Stock Trader's Almanac* (named 1972) |
| **A05-2** | Turn of the month | last trading day + first 3 of the next month (4 days) | 1988-01 → 2026-08 | Ariel (1987); Lakonishok & Smidt (1988) |
| **A05-3** | Pre-FOMC drift | close before → close on the FOMC announcement day (1 day) | 2012-01 → 2023-12 | Lucca & Moench (2015), sample 1994–2011 |

Statistic: the mean window return across events. p = share of placebo means at or above the
observed mean, measured around the placebo mean, with the add-one correction
(`core.placebo_pvalue`, alternative "greater"). Halves: the post-publication sample split at
its midpoint event.

**Reported, not gated:** the pre-publication samples (Santa 1928–1971, turn of month
1928–1987, FOMC 1994–2011 as a replication); Santa on the FTSE 100 and MSCI World; hit rates;
the Santa window's average daily path.

## 3. Expected outcomes, stated before running

- **A05-1 Santa: pass (about 60%).** The window sits in the strongest week of the year, with
  thin volume and tax-loss rebounds. I expect around +1% against a placebo of about +0.2%.
- **A05-2 Turn of month: fail at the gate but positive (about 40% pass).** Most of the
  published effect came from before the 1990s.
- **A05-3 Pre-FOMC: fail.** Several papers report the drift faded after 2015.

## 4. Ledger

Three trials. Programme total before: 21 run. After: 24.

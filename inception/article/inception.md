# Inception: what happens when you mine 1,000 trading rules?

### The best of 1,000 rules passed the search correction before costs, then was ordinary for the next 40 years

![Now Showing](../figures/hero_inception.png)

*Henrik Gjerning · Rude Investment Consulting · Project 10, article A11 · Revised 8 October 2026; stress-tested 23 October 2026; publishes 15 December 2026*

<!-- interval:guess -->
> **The teaser asked.** 1) Was the winner just lucky? 2) What happened after 1987? 3) A real pattern, or a quirk of the old index? *Answers at the end, before the verdict.*
<!-- /interval -->

> **In one paragraph.** I generated 1,000 trading rules for the US stock index and searched 1929–1986 for the best one. The winner, `MA50>MA200 AND RSI2>60`, had a Sharpe of 1.24 against 0.30 for buy-and-hold, and to my surprise it **survived White's Reality Check** (p ≤ 0.0005, the smallest the test can give), the standard correction for having searched. That makes it unlikely to be luck *before costs*: with 0.1% a trade and interest on cash, the pass disappears (p 0.12); the winner breaks even at 15 bp, and the top ten rules switch position 44–70 times a year. Then came the next 40 years. From 1987 to 2026 the same rule had a Sharpe of 0.56 against 0.66 for buy-and-hold and ranked 540 of 1,000: ordinary, not a disaster (the difference is not significant). The leaderboard turned upside down: the rank correlation between in-sample and out-of-sample results was **-0.44**, and **none of the 100 best in-sample rules beat buy-and-hold afterwards**. 92% of all rules beat buy-and-hold in-sample; 23% did out of sample. This is a replication: Sullivan, Timmermann & White (1999) found the same pattern for the Brock, Lakonishok & LeBaron rules. A follow-up test showed that the old index's year-by-year autocorrelation cannot produce the winner's advantage on its own (A10-3, p ≤ 0.0020). Why the pattern was there, and why it went, is not settled here. **2 of 4 registered tests passed.**

**Statistics box.** *Trial codes: the signed pre-registrations call these trials A12-1 to A12-4; they are A10-1 to A10-4 here, after the 14 Oct renumbering.* S&P 500 daily closes 1928–2026 (EODHD `GSPC.INDX`, identical on every day to the Yahoo series the results were computed on; checked 2 Dec 2026): the S&P 90 daily index to March 1957, the S&P 500 after; price index (no dividends); no Saturday sessions before 1952. Main tests: cash earns 0, no costs. The signal at close t sets the position for t+1. Monthly returns; Sharpe annualised. In-sample 1929-01 → 1986-12 (696 months), out of sample 1987-01 → 2026-08 (476 months); the 1987 split follows Brock, Lakonishok & LeBaron (1992), whose data end in 1986, and was fixed in the pre-registration. A10-1: White (2000) Reality Check on the maximum of 1,000 Sharpe differences, stationary bootstrap (block 6, 2,000 draws; the smallest attainable p is 0.0005). A10-2: paired stationary bootstrap (10,000 draws). A10-3 and A10-4 registered 8 Oct 2026 (`PREREGISTRATION_A10_R_2026-10-08.md`), before they were run. Four trials, gate 0.025 each; family gate for the six October replications 0.0083. **A10-1 and A10-3 passed; A10-2 and A10-4 failed.** Programme-wide (302 trials, Benjamini–Hochberg): A10-1 q 0.009, A10-3 q 0.029 (both pass at a 5% false discovery rate), A10-2 and A10-4 fail; none survives Holm at 5%. The 23 October point-in-time stock-list rule does not apply: this is an index series. Deviation from the pre-registration: the generator produced 88 base rules, not the 150 I wrote down, so 912 random combinations make up the 1,000. Section 3's tables and checks marked "reported" are descriptive and were not pre-registered.

---

## 1. Why this matters now

Cheap computing and AI coding assistants make it trivial to test thousands of strategy variants in an afternoon. The best in-sample backtest becomes noise quickly as the number of trials grows (Bailey, Borwein, López de Prado & Zhu 2014), so the bar for a discovery must rise with the number of things tried (Harvey, Liu & Zhu 2016; Harvey & Liu 2015). White (2000), Hansen (2005) and Romano & Wolf (2005) built the tools to correct for the search. This article runs the experiment on purpose, with the correction, and then looks at the next 40 years. It is a replication on a new rule set: Brock, Lakonishok & LeBaron (1992) found that simple trading rules beat the Dow up to 1986; Sullivan, Timmermann & White (1999) showed the best of their rules passed the Reality Check on 1897–1986 and then failed from 1987. A rule that fits 1929–1986 well explains that period; only the out-of-sample test says whether it forecasts.

## 2. Results

**Table 1. The pre-registered trials**

| Trial | Registered | Hypothesis | Estimate | p | Gate | Programme q | Verdict |
|---|---|---|---|---:|---:|---:|---|
| A10-1 | 25 Sep | In-sample (1929–1986), the best of 1,000 rules beats buy-and-hold after correcting for the search | best Sharpe **1.24** vs 0.30 | Reality Check ≤ 0.0005 | 0.025 | 0.009 | **PASS** (before costs) |
| A10-2 | 25 Sep | The in-sample winner beats buy-and-hold out of sample (1987–2026) | Sharpe **0.56** vs 0.66, diff -0.09 [-0.46, +0.25] | 0.703 | 0.025 | 1.00 | fail |
| A10-3 | 8 Oct | The best rule's advantage (0.94) is more than year-by-year autocorrelation produces (500 simulated markets) | simulated best: median 0.49, 97.5th percentile 0.76, largest 0.93 | ≤ 0.0020 | 0.025 | 0.029 | **PASS** |
| A10-4 | 8 Oct | A10-1 survives 0.1% (10 bp) a trade, T-bill cash and excess-return Sharpe ratios | best advantage 0.37 | 0.12 | 0.025 | 0.56 | fail |

![Figure 1](../figures/fig1_is_vs_oos.png)

**Table 2. The ten best in-sample rules**

| In-sample rank | Rule | Sharpe gain 1929–1986 | Sharpe gain 1987–2026 |
|---:|---|---:|---:|
| 1 | `MA50>MA200 AND RSI2>60` | +0.94 | -0.09 |
| 2 | `RSI2>60` | +0.94 | -0.34 |
| 3 | `RSI2>60 AND RSI14>30` | +0.93 | -0.34 |
| 4 | `RSI5>40 AND RSI2>60` | +0.92 | -0.33 |
| 5 | `RSI2>50` | +0.91 | -0.33 |
| 6 | `RSI2>50 AND RSI2>40` | +0.91 | -0.33 |
| 7 | `RSI2>60 AND CH100/200` | +0.89 | -0.02 |
| 8 | `RSI2>60 AND MA2>MA200` | +0.87 | -0.07 |
| 9 | `RSI2>60 AND MA10>MA200` | +0.85 | -0.09 |
| 10 | `RSI2>60 AND MA10>MA300` | +0.85 | -0.10 |

On average the top ten gained +0.90 in Sharpe in-sample and -0.20 out of sample. Not one of them beat buy-and-hold after 1986.

![Figure 2](../figures/fig2_best_rule_growth.png)

## 3. The upside-down leaderboard

**Table 3. All 1,000 rules by in-sample decile (reported, descriptive)**

| In-sample decile | Mean Sharpe gain 1929–1986 | Mean Sharpe gain 1987–2026 | Share beating buy-and-hold 1987–2026 |
|---|---:|---:|---:|
| 1 (worst 100) | -0.02 | -0.03 | 37% |
| 2 | +0.04 | -0.05 | 26% |
| 3 | +0.10 | -0.08 | 21% |
| 4 | +0.15 | -0.09 | 29% |
| 5 | +0.18 | -0.10 | 31% |
| 6 | +0.21 | -0.06 | 31% |
| 7 | +0.24 | -0.08 | 29% |
| 8 | +0.28 | -0.13 | 22% |
| 9 | +0.37 | -0.26 | 2% |
| 10 (best 100) | +0.59 | -0.26 | **0%** |

The in-sample ranking was misleading at the top: the two best deciles did worst afterwards. The best rule out of sample, `CH50/50 OR MOM126>0` (+0.15), was unremarkable before 1987. Bailey et al. (2014) predict exactly this negative relation when a pattern has "memory" and then reverts. Two checks (reported):

- **It is not only one family.** All ten top rules contain a two-day RSI above 50 or 60, which means "stay in after up days": short-term momentum in the daily index. Removing the 98 rules that contain it, the rank correlation among the remaining 902 is still -0.36; removing every RSI rule, it is -0.23. Weaker, but the same sign.
- **The 1,000 rules are not 1,000 independent ideas.** Many are near-copies (`RSI2>50 AND RSI2>40` is simply `RSI2>50`); there are 923 distinct result pairs. The Reality Check allows for this correlation, but "1,000 tries" overstates the variety searched. The Reality Check is also conservative (Hansen 2005), so the pass does not come from a lenient test.

## 4. Why did the dream end? Autocorrelation and costs

I predicted A10-1 would fail. It passed. Any story about why is written after the fact, so treat this section as a candidate explanation, reported, not tested. The winning ingredient, short-term momentum, fits a known feature of the old index. Before 1987 the index's daily returns were slightly positively autocorrelated (lag-1 autocorrelation +0.02); since 1987 they have been negatively autocorrelated (-0.07). Index returns were long known to be positively autocorrelated at short horizons (Lo & MacKinlay 1988). Part of that can come from stocks that did not all trade at the close, so the index's moves were spread over several days, but Lo & MacKinlay (1990) find that this nontrading effect explains only a small part; Ahn, Boudoukh, Richardson & Whitelaw (2002) find index autocorrelation that futures do not share. In the 1940s, 5.3% of the daily index returns are exactly zero. Investors could hold the index through index funds from the 1970s, whose prices were struck from the same closes; the barrier to using this pattern was cost: switching 44–70 times a year in a 500-stock portfolio.

**Tested in October 2026 (`PREREGISTRATION_A10_R_2026-10-08.md`).** The full-period lag-1 autocorrelation of +0.02 hides large swings: fitted year by year, it averaged +0.09 and reached +0.23 in the 1970s. A10-3 simulated 500 markets that keep each year's mean, volatility and autocorrelation and nothing else, and ran all 1,000 rules on each. None of the 500 reached the real advantage of 0.94 (p ≤ 0.0020; median 0.49, 97.5th percentile 0.76, largest 0.93). I predicted that test would fail; it passed. On 84% of those simulated markets the best rule was also an RSI2 rule.

**What the autocorrelation does, checked in the stress test (reported, not tested).** A null with each year's mean and volatility but *no* autocorrelation (each year's days resampled at random, 500 paths, seed 42) already gives a best-of-1,000 advantage of median 0.36 (97.5th percentile 0.62): searching 1,000 rules on a market with no memory at all produces most of what the autocorrelated markets produce. What autocorrelation changes is *which* rule wins: an RSI2 rule is the best on 84% of the autocorrelated paths and on 4% of the memoryless ones. Neither null reaches 0.94. (A variant with one constant autocorrelation for the whole period, reported on 8 Oct, also dropped each year's mean and volatility, so it cannot isolate the effect of the year-to-year swings and is not used here.)

**Costs settle the practical question (A10-4).** With 0.1% a trade and T-bill interest on cash, the search-corrected pass disappears (p 0.12). The winner's advantage is gone at 15 bp a trade, a low cost for trading a 500-stock index before futures existed. With T-bill cash and no costs the advantage is slightly *larger* (0.985 against 0.942; p ≤ 0.0005); at 25 bp it is p 0.47.

The lesson does not depend on the mechanism. A search correction guards against trying too many things in one sample. It does not guard against costs, or against a world that changes.

## 5. What this does and does not show

- **The rule family is my own.** Price, moving-average, momentum, breakout, RSI and calendar rules on one index. Other families, such as volume or cross-asset signals, might behave differently. Bajgrowicz & Scaillet (2012) reach the same verdict on the Dow from 1897 with a false-discovery approach, once costs are included.
- **The correction covers the 1,000 rules, not my other choices:** the rule family, the 1987 split (which follows the earlier literature) and this article's place in a programme of 302 trials.
- **Which assumptions favour the rules.** No costs and price-only returns favour them. Cash at 0 works *against* them: with T-bill interest the advantage rises from 0.94 to 0.98. Adding approximate decade dividend yields (a stress-test check) gives an advantage of 0.88–0.93; it still fails at 10 bp.
- **Data.** The series is the S&P 90 to March 1957; Saturday sessions before 1952 are missing; 5.3% of 1940s days show no change. Calendar rules exit one day late (out on day 2 of the next month, not day 1); the 250- and 300-day moving-average rules sit in cash in early 1929 for lack of history.
- **Untested.** Costs were tested in-sample only (A10-4); whether costs would make the out-of-sample picture worse is not tested.
- **One index.** The same experiment on other markets would be a new set of trials.
- **What would change the conclusion:** a top in-sample decile that also led out of sample on other indices or with costs.

<!-- interval:joke -->
> **The teaser's questions, answered.**
>
> 1. **Was the winner just lucky?** Not before costs. The best of 1,000 rules passed White's Reality Check (p ≤ 0.0005, the smallest the test can give; programme-wide q 0.009). With 0.1% a trade and interest on cash the pass disappears (p 0.12): the winner breaks even at 15 bp, and the top ten rules switch 44–70 times a year (Table 1, A10-1 and A10-4; section 4).
> 2. **What happened after 1987?** It became ordinary: Sharpe 0.56 against 0.66 for buy-and-hold, a difference of −0.09 that is not significant (p 0.70), rank 540 of 1,000. Across all rules the in-sample and out-of-sample ranks correlated −0.44, and none of the 100 best in-sample rules beat buy-and-hold afterwards (Table 1, A10-2; section 3, Table 3).
> 3. **A real pattern, or a quirk of the old index?** Not the old index's autocorrelation alone. Markets simulated with each year's autocorrelation never reached the winner's advantage (A10-3, p 0.002, q 0.029; median 0.49, largest 0.93). A stress-test check without any autocorrelation already gives a median best of 0.36: searching 1,000 rules does most of the work, autocorrelation mainly decides that an RSI2 rule wins (84% of paths vs 4%). Stale prices remain a candidate explanation, reported, not tested (section 4).
<!-- /interval -->

## 6. Verdict

In-sample, a short-term pattern in the old index survived a proper correction for 1,000 tries, before costs; at 0.1% a trade it did not. Out of sample, the winner was ordinary, the top hundred rules all trailed buy-and-hold, and the leaderboard was upside down, as it was for Sullivan, Timmermann & White's rules. The old index's autocorrelation cannot produce the winner's advantage on its own, and the data cannot say why the pattern was there or why it went. For this rule family on this index, the in-sample winner told me nothing useful about the next 40 years. Before trusting a mined strategy, ask three questions. How many tries did it take? What does it cost to trade? Does the world that produced it still exist?

## What I would research next

- Run the same 1,000 rules on index futures from 1982, where stale closing prices play no role.
- Test whether a costs-aware search (rules that trade rarely) keeps any out-of-sample edge.

<!-- research -->
## What I would research next

**Not researched here**

- Rule families based on volume or other markets.
- Other indices and countries.

**With more or better data**

- Long daily histories for other markets to repeat the mining.
- Volume history back to 1929.

**With better analysis**

- Hansen's test of superior predictive ability next to White's Reality Check.
- Results net of switching costs.
<!-- /research -->

## Reproduce

```bash
python code/run_mining.py            # A10-1..2 + reported (about 30 s)
python code/run_a10r.py a10_3        # A10-3, 500 simulated markets (about 10 min)
python code/run_a10r.py a10_4        # A10-4, costs and T-bill cash (needs the Ken French factors file)
python code/make_figures.py && python code/make_teaser_drawing.py && python code/build_article.py
```

Table 3 and the family checks in section 3 are computed directly from `results/rules_is_oos.csv`; the stress-test checks are in `results/robustness_2026-10-23.json`. The price file is not redistributed (`data/README.md`).

## References

- Ahn, D.-H., Boudoukh, J., Richardson, M. & Whitelaw, R. F. (2002). Partial adjustment or stale prices? Implications from stock index and futures return autocorrelations. *Review of Financial Studies*, 15(2).
- Bailey, D. H., Borwein, J. M., López de Prado, M. & Zhu, Q. J. (2014). Pseudo-mathematics and financial charlatanism: the effects of backtest overfitting on out-of-sample performance. *Notices of the American Mathematical Society*, 61(5).
- Bailey, D. H., Borwein, J. M., López de Prado, M. & Zhu, Q. J. (2017). The probability of backtest overfitting. *Journal of Computational Finance*, 20(4).
- Bajgrowicz, P. & Scaillet, O. (2012). Technical trading revisited: false discoveries, persistence tests, and transaction costs. *Journal of Financial Economics*, 106(3).
- Brock, W., Lakonishok, J. & LeBaron, B. (1992). Simple technical trading rules and the stochastic properties of stock returns. *Journal of Finance*, 47(5).
- Hansen, P. R. (2005). A test for superior predictive ability. *Journal of Business & Economic Statistics*, 23(4).
- Harvey, C. R. & Liu, Y. (2015). Backtesting. *Journal of Portfolio Management*, 42(1).
- Harvey, C. R., Liu, Y. & Zhu, H. (2016). … and the cross-section of expected returns. *Review of Financial Studies*, 29(1).
- Lo, A. W. & MacKinlay, A. C. (1988). Stock market prices do not follow random walks: evidence from a simple specification test. *Review of Financial Studies*, 1(1).
- Lo, A. W. & MacKinlay, A. C. (1990). An econometric analysis of nonsynchronous trading. *Journal of Econometrics*, 45(1–2).
- Politis, D. N. & Romano, J. P. (1994). The stationary bootstrap. *Journal of the American Statistical Association*, 89(428).
- Romano, J. P. & Wolf, M. (2005). Stepwise multiple testing as formalized data snooping. *Econometrica*, 73(4).
- Sullivan, R., Timmermann, A. & White, H. (1999). Data-snooping, technical trading rule performance, and the bootstrap. *Journal of Finance*, 54(5).
- White, H. (2000). A reality check for data snooping. *Econometrica*, 68(5).

*Not investment advice. Film title used as a cultural reference only.*

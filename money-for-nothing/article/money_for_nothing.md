# Money for Nothing: does trading less pay?

### A buffer band halved a momentum book's trading and lifted its net Sharpe at every cost, but not by enough to prove it

![Now Playing](../figures/hero_money_for_nothing.png)

*Henrik Gjerning · Rude Investment Consulting · Revised 8 October 2026; stress-tested 23 October 2026; publishes 22 December 2026 · Project 10, article A12*

<!-- interval:guess -->
> **The teaser asked.** 1) Did trading half as much pay? 2) What happened to momentum on a clean stock list? 3) At what cost does trading less pay in money? *Answers at the end, before the verdict.*
<!-- /interval -->

> **In one paragraph.** Every systematic strategy has a hidden cost line that grows with how often you trade. I took a plain 50-stock momentum portfolio of America's 500 largest companies (2013–2026) and ran it three ways: rebalanced monthly, rebalanced quarterly, and with a **buffer band** that buys the top 10% but sells only when a stock drops out of the top 30%. On the list of record, the companies actually in the S&P 500 on each date, the band **cut turnover by 52%** (753% → 365% a year, two-sided) and kept the gross Sharpe (0.88 → 0.93). At the pre-registered 25 bp per side its net Sharpe gain was **+0.10, not enough to pass** (p 0.036, gate 0.025); on the registered list it was +0.06 (p 0.094). Quarterly rebalancing gained nothing (+0.006). Two cautions travel with the result. The band held more names (81 against 51), so part of its gain may be diversification rather than trading less. And 25 bp per side is about three times what large institutions pay: at a more realistic 10 bp the gain is +0.07 (p 0.09), and in money the monthly book was not beaten. Fixing the stock list also took most of momentum's own edge away. Trading less looks consistently promising. It is not proven.

**Statistics box.** Net Sharpe difference, paired stationary bootstrap (Politis & Romano 1994; mean block 6 months, 10,000 draws; 2,000 for the reported cost rows), one-sided, centred. Intervals are basic bootstrap intervals (2 × estimate − percentile bounds), which match the centred test; a plain percentile interval can exclude zero while p is above the gate, because the bootstrap distribution is skewed. Sharpe ratios on raw monthly returns. Two trials, gate p < 0.025. **Both failed**, on both stock lists. **Verdict of record: the corrected list** (actual S&P 500 members on each date, from Sharadar's point-in-time membership history), the programme's rule since 23 October 2026; that rule was adopted after the corrected numbers were known, and it does not change this article's verdict. Registered list: the top 500 among every company ever in the index. Cost = c × Σ|w_target − w_drifted| per month, linear, so **c is a cost per side** (25 bp a side, 50 bp a round trip) and turnover counts buys and sells (753% a year means the monthly book replaced its holdings about 3.8 times a year). 12-1 momentum, equal weight, Feb 2013 → Aug 2026, 163 months. Programme-wide (302 trials, Benjamini–Hochberg on the record p): A11-1 q 0.25, A11-2 q 0.92; neither survives any programme gate. US large caps, one strategy, one market era.

---

## 1. Why this matters

Momentum is one of the most expensive anomalies to trade. Lesmond, Schill & Zhou (2004) and Korajczyk & Sadka (2004) argued that trading costs eat much of its profit. Novy-Marx & Velikov (2016) showed that simple cost-mitigation rules, such as buy/hold spreads, recover a large part of what is lost. The theory is old: with proportional costs the optimal policy has a no-trade region (Constantinides 1986; Davis & Norman 1990), and Gârleanu & Pedersen (2013) showed that when trading is costly you should trade *partially* towards the target rather than jump to it. Leland (2000) and Donohue & Yip (2003) turned the idea into rebalancing bands; DeMiguel, Martín-Utrera, Nogales & Uppal (2020) show that combining characteristics lowers trading costs further, and Detzel, Novy-Marx & Velikov (2023) measure how much of factor premia survives realistic costs. A buffer band is the simplest version of that idea.

A later article in this series, A17 (*Back to the Future*, forthcoming), measures a different design, a trade-size band on a weekly ten-name book, in sample, at about +0.16 Sharpe. It is a different portfolio and design, not a confirmation. This article asks whether the idea survives a clean, pre-registered test on a textbook strategy.

## 2. Design (pre-registered)

- **Signal:** 12-1 momentum (Jegadeesh & Titman 1993), US large caps.
- **M:** hold the top decile (about 50 names), rebalanced to equal weight every month.
- **B:** buy names entering the top 10%; hold until they fall below the top 30%; equal weight.
- **Q:** as M, but trade only in March, June, September and December.
- **Cost:** 25 bp per unit of weight traded, per side (pre-registered); 10 and 50 bp reported. Frazzini, Israel & Moskowitz (2018) report average market impact of about 9 bp for large institutional trades, so 25 bp is roughly three times what a large institution pays; it is closer to what a small investor pays in spreads and commissions.

## 3. Results

**Table 1. The pre-registered trials**

| Trial | Hypothesis | Stock list | Net Sharpe gain at 25 bp per side | 95% interval (basic bootstrap) | p (one-sided) | Gate | Verdict |
|---|---|---|---:|---|---:|---:|---|
| A11-1 | Buffer band beats monthly | **corrected (record)** | **+0.097** | [-0.013, +0.177] | **0.036** | 0.025 | **fail** |
| | | registered | +0.062 | [-0.042, +0.139] | 0.094 | 0.025 | fail |
| A11-2 | Quarterly beats monthly | **corrected (record)** | **+0.006** | [-0.097, +0.106] | **0.455** | 0.025 | **fail** |
| | | registered | +0.039 | [-0.069, +0.147] | 0.238 | 0.025 | fail |

I gave A11-1 about a 50% chance of passing; it is a coin flip that came down on the wrong side, on both lists. A11-2 failed as predicted.

**Table 2. The three rules (corrected list, the record)**

| Rule | Names held | Turnover a year (two-sided) | Gross return (arithmetic, a year) | Gross Sharpe | Net Sharpe 10 bp | 25 bp | 50 bp | Net return 25 bp |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Monthly rebalance | 51 | 753% | 15.7% | 0.88 | 0.84 | **0.78** | 0.67 | 13.8% |
| Buffer band (in at top 10%, out below top 30%) | 81 | 365% | 14.7% | 0.93 | 0.91 | **0.87** | 0.82 | 13.7% |
| Quarterly rebalance | 51 | 411% | 15.3% | 0.84 | 0.82 | **0.78** | 0.73 | 14.2% |

On the registered list the same table reads:

| Rule | Names held | Turnover a year (two-sided) | Gross return (arithmetic, a year) | Gross Sharpe | Net Sharpe 10 bp | 25 bp | 50 bp | Net return 25 bp |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Monthly rebalance | 50 | 736% | 22.0% | 1.10 | 1.06 | **1.01** | 0.91 | 20.2% |
| Buffer band (in at top 10%, out below top 30%) | 79 | 369% | 19.7% | 1.12 | 1.10 | **1.07** | 1.02 | 18.8% |
| Quarterly rebalance | 50 | 394% | 22.3% | 1.09 | 1.08 | **1.05** | 1.00 | 21.3% |

![Figure 2](../figures/fig2_turnover.png)

The band holds more names (81 on average against 51), trades half as much and gives up some gross return. Its gross Sharpe is higher. Whether that is because the extra names diversify, or because trading less keeps the signal fresh for longer, is not tested here: the missing control is a monthly book of the same 81 names, or a placebo rule with the same turnover cut (reported, not tested).

![Figure 1](../figures/fig1_sharpe_vs_cost.png)

**Table 3. The band's edge rises with costs**

| Cost per unit traded, per side | Band − monthly, net Sharpe (corrected list) | 95% interval (basic) | p | Registered list |
|---|---:|---|---:|---|
| 0 bp (gross) | +0.049 | [-0.067, +0.130] | 0.159 | +0.022 [-0.090, +0.098], p 0.290 |
| 10 bp (closest to institutional large-cap costs) | +0.068 | [-0.048, +0.148] | 0.089 | +0.038 [-0.074, +0.113], p 0.185 |
| **25 bp (the trial)** | +0.097 | [-0.013, +0.177] | 0.036 | +0.062 [-0.042, +0.139], p 0.094 |
| 50 bp | +0.145 | [+0.030, +0.224] | 0.007 | +0.102 [-0.008, +0.176], p 0.028 |

Only the 25 bp row is a test; the others are reported. On the registered list the 50 bp row has p 0.028, just above the 0.025 gate; on the corrected list p 0.007. The estimate rises steadily with cost, as the mechanism predicts.

## 4. In money, not Sharpe

Sharpe ratios hide the trade-off. In plain return terms (reported, derived from Table 2; cost drag = cost per side × annual two-sided turnover):

**Table 4. The trading bill and what the band saves (corrected list)**

| Cost per unit traded, per side | Monthly: cost a year | Band: cost a year | Band saves a year | Net return: monthly / band / quarterly |
|---|---:|---:|---:|---|
| 10 bp | 0.8 pp | 0.4 pp | 0.4 pp | 14.9% / 14.3% / 14.9% |
| 25 bp | 1.9 pp | 0.9 pp | 1.0 pp | 13.8% / 13.7% / 14.2% |
| 50 bp | 3.8 pp | 1.8 pp | 1.9 pp | 11.9% / 12.8% / 13.2% |

At 25 bp the band saves about 1.0 percentage points a year, but it starts 1.0 points behind on gross return. The **break-even cost**, where the monthly book's extra gross return exactly pays for its extra trading, is **26 bp per side** on the corrected list (63 bp on the registered list). Below that the band wins only on risk-adjusted terms; above it, on raw return too. At realistic institutional costs (about 9 bp) the monthly book keeps its lead in money. The **quarterly book had the highest net return** at every cost level (14.2% at 25 bp), though its Sharpe gain failed the test. The practical question: is your own cost per unit traded above or below the break-even?

## 5. What changed when the stock list was fixed

A bias found after registration (Season 1 re-run scope, 1 October 2026): the registered "500 largest" were picked from every company that was in the S&P 500 at any time in 2012–2026. A stock that rallied in 2015 and joined the index in 2019 can sit in the 2015 sample, exactly the kind of stock momentum buys. I re-ran both trials on the companies actually in the index on each date, from Sharadar's point-in-time membership history. Same code, costs and seed; the original list on today's data reproduces the registered numbers, so the differences come from the list alone. Since 23 October 2026 the corrected list is the record.

**Table 5. Registered list vs corrected list**

| Measure | Registered list (top 500 among every company ever in the S&P 500) | Corrected list (actual S&P 500 members on each date): record |
|---|---:|---:|
| Monthly momentum, gross return a year | 22.0% | 15.7% |
| Monthly momentum, gross Sharpe | 1.10 | 0.88 |
| Monthly momentum minus equal-weighted universe, net 25 bp (NW t) | +5.7% a year (t 1.84) | +0.7% a year (t 0.26) |
| Names held: monthly / band | 50 / 79 | 51 / 81 |
| Turnover cut by the band | 50% | 52% |
| **A11-1** band − monthly, net Sharpe at 25 bp | +0.062 [-0.042, +0.139], p 0.094 | **+0.097 [-0.013, +0.177], p 0.036** |
| **A11-2** quarterly − monthly, net Sharpe at 25 bp | +0.039 [-0.069, +0.147], p 0.238 | +0.006 [-0.097, +0.106], p 0.455 |
| Band − monthly, gross Sharpe | +0.022 | +0.049 |
| Band − monthly, net Sharpe at 50 bp | +0.102 [-0.008, +0.176], p 0.028 | +0.145 [+0.030, +0.224], p 0.007 |
| Break-even cost per unit traded, per side | 63 bp | 26 bp |

The verdicts do not move: A11-1 misses the 0.025 gate on both lists, and A11-2 fails on both. Two things change, in opposite directions.

- **Momentum was flattered by the survivor list.** Its gross return falls from 22% to 16% a year, and after 25 bp costs the monthly book no longer beats an equal-weighted portfolio of the same index (t 0.26).
- **The case for trading less gets stronger.** The band's net Sharpe gain rises from +0.062 to +0.097, its gross Sharpe gain more than doubles, and the break-even cost falls from 63 to 26 bp. At 25 bp the band now roughly matches the monthly book on raw return as well (13.7% vs 13.8% a year). The quarterly book's edge disappears (+0.006).

The data show that the survivor list inflated the signal more than the implementation gain; they do not show why.

## 6. What this does and does not show

- **A narrow fail is still a fail.** The point estimate favours the band at every cost level and on both lists, but at 25 bp the interval includes zero on both, and p 0.036 on the corrected list is above the gate. Two trials in a programme that counts 302; programme-wide q 0.25.
- **Power is limited.** 163 months is a short sample for detecting Sharpe differences of 0.05–0.10. A real but modest gain and noise are hard to tell apart here.
- **The cost model drives the story.** Costs are linear and the same for every stock, at 25 bp per side. Real costs rise with trade size and fall with liquidity (Frazzini, Israel & Moskowitz 2018; Patton & Weller 2020 estimate what fund managers actually pay); for a large book that should favour the band. But at the 10 bp that is closer to institutional large-cap impact, the band's edge is +0.068 (p 0.089).
- **Trading less is mixed with holding more.** The band held about 31 more names than the monthly book. A 79–81-name monthly book or a placebo with the same turnover cut was not run.
- **One band, one signal.** Only the 10%/30% band was tested, and only on large-cap momentum.
- **Taxes not studied.** A band and a quarterly book also defer realised gains, which matters for a taxable investor; nothing here measures that.
- **Housekeeping.** The corrected-list run's log (`results_pit/_run_turnover.py.log`) shows the trial codes the pre-registration was signed with (A09-1/2); `results_pit/summary.json` uses the current codes (A11-1/2) after the 14 October renumbering.

<!-- interval:joke -->
> **The teaser's questions, answered.**
>
> 1. **Did trading half as much pay?** Not provably. On the list of record (the actual S&P 500 members on each date) the buffer band cut turnover by 52% and kept the gross Sharpe (0.93 against 0.88 for the monthly book). At the pre-registered 25 bp per side its net Sharpe gain was +0.10 (p 0.036 against a gate of 0.025), so the trial failed; on the registered list +0.06 (p 0.094). Across the programme's 300 tests it does not stand out (q 0.25). The band also held more names (81 against 51), so part of the gain may be diversification, not trading less (Table 1, section 5).
> 2. **What happened to momentum on a clean stock list?** It shrank. On the clean list monthly momentum's gross return fell from 22.0% to 15.7% a year and its gross Sharpe from 1.10 to 0.88; after 25 bp per side it no longer beat an equal-weighted index of the same stocks (+0.7% a year, t 0.26, against +5.7%, t 1.84). The band's edge grew. The data show the survivor list flattered the signal; they do not show why (section 5, Table 5).
> 3. **At what cost does trading less pay in money?** Above about 26 bp per side on the list of record (63 bp on the registered list). At 25 bp the net returns were 14.2% quarterly, 13.8% monthly and 13.7% for the band, so in money the band did not beat the monthly book; at realistic large-cap costs (Frazzini, Israel & Moskowitz report about 9 bp) the monthly book keeps its lead in money while the band wins on risk-adjusted terms. Reported, not tested (section 4, Table 4).
<!-- /interval -->

## 7. Verdict

A buffer band cut turnover by half, kept the gross Sharpe, and improved the estimated net Sharpe at every cost level tested, on both stock lists. At the pre-registered 25 bp per side the gain did not clear the bar, so the band is not proven better; at realistic institutional costs the gain is smaller still, and in money the monthly book was not beaten. The stronger result is what the stock-list fix did: it took most of momentum's apparent edge away and made the case for trading less larger, with a break-even cost of 26 bp per side. If you run a systematic book, a buffer band is a cheap, low-risk thing to try before searching for a better signal. Just do not expect this test to have proven it for you.

<!-- research -->
## What I would research next

**Not researched here**

- Other strategies than momentum, where trading less might matter more.
- Small caps, where costs are much higher.

**With more or better data**

- Real trading costs by stock size and liquidity.
- Point-in-time small-cap universe.

**With better analysis**

- Non-linear cost models that grow with trade size.
- Optimise the band width out of sample instead of fixing it.
<!-- /research -->

## Reproduce

```bash
python code/run_turnover.py   # A11-1..2 + reported, results/summary.json (registered list)
P10_UNIVERSE=sp500_pit P10_RESULTS=results_pit python code/run_turnover.py   # corrected list (the record)
python code/make_figures.py && python code/make_teaser_drawing.py && python code/build_article.py
```

## References

- Constantinides, G. M. (1986). Capital market equilibrium with transaction costs. *Journal of Political Economy*, 94(4).
- Davis, M. H. A. & Norman, A. R. (1990). Portfolio selection with transaction costs. *Mathematics of Operations Research*, 15(4).
- DeMiguel, V., Martín-Utrera, A., Nogales, F. J. & Uppal, R. (2020). A transaction-cost perspective on the multitude of firm characteristics. *Review of Financial Studies*, 33(5).
- Detzel, A., Novy-Marx, R. & Velikov, M. (2023). Model comparison with transaction costs. *Journal of Finance*, 78(3).
- Donohue, C. & Yip, K. (2003). Optimal portfolio rebalancing with transaction costs. *Journal of Portfolio Management*, 29(4).
- Frazzini, A., Israel, R. & Moskowitz, T. J. (2018). Trading costs. Working paper, SSRN 3229719.
- Gârleanu, N. & Pedersen, L. H. (2013). Dynamic trading with predictable returns and transaction costs. *Journal of Finance*, 68(6).
- Jegadeesh, N. & Titman, S. (1993). Returns to buying winners and selling losers. *Journal of Finance*, 48(1).
- Korajczyk, R. A. & Sadka, R. (2004). Are momentum profits robust to trading costs? *Journal of Finance*, 59(3).
- Leland, H. E. (2000). Optimal portfolio implementation with transactions costs and capital gains taxes. Working paper, University of California, Berkeley.
- Lesmond, D. A., Schill, M. J. & Zhou, C. (2004). The illusory nature of momentum profits. *Journal of Financial Economics*, 71(2).
- Novy-Marx, R. & Velikov, M. (2016). A taxonomy of anomalies and their trading costs. *Review of Financial Studies*, 29(1).
- Patton, A. J. & Weller, B. M. (2020). What you see is not what you get: the costs of trading market anomalies. *Journal of Financial Economics*, 137(2).
- Politis, D. N. & Romano, J. P. (1994). The stationary bootstrap. *Journal of the American Statistical Association*, 89(428).

*Not investment advice. Song title used as a cultural reference only; no lyrics are quoted.*

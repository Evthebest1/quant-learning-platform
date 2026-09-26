---
title: "The Quant Quake (August 2007): Crowding and Deleveraging"
order: 2
est_minutes: 35
---

## Theory

In the second week of August 2007, many of the world's most sophisticated quantitative equity funds suffered their worst losses ever — over just a few days — while the overall stock market barely moved. Nothing was wrong with any single company. The losses came from the funds themselves: they held the same positions, and when some of them sold, all of them got hurt. This episode is the textbook case of **crowding**.

### Step 1: The setup — quantitative equity market neutral

A **quantitative equity market-neutral** fund holds hundreds or thousands of long stock positions and a similar dollar amount of short positions (see What Is Statistical Arbitrage?). The long side holds stocks its models rank highly; the short side holds stocks ranked poorly. Because the long and short dollar amounts are about equal, the fund has little exposure to the overall market: if every stock rises 1%, the gains on the longs cancel the losses on the shorts.

What drives the rankings? Signals like the ones in Classic Factor Signals: **value** (cheap stocks relative to earnings or book value), **momentum** (stocks that have been rising), **quality** (profitable, conservatively financed firms), short-term reversal, analyst revisions, and so on. These signals are published in academic papers and taught in every quant program. By 2007 a large amount of capital was invested in strategies built from them.

Returns per dollar of position were small and steady, so these funds used **leverage**. Gross exposure (longs plus shorts) of several times capital was common. A fund with \$1 billion of capital might hold \$3 billion long and \$3 billion short: gross leverage of 6.

### Step 2: The hidden overlap

Each fund built its models separately, with its own data and tweaks. But when many smart people use similar data to answer the same question — "which stocks are cheap, improving, and trending?" — they reach similar answers. So many funds' long books overlapped heavily, and so did their short books.

In calm markets this overlap is invisible. Each fund's returns look independent of the others, and its risk model, which measures exposure to known factors like market and industry, shows little risk. What the model does not see is the risk of **other holders selling the same positions**. That risk isn't in the price history of any single stock; it lives in the ownership structure of the market.

### Step 3: The trigger

The summer of 2007 was the beginning of the subprime mortgage crisis. In June and July, two Bear Stearns hedge funds that had invested in mortgage-related securities collapsed, and credit markets became stressed. Funds and bank desks with losses on mortgage and credit positions needed to raise cash or cut risk.

Here is the key twist. The assets that had lost money — complex credit securities — were hard to sell. The assets that were **easiest** to sell quickly were liquid, large-cap stocks. So a multi-strategy fund or bank desk with a credit problem had a strong incentive to raise cash by shrinking its **quant equity book**, even though that book was doing fine. This is the explanation proposed in a well-known study of the episode by Amir Khandani and Andrew Lo: one or more large players rapidly unwound a big market-neutral equity portfolio, and the selling spread to everyone holding similar positions. The exact identity of the first seller(s) was never publicly established, so treat this as the leading hypothesis, not a documented fact.

### Step 4: The mechanism — a deleveraging spiral

Follow the dominoes (Example 2 simulates them):

1. A large holder unwinds: it **sells its longs** and **buys back its shorts**.
2. That pushes down the prices of stocks that were popular longs and pushes up the prices of popular shorts. Every fund with an overlapping book now loses money on both sides at once — the worst case for a long/short fund.
3. The losses hit risk limits. Recall Drawdowns and Stop-Losses: many funds have rules that cut gross exposure after a drawdown, and prime brokers raise margin requirements when a portfolio becomes volatile (Leverage and Margin).
4. Those funds deleverage too: more selling of the same longs, more buying of the same shorts. Prices move further. More funds hit their limits.

Notice that the overall index barely moves in this process. Selling longs and buying shorts in roughly equal dollar amounts has little net effect on the market. What moves violently is the **spread between the popular longs and the popular shorts** — the factor returns themselves.

![Cascade: one fund's forced selling moves spreads against all, pushing the next funds past their drawdown triggers](/diagrams/stage-6/case-studies/02-quake-deleveraging-cascade.svg)

### Step 5: What it looked like

Losses were concentrated from about Monday, August 6, to Thursday, August 9, 2007. Several large, well-known quant managers reported unusually large losses in a matter of days. One widely reported example: a Goldman Sachs quantitative equity fund (Global Equity Opportunities) lost close to 30% in about two weeks and received a capital injection of roughly \$3 billion from Goldman and outside investors.

Khandani and Lo illustrated the damage with a deliberately simple **contrarian** strategy — buy yesterday's losers, short yesterday's winners (Example 3). This strategy had made money very consistently for years. In the days of August 7 to 9 it lost heavily, and then on Friday, August 10, it rebounded sharply, recovering a large part of the losses. The rebound is a signature of a **liquidity event** rather than a change in fundamentals: once the forced selling stopped, prices bounced back toward where the models said they should be.

But the funds that had been forced to cut exposure near the bottom did not fully participate in the rebound. They had realized the losses and missed much of the recovery (Problem 3).

### Step 6: The aftermath

Most of the funds survived, but many underperformed for a long time afterwards, and investors pulled money from the strategy. The episode permanently changed how quant equity managers think about risk:

- **Crowding became a risk factor.** Funds began estimating how crowded their positions were, for example by looking at short interest, overlap with other funds' disclosed holdings, and exposure to popular published factors.
- **Liquidity-adjusted sizing.** Positions were sized relative to how long they would take to exit in a stress scenario, not just relative to their volatility (see Liquidity Risk).
- **Leverage came down**, or at least became a variable that responds to measured crowding and volatility.
- **Stress tests added "everybody sells" scenarios**, in which the fund's own factor exposures are shocked by several standard deviations over a few days.

### Step 7: The quant lessons

- **Your risk is partly determined by who else owns what you own.** Two funds with no contractual link can be a single position economically.
- **Correlation is not a constant.** Strategies that looked unrelated in normal times became tightly correlated in the crisis (see Tail Risk and Correlation Breakdown).
- **Liquid assets get sold first** in a crisis, not because they are bad, but because they can be sold. Owning the liquid thing everyone else owns makes you a victim of other people's problems.
- **Deleveraging rules can amplify a crisis.** A stop rule that is sensible for one fund becomes part of a cascade when everyone uses a similar one.
- **Published, well-known signals have a crowding cost** that doesn't show up in a backtest (see Backtesting & Strategy Evaluation).

## Examples

All numbers below are **stylized and illustrative**; they show the mechanism, not actual fund positions.

### Example 1: A flat market, a large loss

A fund has \$1 billion of capital, \$2 billion long and \$2 billion short (gross leverage 4). During a crowded unwind, its long book falls 3% and its short book rises 3%. The market index is roughly unchanged.

$$\text{Loss} = 2{,}000 \times 0.03 + 2{,}000 \times 0.03 = 120 \text{ million dollars}$$

That is 12% of capital in a period when a "market-neutral" risk model would have predicted almost nothing. Both sides lost because the move was in the long-minus-short spread, which is exactly what the fund is exposed to.

### Example 2: A deleveraging cascade

Five funds each have capital 1 and hold the same long/short spread position with different gross leverage. Each fund has a drawdown trigger: when its drawdown reaches the trigger, it halves its gross exposure. Selling 1 unit of gross moves the common spread 0.4% against everyone still holding it. Fund 0 has a problem elsewhere and must cut immediately (trigger 0).

```python
import numpy as np

gross   = np.array([8.0, 6.0, 6.0, 5.0, 4.0])      # gross exposure per 1 of capital
trigger = np.array([0.00, 0.06, 0.08, 0.10, 0.15])  # drawdown that forces a 50% cut
impact  = 0.004                                     # spread move per 1 unit of gross sold
equity  = np.ones(5)
cut     = np.zeros(5, dtype=bool)

rnd = 0
while True:
    dd = 1 - equity
    sellers = (~cut) & (dd >= trigger)
    if not sellers.any():
        break
    sold = (0.5 * gross[sellers]).sum()
    gross[sellers] *= 0.5
    cut |= sellers
    move = impact * sold                            # adverse move in the common spread
    equity -= gross * move                          # everyone still holding loses
    rnd += 1
    print(f"round {rnd}: sold {sold:.1f}, move {move:.2%}, "
          f"drawdowns {np.round(1 - equity, 3)}")
```

```
round 1: sold 4.0, move 1.60%, drawdowns [0.064 0.096 0.096 0.08  0.064]
round 2: sold 6.0, move 2.40%, drawdowns [0.16  0.168 0.168 0.2   0.16 ]
round 3: sold 4.5, move 1.80%, drawdowns [0.232 0.222 0.222 0.245 0.196]
```

One fund's forced sale pushed two others through their triggers, whose sales pushed the last two through theirs. Every fund ended with a drawdown of roughly 20–25%, although nothing about the underlying companies changed. The only input was selling pressure from funds holding the same trade.

### Example 3: The contrarian proxy

The Khandani–Lo contrarian strategy puts weight

$$w_i = -\frac{1}{N}\left(r_{i,t-1} - \bar{r}_{t-1}\right)$$

on stock $i$, where $r_{i,t-1}$ is yesterday's return and $\bar{r}_{t-1}$ the average across all $N$ stocks. Weights sum to zero, so it is dollar-neutral.

Take $N = 4$ stocks with yesterday's returns $+3\%, +1\%, -1\%, -3\%$ (average 0). The weights are $-0.0075, -0.0025, +0.0025, +0.0075$; gross is $0.02$.

- **Normal day (reversal):** today's returns are $-2\%, 0, 0, +2\%$. P&L $= (-0.0075)(-0.02) + (0.0075)(0.02) = 0.0003$, or $0.0003/0.02 = 1.5\%$ on gross.
- **Forced-selling day:** the recent losers the strategy owns keep falling and the winners it shorts keep rising: $+2\%, 0, 0, -2\%$. P&L $= -0.0003$, or $-1.5\%$ on gross.

At gross leverage 6, a few days like the second one cost a large fraction of capital.

## Problems

**Problem 1.** A market-neutral fund has \$500 million of capital and gross leverage 6 (equal long and short). In a crowded unwind its longs fall 2.5% and its shorts rise 1.5%. Compute the dollar loss and the percentage loss on capital.

**Problem 2.** Four stocks had yesterday's returns $+4\%, +2\%, -1\%, -5\%$. (a) Compute the contrarian weights $w_i = -\frac{1}{4}(r_i - \bar{r})$ and check they sum to zero. (b) Today's returns are $-1\%, -0.5\%, +0.5\%, +2\%$. Compute the P&L and the return on gross exposure.

**Problem 3.** Two identical funds each start with capital 100 and gross exposure 600. Over three days both lose 15 on the common spread. At that point Fund A keeps its gross at 600; Fund B cuts its gross to 300. The next day the spread reverses, gaining 1.5% on gross exposure. Compute each fund's equity after the rebound. Was Fund B wrong to cut?

**Problem 4.** In August 2007, the S&P 500 moved modestly during the days when many quant funds had record losses. Explain how both facts can be true at once.

**Problem 5.** Fund X is forced to sell \$4 billion of gross exposure in a crowded long/short spread. Each \$1 billion sold moves the spread 0.5% against holders. Fund Y has \$1 billion of capital, \$5 billion of gross exposure in the same spread, and a rule to halve gross at an 8% drawdown. (a) Does Fund Y hit its trigger? (b) If so, what is Fund Y's total drawdown after its own sale moves the spread further? (c) Would it have triggered if Fund X sold only \$3 billion?

**Problem 6.** You run risk at a quant equity fund. Propose three measurements or controls that would have warned you about, or limited your losses in, an August-2007-style event.

## Solutions

**Solution 1.** Gross \$3 billion means \$1.5 billion long and \$1.5 billion short. Loss $= 1{,}500 \times 0.025 + 1{,}500 \times 0.015 = 37.5 + 22.5 = 60$ million dollars, which is $60/500 = 12\%$ of capital.

**Solution 2.** (a) $\bar{r} = (4 + 2 - 1 - 5)/4 = 0$. Weights: $-0.01, -0.005, +0.0025, +0.0125$. Sum: $-0.01 - 0.005 + 0.0025 + 0.0125 = 0$. (b) P&L $= (-0.01)(-0.01) + (-0.005)(-0.005) + (0.0025)(0.005) + (0.0125)(0.02) = 0.0001 + 0.000025 + 0.0000125 + 0.00025 = 0.0003875$. Gross $= 0.01 + 0.005 + 0.0025 + 0.0125 = 0.03$, so the return on gross is $0.0003875/0.03 \approx 1.29\%$.

**Solution 3.** Both have equity 85 after the loss. Fund A gains $600 \times 0.015 = 9$, ending at 94. Fund B gains $300 \times 0.015 = 4.5$, ending at 89.5. With hindsight B gave up 4.5 of recovery. But B was not necessarily wrong: at the moment of cutting, nobody knew whether the unwind was over, and A was running gross leverage of $600/85 \approx 7.1$ on a shrunken capital base — a further 15-point loss would have left A far worse off. Cutting trades expected recovery for survival. The real mistake, if any, was running a size where a crowded unwind forced this choice at all.

**Solution 4.** The funds were market-neutral: equal dollars long and short. A crowded unwind sells the popular longs and buys the popular shorts in roughly equal amounts, so the index, which is an average over all stocks, barely changes. What moved was the long-minus-short spread (the value, momentum, and other factor returns), which is exactly what those funds were exposed to — and levered several times.

**Solution 5.** (a) Move $= 4 \times 0.5\% = 2\%$. Y's loss $= 5 \times 0.02 = 0.10$, a 10% drawdown, which exceeds 8%: Y triggers. (b) Y sells half its gross, \$2.5 billion, moving the spread a further $2.5 \times 0.5\% = 1.25\%$. Y still holds \$2.5 billion, losing $2.5 \times 0.0125 = 0.03125$. Total drawdown $\approx 10\% + 3.1\% = 13.1\%$. (c) Move $= 3 \times 0.5\% = 1.5\%$; loss $= 5 \times 0.015 = 7.5\% < 8\%$. No trigger. A slightly larger initial shock flips Y from bystander to amplifier — cascades are highly non-linear.

**Solution 6.** Any three of: (i) **Crowding metrics** — overlap of your holdings with popular published factors, with other managers' disclosed holdings, and with high short-interest names; (ii) **liquidity-adjusted position limits** — cap each position at a number of days of average volume so an exit is feasible under stress; (iii) **stress tests of your own factor exposures** with multi-day, multi-standard-deviation shocks to value, momentum and other common factors simultaneously; (iv) **lower or dynamic leverage** that falls when crowding or factor volatility rises; (v) **pre-agreed deleveraging plans** that spread de-risking over several days instead of selling everything at once into the worst prices; (vi) **stable financing terms** with prime brokers so margin cannot be raised abruptly.

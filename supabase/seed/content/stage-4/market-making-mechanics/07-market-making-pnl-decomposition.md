---
title: "Market-Making PnL Decomposition"
order: 7
est_minutes: 32
---

## Theory

Every morning a market-making desk looks at yesterday's PnL — not as one number, but split into lines. The total tells you whether you made money; the split tells you *why*, and therefore what to fix. This lesson builds that split rigorously, so that the lines add up exactly to the total, and shows what each line diagnoses. It pulls together every earlier lesson in the module: spread capture (Lesson 1), adverse selection (Lessons 2 and 5), inventory (Lessons 3 and 4), and Greeks (Lesson 6).

### Step 1: Start from the only number that is unambiguous

The honest definition of PnL is: cash you have now, minus cash you started with, plus the value of whatever you still hold, marked at the current mid:

$$\text{PnL} = \text{cash}_T + q_T\,S_T$$

(taking starting cash and inventory as zero). This number is unambiguous but useless for diagnosis. We want to rewrite it as a sum of meaningful pieces.

### Step 2: The key identity — edge plus inventory

Take a sequence of fills. Fill $i$ has side $s_i$ ($+1$ buy, $-1$ sell), size $L_i$, price $P_i$, and the mid at that moment is $m_i$. Paying for a buy reduces cash by $L_i P_i$, so the cash change is $-s_i L_i P_i$. Add and subtract the mid:

$$-s_i L_i P_i = \underbrace{s_i L_i (m_i - P_i)}_{\text{edge vs mid}} \; - \; s_i L_i m_i$$

The first piece is the fill's edge from Lesson 1. The second piece is what the trade would have cost *at mid*. A little bookkeeping (summation by parts) shows that the at-mid cash flows plus the final mark $q_T S_T$ add up to

$$\sum_t q_t\,\Delta S_t$$

the sum over time of inventory held times the change in mid while holding it. So

$$\text{PnL} = \underbrace{\sum_i s_i L_i (m_i - P_i)}_{\text{spread capture}} + \underbrace{\sum_t q_t\,\Delta S_t}_{\text{inventory PnL}}$$

This is exact, not an approximation. Every dollar lands in exactly one bucket.

Quick check with numbers. Buy 100 at 9.99 (mid 10.00), the mid drops to 9.97, buy 100 at 9.96 (mid 9.97), the mid rises to 9.99, sell 200 at 10.00 (mid 9.99). Spread capture: $1 + 1 + 2 = 4$. Inventory PnL: $100 \times (-0.03) + 200 \times 0.02 = -3 + 4 = 1$. Total 5. Directly: cash $= -999 - 996 + 2{,}000 = 5$, and the final position is zero. It matches.

### Step 3: Split inventory PnL into adverse selection and noise

Inventory PnL mixes two very different things:

- **Adverse selection**: price moves that are *caused by, or predicted by*, the fills themselves. After you buy, the mid tends to fall. This part is systematically negative.
- **Inventory noise**: price moves unrelated to your fills. With no directional view, this part has mean zero; it is the variance from Lesson 3.

In practice desks separate them with markouts (Lesson 5). The move in the mid over the first $h$ seconds after each fill, times that fill's size and side, is booked as adverse selection; everything else stays in inventory. The choice of $h$ matters: too short and some adverse selection leaks into "inventory", too long and random noise leaks into "adverse selection". A common choice is the horizon where the average markout curve flattens.

### Step 4: Costs and income that are not about prices

On top of the two price-driven lines come explicit cash items:

- **Fees and rebates.** Under maker-taker pricing, passive fills earn a rebate and aggressive fills pay a take fee, typically a few tenths of a cent per share on US equity exchanges. Some "inverted" venues do the opposite: pay takers, charge makers. For a market maker whose net margin is a quarter of a cent (Lesson 1), fees can be the whole profit.
- **Hedging costs.** When inventory is pushed back by *crossing* the spread (Lesson 3, Step 6) rather than by skewing, you pay the half-spread plus a take fee on each hedge share. Frequent hedging gives low inventory variance but high hedging cost; infrequent hedging the reverse.
- **Financing and borrow.** Holding long stock costs funding; holding short stock costs a borrow fee. Small per day but not zero for slower desks.
- **Fixed costs.** Exchange memberships, data, colocation, staff. Not in per-trade attribution but in the business case.

### Step 5: The options version

For an options desk (Lesson 6), the inventory line is broken down by Greek, using the Taylor expansion of the book's value:

$$\Delta V \approx \Delta_{\text{book}}\,\Delta S + \tfrac{1}{2}\Gamma_{\text{book}}(\Delta S)^2 + \text{Vega}_{\text{book}}\,\Delta\sigma + \Theta_{\text{book}}\,\Delta t$$

The daily report shows edge, delta PnL (near zero if hedged), gamma PnL, theta, vega PnL, and an **unexplained** residual. A large unexplained line means the risk model is missing something (a skew move, a jump, a stale price), and investigating it is a daily job.

### Step 6: Reading the report like a desk head

Each line answers a question:

| Line | What it tells you if it moves |
|---|---|
| Spread capture falling | Competitors are quoting tighter, or you are quoting wider |
| Adverse selection more negative | Flow has become more toxic; revisit venues, clients, signals |
| Inventory PnL large (either sign) | Inventory is too big or held too long; skew/hedge harder |
| Hedging cost rising | Limits too tight, or hedging in expensive ways |
| Rebates changing | Venue fee schedule or passive/aggressive mix has shifted |

A healthy market maker shows steady positive spread capture, a predictable negative adverse-selection line, inventory PnL that averages near zero with limited variance, and hedging costs well below spread capture. A desk that is "making money" only because inventory PnL happened to be positive is not a market maker — it is an accidental directional trader, and the next month will likely reverse it.

## Examples

### Example 1: A full decomposition in code

This simulation runs a stock market maker for 20,000 steps. Passive fills earn a half-spread of 0.01 plus a rebate of 0.002 per share. After each fill the mid drifts 0.004 against the market maker (adverse selection). Whenever inventory exceeds 1,000 shares, the excess is hedged by crossing the spread and paying a 0.003 take fee. The code books each line separately, then checks the lines against cash plus mark-to-market.

```python
import numpy as np

rng = np.random.default_rng(21)
n_steps = 20_000
half_spread, rebate, taker_fee = 0.010, 0.002, 0.003   # per share
lot, limit = 100, 1000                                  # hedge when |q| exceeds limit
S, q, cash = 50.0, 0, 0.0
spread_cap = rebates = hedge_cost = adverse = noise_pnl = 0.0

for _ in range(n_steps):
    side = 0
    if rng.random() < 0.3:                      # a passive fill on our quote
        side = rng.choice([-1, 1])              # +1 = we buy at the bid
        price = S - side * half_spread
        q += side * lot
        cash -= side * lot * price
        cash += lot * rebate
        spread_cap += lot * half_spread
        rebates += lot * rebate
    if abs(q) > limit:                          # hedge: cross the spread for the excess
        x = q - np.sign(q) * limit              # shares to sell (if long) or buy (if short)
        cash += x * (S - np.sign(x) * half_spread) - abs(x) * taker_fee
        hedge_cost -= abs(x) * (half_spread + taker_fee)
        q -= x
    noise, drift = rng.normal(0, 0.01), -0.004 * side   # after a fill, mid drifts against us
    adverse += q * drift                        # inventory PnL from that drift
    noise_pnl += q * noise                      # inventory PnL from random moves
    S += noise + drift

total = cash + q * S
print(f"spread capture : {spread_cap:10.2f}")
print(f"rebates        : {rebates:10.2f}")
print(f"hedging cost   : {hedge_cost:10.2f}")
print(f"adverse select.: {adverse:10.2f}")
print(f"inventory noise: {noise_pnl:10.2f}")
print(f"sum of parts   : {spread_cap + rebates + hedge_cost + adverse + noise_pnl:10.2f}")
print(f"cash + MtM     : {total:10.2f}")
```

```
spread capture :    5925.00
rebates        :    1185.00
hedging cost   :    -308.10
adverse select.:   -2092.80
inventory noise:    1116.08
sum of parts   :    5825.18
cash + MtM     :    5825.18
```

The lines sum exactly to the unambiguous total, as Step 2 promised. Reading the report: spread capture (5,925) is the engine; adverse selection takes back about 35% of it; rebates add 20% of spread capture on top; hedging is cheap. The inventory-noise line, +1,116, is luck — its expected value is zero — and a desk head would mentally subtract it when judging whether the strategy is working: the "skill" PnL is closer to $5{,}925 + 1{,}185 - 308 - 2{,}093 \approx 4{,}709$.

![PnL waterfall: spread capture, rebates, hedging, adverse selection and inventory noise summing to 5,825](/diagrams/stage-4/market-making-mechanics/07-pnl-waterfall.svg)

### Example 2: Fees can flip the sign

A market maker trades 1 million shares passively a day with a half-spread of 0.005 and adverse selection of 0.004, and hedges 200,000 shares aggressively. Venue X pays a 0.0020 rebate and charges a 0.0030 take fee. Daily:

- Spread capture: $1{,}000{,}000 \times 0.005 = 5{,}000$.
- Adverse selection: $-1{,}000{,}000 \times 0.004 = -4{,}000$.
- Rebates: $1{,}000{,}000 \times 0.002 = 2{,}000$.
- Hedging: $-200{,}000 \times (0.005 + 0.003) = -1{,}600$.

Total \$1,400. Without the rebate the same trading would lose \$600 a day. This is why market makers route and quote with fee schedules hard-coded into their pricing.

### Example 3: An options desk day

An options desk's report: edge +18,000, delta PnL −500, gamma −42,000, theta +31,000, vega +6,000, unexplained −1,200. Total: $18{,}000 - 500 - 42{,}000 + 31{,}000 + 6{,}000 - 1{,}200 = 11{,}300$. The book is short gamma: the stock moved more than the implied vol priced in, so gamma loss exceeded theta by 11,000. Edge and a vega gain rescued the day. If the gamma-minus-theta line is persistently negative, the desk is selling vol too cheaply.

## Problems

**Problem 1.** A market maker sells 200 shares at 25.01 when the mid is 25.00. The mid rises to 25.04. It then buys 200 shares at 25.03 (mid 25.04). Decompose PnL into spread capture and inventory PnL, and verify against cash.

**Problem 2.** Using Example 1's numbers, suppose the take fee rises from 0.003 to 0.005 with trading unchanged. How many shares were hedged, and what is the new hedging cost and new total PnL?

**Problem 3.** A month's report: spread capture +120,000; adverse selection −95,000; inventory noise −10,000; hedging −8,000; rebates +15,000. Compute total PnL and write a two-sentence diagnosis.

**Problem 4.** Explain why the choice of markout horizon $h$ moves money between the adverse-selection line and the inventory line, but never changes the total.

**Problem 5.** A desk head sees that inventory PnL has been positive for eight months running, averaging 30% of total PnL. Why should this worry them rather than please them?

## Solutions

**Solution 1.** Spread capture: sell 200 at 25.01 vs mid 25.00 gives $200 \times 0.01 = 2$; buy 200 at 25.03 vs mid 25.04 gives $200 \times 0.01 = 2$. Total 4. Inventory: short 200 while the mid rose 0.04, so $-200 \times 0.04 = -8$. Total PnL $= 4 - 8 = -4$. Cash check: $+200 \times 25.01 - 200 \times 25.03 = 5{,}002 - 5{,}006 = -4$, with zero final position. It matches.

**Solution 2.** Hedging cost was 0.013 per share, so shares hedged $= 308.10/0.013 = 23{,}700$. At 0.015 per share: $23{,}700 \times 0.015 = 355.50$, a cost of \$355.50. The fee does not change any fill or price, so every other line is unchanged, and the total falls by $355.50 - 308.10 = 47.40$ to $5{,}825.18 - 47.40 = 5{,}777.78$.

**Solution 3.** Total: $120{,}000 - 95{,}000 - 10{,}000 - 8{,}000 + 15{,}000 = 22{,}000$. Adverse selection is eating about 79% of spread capture, which is high: the desk should review which venues or clients produce the worst markouts. The rebates (15,000) supply about two-thirds of the 22,000 total, so profitability depends heavily on the current fee schedule.

**Solution 4.** Both lines are pieces of the same sum $\sum_t q_t\,\Delta S_t$. Changing $h$ only changes which mid moves are labelled "after a fill, within $h$" (adverse selection) and which are labelled "other" (inventory noise). The total of the two, and spread capture, fees and hedging, are fixed by the actual trades and prices, so total PnL is unaffected.

**Solution 5.** Inventory noise should average zero for a market maker with no directional view. Eight months of positive inventory PnL means the desk is systematically carrying positions in the direction the market went — either an unintended directional bet (perhaps the skew is too weak and inventory drifts with trends) or a signal in the quoting that is not being tracked as such. Either way the risk is uncontrolled: when the trend reverses, 30% of PnL can turn into a large loss. The desk head should either shrink inventory or explicitly recognise and size the directional component.

---
title: "Leverage and Margin"
order: 7
est_minutes: 32
---

## Theory

Leverage means controlling more assets than you have capital, by borrowing. It is how a strategy with a small edge per trade becomes a business, and it is how most trading firms that blow up actually die. The mechanics are simple arithmetic, but they turn an ordinary drawdown into a total loss, and they connect market risk (prices move) to funding risk (someone demands cash, right now). This lesson works through that arithmetic.

### Step 1: Leverage, defined

If you have equity $E$ (your own capital) and hold assets worth $A$, your **leverage** is

$$L = \frac{A}{E}$$

With \$100 of equity, borrowing \$300 and buying \$400 of assets is 4x leverage. Returns scale accordingly. If the assets return $R_A$ and you pay interest $r_b$ on the borrowed $A - E$, your return on equity is

$$R_E = L R_A - (L - 1) r_b$$

With 4x leverage, an asset return of 5% and borrowing at 3%: $R_E = 4(0.05) - 3(0.03) = 0.11$, i.e. 11%. An asset return of −5% gives $-0.20 - 0.09 = -0.29$, i.e. −29%. Leverage multiplies the gains, multiplies the losses, and charges interest either way.

### Step 2: Gross versus net leverage

Funds that go both long and short use two numbers:

- **Gross leverage** $= (\text{longs} + |\text{shorts}|)/E$: the total size of the positions, which drives exposure to anything that makes the longs and shorts move differently.
- **Net leverage** $= (\text{longs} - |\text{shorts}|)/E$: the directional exposure to the overall market.

A market-neutral equity fund with \$100 million of equity, \$250 million of longs and \$230 million of shorts has gross leverage 4.8x but net leverage only 0.2x. It is nearly immune to the market's direction, but it is heavily exposed to its longs underperforming its shorts — exactly the crowding scenario from Lesson 5. Low net leverage does not mean low risk; gross leverage tells you how big the bet on the spread is.

### Step 3: Margin — how borrowing to trade works

When you borrow from a broker to buy securities, or trade futures and swaps, you post **margin**: collateral that protects the lender if you lose money. Three terms:

- **Initial margin**: the collateral required to open the position. For stocks bought on margin this might be 50% of the value; for futures, a few percent of the notional.
- **Maintenance margin**: the minimum your equity must stay above as a fraction of the position. Below it, you receive a **margin call**.
- **Variation margin**: for futures and cleared swaps, gains and losses are settled in cash every day (daily settlement, from The Instrument Map). A loss today must be paid today.

A margin call is a demand to add cash or reduce the position, typically within a day. If you can't pay, the broker sells your position for you — at whatever the market will pay.

### Step 4: When does a margin call hit?

Buy stock at price $P_0$ per share, borrowing $D$ per share. Your equity per share is $P - D$ and the maintenance condition is $(P - D)/P \ge m$. The call hits when the price falls to

$$P^* = \frac{D}{1 - m}$$

With $P_0 = 100$, 50% initial margin (so $D = 50$) and 25% maintenance: $P^* = 50/0.75 \approx 66.67$. A 33% fall triggers a call. With higher leverage, the trigger is closer: borrow 80 of every 100 and the same maintenance level triggers at $80/0.75 \approx 106.7$ — you would be called *immediately*, which is why brokers set initial margin comfortably above maintenance.

### Step 5: How leverage turns a drawdown into ruin

With leverage $L$ and no rebalancing, an asset fall of $x$ cuts equity by $Lx$. Equity reaches zero when

$$x = \frac{1}{L}$$

At 1x, the asset must go to zero to wipe you out. At 4x, a 25% fall is enough. At 10x, 10%. At 50x, 2% — an ordinary daily move for many assets.

Now combine this with the recovery asymmetry from Drawdowns and Stop-Losses. A 15% drawdown in the asset, harmless on its own, becomes a 60% loss of equity at 4x and requires a 150% gain to recover. Most assets have seen 25% drawdowns; most strategies have seen worse drawdowns than their backtests suggested. A leveraged position has to survive *every* path, not just the average one, and Example 3 shows how quickly the probability of ruin rises.

![Equity remaining vs asset fall at 1x, 2x, 4x and 8x leverage: wiped out at âˆ’50%, âˆ’25% and âˆ’12.5%](/diagrams/stage-4/risk-management-in-practice/07-leverage-ruin-threshold.svg)

### Step 6: The forced-selling spiral

Margin creates feedback. Prices fall, so equity falls, so margin calls go out. Leveraged holders who can't find cash must sell. Their selling pushes prices down further, triggering more margin calls. This is the **margin spiral** (or **leverage spiral**).

It is made worse by **haircuts**. When you borrow against a bond in the repo market, the lender lends less than the bond's value; the difference is the haircut. With a 2% haircut, you can borrow 98 against 100 of bonds, so maximum leverage is $1/0.02 = 50$x. In general,

$$L_{\max} = \frac{1}{h}$$

where $h$ is the haircut. In a crisis, lenders raise haircuts because the collateral has become riskier and harder to sell. If the haircut rises from 2% to 10%, maximum leverage falls from 50x to 10x, and a fund at 50x must shrink its assets by 80% *immediately*, whatever the price. Everyone holding the same collateral is forced to do the same. This combination of market and funding liquidity is the core mechanism of most financial crises.

![Leverage spiral loop: prices fall, equity falls, margin calls rise, forced selling pushes prices down further](/diagrams/stage-4/risk-management-in-practice/07-margin-spiral.svg)

### Step 7: Leverage and volatility drag

The Kelly lesson showed that a continuously rebalanced position at leverage $L$ has log growth rate

$$g(L) = r + L(\mu - r) - \tfrac{1}{2}L^2\sigma^2$$

The return term grows like $L$, but the drag grows like $L^2$. Past the Kelly leverage $(\mu - r)/\sigma^2$, more leverage lowers long-run growth, and at twice Kelly growth falls to the risk-free rate. This is why daily-rebalanced leveraged funds can lose money over a year in which their underlying index finished flat: the volatility drag on the leveraged version is much larger.

### Step 8: How desks control leverage

- **Leverage limits** on both gross and net, set by the risk committee and by lenders.
- **Stressed margin**: estimate what margin requirements would be in a crisis, not today, and hold enough unencumbered cash to meet them.
- **Diversified, committed funding**: borrow from several lenders, on terms that can't be changed overnight.
- **Liquidity matching** (from Lesson 5): leverage on illiquid assets is especially dangerous, because you can't sell to meet a margin call.
- **A cash buffer**: most funds that survive crises survive because they had cash when others didn't, and could avoid selling at the bottom.

## Examples

### Example 1: Margin call price

You buy 1,000 shares at \$80 with 60\% initial margin: you put in \$48,000 and borrow \$32,000, so $D = 32$ per share. Maintenance margin is 30\%. Margin call price: $P^* = 32/0.7 \approx 45.71$, i.e. \$45.71, a fall of about 42.9%. At that point your equity is $45.71 - 32 = 13.71$ per share, which is 30% of 45.71, matching the maintenance level. From the initial \$48,000 of equity, you have lost about \$34,290, or 71%.

### Example 2: A haircut spiral

A fund has \$1 billion of equity and holds \$10 billion of bonds financed in repo at a 10% haircut, so it is at the maximum leverage $L = 1/0.10 = 10$. Stress hits:

1. Bond prices fall 3%. The assets are now worth \$9.7 billion; equity falls by \$300 million to \$700 million.
2. Lenders raise the haircut to 20%. Maximum assets are now $0.7/0.20 = 3.5$ billion, i.e. \$3.5 billion.
3. The fund must sell $9.7 - 3.5 = 6.2$ billion of bonds, i.e. \$6.2 billion — almost two-thirds of the portfolio — into a falling market where everyone else holding these bonds faces the same haircut increase.

A 3% price fall, which on its own would be a moderate loss, forced the fund to dump most of its portfolio. If its selling pushes prices down another few percent before it's done, equity falls further and the cycle repeats.

### Example 3: Probability of ruin at different leverage

Simulate one year of daily returns for an asset with 8% expected return, 20% volatility and fat tails (Student-t with 4 degrees of freedom). Buy with leverage $L$ at the start, don't rebalance, and record how often equity is halved or wiped out at any point in the year:

```python
import numpy as np

rng = np.random.default_rng(21)
n_paths, days = 20000, 252
nu = 4
z = rng.standard_t(nu, (n_paths, days)) / np.sqrt(nu / (nu - 2))
r = 0.08 / 252 + 0.20 / np.sqrt(252) * z          # asset: 8% drift, 20% vol, fat tails
price = np.cumprod(1 + r, axis=1)                  # asset price, starts at 1

for L in [1, 2, 4, 8]:
    equity = 1 + L * (price - 1)                   # 1 of equity buys L of asset at t=0
    halved = (equity <= 0.5).any(axis=1)           # lost half the capital at some point
    wiped = (equity <= 0).any(axis=1)              # lost everything
    end = np.where(wiped, 0.0, equity[:, -1])      # a wiped-out fund stays at zero
    print(f"L={L}  P(-50%)={halved.mean():.3f}  P(ruin)={wiped.mean():.3f}  "
          f"mean end={end.mean():.3f}  median end={np.median(end):.3f}")
```

```
L=1  P(-50%)=0.000  P(ruin)=0.000  mean end=1.085  median end=1.064
L=2  P(-50%)=0.085  P(ruin)=0.000  mean end=1.171  median end=1.129
L=4  P(-50%)=0.373  P(ruin)=0.085  mean end=1.338  median end=1.257
L=8  P(-50%)=0.624  P(ruin)=0.373  mean end=1.584  median end=1.244
```

Expected ending equity rises steadily with leverage — which is what makes leverage tempting. But at 4x, there is an 8.5% chance of being wiped out within a year, and at 8x, 37.3%. The median at 8x is already *lower* than at 4x. Notice that $P(\text{ruin})$ at 4x equals $P(-50\%)$ at 2x: both are the event "the asset falls 25% at some point." Leverage doesn't create new events; it lowers the bar for how bad an ordinary event needs to be to finish you. And in practice a margin call would force you out well before equity hit zero.

## Problems

**Problem 1.** A fund has \$200 million of equity, \$500 million of long positions and \$450 million of short positions. Compute its gross and net leverage. If its longs fall 4% and its shorts rise 4% on the same day, what is its return on equity?

**Problem 2.** With 5x leverage and borrowing cost of 4%, what is the return on equity if the asset returns 10%? If it returns −10%? What asset fall wipes out the equity (ignore interest)?

**Problem 3.** A fund at 5x leverage suffers a 12% fall in its assets. What is its loss on equity, and what return does it then need to get back to its starting equity?

**Problem 4.** A repo-financed fund holds \$6 billion of bonds against \$500 million of equity. What haircut is it effectively using if it is at maximum leverage? If the haircut rises to 12.5% with no change in prices, how many bonds must it sell?

**Problem 5.** An asset has expected return 7% and volatility 16%, and borrowing costs zero. Using $g(L) = L\mu - \tfrac{1}{2}L^2\sigma^2$, compute the growth rate at 3x and at 6x leverage, and the Kelly leverage.

## Solutions

**Solution 1.** Gross leverage: $(500 + 450)/200 = 4.75$x. Net leverage: $(500 - 450)/200 = 0.25$x. P&L: longs lose $0.04 \times 500 = 20$, shorts lose $0.04 \times 450 = 18$, a total loss of \$38 million, i.e. $-38/200 = -19\%$ of equity. A fund with net leverage 0.25x lost 19% in a day because its gross leverage was 4.75x and both legs went wrong.

**Solution 2.** $R_E = 5(0.10) - 4(0.04) = 0.50 - 0.16 = 0.34$, i.e. +34%. With −10%: $-0.50 - 0.16 = -0.66$, i.e. −66%. Equity is wiped out by an asset fall of $1/5 = 20\%$.

**Solution 3.** Equity falls $5 \times 12\% = 60\%$. To recover from a 60% drawdown requires $0.60/0.40 = 1.5$, i.e. a 150% gain.

**Solution 4.** Leverage is $6000/500 = 12$x, so the haircut is $1/12 \approx 8.33\%$. At a 12.5% haircut, maximum assets are $500/0.125 = 4000$, i.e. \$4 billion. The fund must sell \$2 billion of bonds — a third of its portfolio — even though prices haven't moved.

**Solution 5.** $\sigma^2 = 0.0256$. At 3x: $3(0.07) - \tfrac{1}{2}(9)(0.0256) = 0.21 - 0.1152 = 0.0948$, i.e. about 9.5% a year. At 6x: $0.42 - \tfrac{1}{2}(36)(0.0256) = 0.42 - 0.4608 = -0.0408$, about −4.1% a year. Kelly leverage: $0.07/0.0256 \approx 2.73$x. Doubling leverage from 3x to 6x turned a healthy growth rate into steady decay, even though the expected arithmetic return doubled.

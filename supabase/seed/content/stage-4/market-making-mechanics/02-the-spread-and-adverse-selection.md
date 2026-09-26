---
title: "The Spread and Adverse Selection"
order: 2
est_minutes: 32
---

## Theory

Lesson 1 listed adverse selection as the biggest cost in a market maker's per-share economics. This lesson derives it. We build a small model, in the spirit of the classic Glosten–Milgrom model, in which the market maker has no inventory costs and no fees at all — and yet it *still* has to quote a spread, purely because some of the people it trades with know more than it does.

### Step 1: The setup — one asset, two possible values

Imagine a stock whose true value $V$ will be revealed tomorrow. It is either low, $V_L = 99$, or high, $V_H = 101$. The market maker does not know which. Its **belief** is a probability $p$ that the value is high; start with $p = 0.5$. Its best guess of the value is the expected value:

$$E[V] = p\,V_H + (1-p)\,V_L = 0.5(101) + 0.5(99) = 100$$

Traders arrive one at a time and each buys or sells one share at the market maker's quotes. There are two kinds of trader:

- **Informed** traders (a fraction $\mu$ of all arrivals) know $V$. If $V = V_H$ they buy; if $V = V_L$ they sell.
- **Uninformed** traders (the other $1 - \mu$) trade for reasons unrelated to $V$ — a pension fund rebalancing, someone raising cash. They buy or sell with probability one half each.

Take $\mu = 0.2$: one trader in five is informed. The market maker cannot tell who is who.

### Step 2: What a buy order tells you

Suppose the market maker quotes an ask and someone buys. Should its belief change? Yes: buys are more likely when the value is high, because every informed trader buys in that state.

Count the chance of a buy in each state:

- If $V = V_H$: informed traders always buy, uninformed buy half the time. $P(\text{buy} \mid V_H) = \mu + \frac{1-\mu}{2} = 0.2 + 0.4 = 0.6$.
- If $V = V_L$: informed traders never buy. $P(\text{buy} \mid V_L) = \frac{1-\mu}{2} = 0.4$.

Now Bayes' rule (Stage 1, Probability) gives the belief *after* seeing a buy:

$$P(V_H \mid \text{buy}) = \frac{p \cdot 0.6}{p \cdot 0.6 + (1-p) \cdot 0.4} = \frac{0.3}{0.3 + 0.2} = 0.6$$

A single buy raises the probability of the high value from 0.5 to 0.6. The order *is* information.

### Step 3: The ask is the expected value given a buy

Here is the key idea. The market maker is competitive, so it makes zero expected profit on each trade (any positive profit would be undercut by a rival). It sets its ask equal to what the stock is worth *conditional on the fact that someone just chose to buy at that price*:

$$\text{ask} = E[V \mid \text{buy}] = V_L + (V_H - V_L)\,P(V_H \mid \text{buy}) = 99 + 2(0.6) = 100.2$$

By symmetry, a sell pushes the belief down to $P(V_H \mid \text{sell}) = 0.4$, so

$$\text{bid} = E[V \mid \text{sell}] = 99 + 2(0.4) = 99.8$$

The spread is 0.4 even though the market maker has no costs of any kind. It is a pure **adverse-selection** spread: the price of trading with people who might know more.

### Step 4: The general formula when beliefs are balanced

Redo Step 3 with a general $\mu$ and $p = 0.5$. Then $P(V_H \mid \text{buy}) = \frac{1+\mu}{2}$, so

$$\text{ask} = \bar V + \frac{\mu}{2}(V_H - V_L), \qquad \text{bid} = \bar V - \frac{\mu}{2}(V_H - V_L)$$

where $\bar V = 100$ is the mid. The spread is

$$\text{ask} - \text{bid} = \mu\,(V_H - V_L)$$

Two clean predictions a desk sees every day:

- **More informed traders, wider spread.** Spreads widen before earnings announcements and around macro data releases, when the share of informed flow jumps.
- **More uncertainty, wider spread.** A bigger $V_H - V_L$ (more at stake) widens the spread proportionally. Small biotech stocks awaiting a trial result have wide spreads for this reason.

If $\mu \to 1$, the spread becomes the whole range $V_H - V_L$ and nobody sensible trades: the market breaks down. Market makers exist only because there is enough uninformed flow to pay for the informed flow.

### Step 5: Check the zero-profit logic

Why does this spread exactly break even? Condition on a buy at 100.2. Given a buy, the chance the buyer is informed is $\mu \cdot 0.5 / 0.5 = 0.2$.

- Against an informed buyer, $V = 101$ for sure: the market maker loses $101 - 100.2 = 0.8$.
- Against an uninformed buyer, $V$ is still 100 on average: it gains $100.2 - 100 = 0.2$.

Expected profit: $0.2 \times (-0.8) + 0.8 \times 0.2 = -0.16 + 0.16 = 0$. The uninformed traders pay the spread, and that money is passed straight through to the informed traders. The market maker is just the pipe. This is the deep reason large, slow, uninformed flow (retail orders, index rebalances) is so valuable to market makers: it is where the spread income actually comes from.

### Step 6: Learning over time — prices converge to the truth

After each trade the market maker updates $p$ and requotes. A convenient way to see the updating: each buy multiplies the **odds** $p/(1-p)$ by $0.6/0.4 = 1.5$, and each sell divides them by 1.5. So the belief depends only on the net number of buys minus sells. After a net of 4 buys, the odds are $1.5^4 \approx 5.06$, so $p \approx 0.835$.

If the true value is high, informed traders keep buying, net buys drift upward, and $p \to 1$. Quotes converge to 101 and the spread shrinks toward zero, because once the market maker is nearly sure, there is little left to be adversely selected on. This is **price discovery** (Stage 2, Market Microstructure) derived from a model: the order flow itself carries the private information into the price.

For a trader, three lessons follow. Your order moves the market's beliefs, so large orders move prices even without "impact" in a mechanical sense. Quotes should react to flow, not just to trades elsewhere. And after a one-sided run of fills, your fills themselves are evidence that the price should move against you — the core of the flow-toxicity measures in Lesson 5.

## Examples

### Example 1: Unbalanced beliefs

Keep $V_L = 99$, $V_H = 101$, $\mu = 0.2$, but let the market maker already believe $p = 0.7$. Then $P(\text{buy}) = 0.7(0.6) + 0.3(0.4) = 0.54$ and

$$P(V_H \mid \text{buy}) = \frac{0.42}{0.54} \approx 0.7778, \qquad \text{ask} \approx 99 + 2(0.7778) = 100.556$$

$$P(V_H \mid \text{sell}) = \frac{0.7(0.4)}{0.46} = \frac{0.28}{0.46} \approx 0.6087, \qquad \text{bid} \approx 99 + 2(0.6087) = 100.217$$

The unconditional value is $E[V] = 100.4$. Notice the quotes are *not* symmetric around it: the ask is about 0.156 above, the bid about 0.183 below. The spread, about 0.338, is narrower than at $p = 0.5$ because the market maker is already more certain.

### Example 2: Simulating the learning process

The true value is high. The market maker starts at $p = 0.5$ and updates by Bayes' rule after every trade.

```python
import numpy as np

V_L, V_H = 99.0, 101.0
mu = 0.2          # fraction of traders who are informed
p = 0.5           # market maker's belief that V = V_H
true_V = V_H      # the truth, unknown to the market maker

rng = np.random.default_rng(3)
for t in range(61):
    pb_H = mu + (1 - mu) / 2          # P(buy | V_H)
    pb_L = (1 - mu) / 2               # P(buy | V_L)
    p_buy = p * pb_H + (1 - p) * pb_L
    p_H_given_buy = p * pb_H / p_buy
    p_H_given_sell = p * (1 - pb_H) / (1 - p_buy)
    ask = V_L + (V_H - V_L) * p_H_given_buy
    bid = V_L + (V_H - V_L) * p_H_given_sell
    if t % 10 == 0:
        print(f"trade {t:>2}: P(V_H)={p:.3f}  bid={bid:.3f}  ask={ask:.3f}  spread={ask - bid:.3f}")

    informed = rng.random() < mu
    buy = (true_V == V_H) if informed else (rng.random() < 0.5)
    p = p_H_given_buy if buy else p_H_given_sell
```

```
trade  0: P(V_H)=0.500  bid=99.800  ask=100.200  spread=0.400
trade 10: P(V_H)=0.500  bid=99.800  ask=100.200  spread=0.400
trade 20: P(V_H)=0.835  bid=100.543  ask=100.767  spread=0.224
trade 30: P(V_H)=0.919  bid=100.767  ask=100.889  spread=0.122
trade 40: P(V_H)=0.835  bid=100.543  ask=100.767  spread=0.224
trade 50: P(V_H)=0.962  bid=100.889  ask=100.949  spread=0.060
trade 60: P(V_H)=0.992  bid=100.977  ask=100.990  spread=0.013
```

The path is noisy — after 10 trades the net count happens to be zero, and between trades 30 and 40 a run of uninformed sells pulls the belief back — but the drift is unmistakable. By trade 60 the quotes are within about 0.02 of the true value 101 and the spread has almost vanished. Every belief on the path is a power of 1.5 in odds form: 0.835 is a net 4 buys, 0.919 is a net 6 ($1.5^6/(1+1.5^6) \approx 0.919$), and 0.992 is a net 12.

![Bid and ask stepping with each trade and closing in on the true value of 101, with the spread shrinking from 0.40 to 0.013](/diagrams/stage-4/market-making-mechanics/02-quotes-converge.svg)

### Example 3: Who pays whom

With $p = 0.5$ and $\mu = 0.2$, take 100 trades. On average 20 are informed and 80 uninformed. Each uninformed trade pays the market maker 0.2 (half the spread) relative to the expected value, a total of $80 \times 0.2 = 16$. Each informed trade costs the market maker $1 - 0.2 = 0.8$, a total of $20 \times 0.8 = 16$. Net zero. The spread is a transfer from uninformed to informed traders, collected and paid out by the market maker. (This is the first-trade picture; as beliefs update, per-trade amounts shrink, but the transfer logic is the same.)

## Problems

**Problem 1.** $V_L = 48$, $V_H = 52$, $p = 0.5$, and 30% of traders are informed. Compute the bid, the ask and the spread.

**Problem 2.** For the setup in Problem 1, verify that the market maker's expected profit on a buy at the ask is zero.

**Problem 3.** With $V_L = 99$, $V_H = 101$, $\mu = 0.2$ and starting belief $p = 0.5$, the first four trades are buy, buy, sell, buy. What is the market maker's belief after these trades, and what bid and ask does it quote for the fifth trade?

**Problem 4.** In the Step 4 formula, what happens to the spread as $\mu \to 0$? As $\mu \to 1$? Interpret both limits in terms of real markets.

**Problem 5.** An uninformed pension fund must sell 1 share in this market (with $p = 0.5$, $V_L = 99$, $V_H = 101$, $\mu = 0.2$). What is its expected cost relative to the fair value $E[V]$? If the informed fraction doubles to 0.4, how does this cost change?

## Solutions

**Solution 1.** With $p = 0.5$, $P(V_H \mid \text{buy}) = (1 + 0.3)/2 = 0.65$ and $P(V_H \mid \text{sell}) = 0.35$. Ask $= 48 + 4(0.65) = 50.6$, bid $= 48 + 4(0.35) = 49.4$. Spread $= 1.2$, which matches $\mu(V_H - V_L) = 0.3 \times 4$.

**Solution 2.** Given a buy, the chance the buyer is informed is $\mu \cdot P(V_H) / P(\text{buy}) = 0.3 \times 0.5 / 0.5 = 0.3$. Against an informed buyer the value is 52, so the market maker loses $52 - 50.6 = 1.4$. Against an uninformed buyer the expected value is 50, so it gains $50.6 - 50 = 0.6$. Expected profit: $0.3(-1.4) + 0.7(0.6) = -0.42 + 0.42 = 0$.

**Solution 3.** Each buy multiplies the odds by 1.5 and each sell divides by 1.5. Net buys $= 3 - 1 = 2$, so the odds are $1.5^2 = 2.25$ and $p = 2.25/3.25 \approx 0.6923$.

For the next quotes, a buy would raise the odds to $2.25 \times 1.5 = 3.375$, so $P(V_H \mid \text{buy}) = 3.375/4.375 \approx 0.7714$ and the ask is $99 + 2(0.7714) \approx 100.543$. A sell would lower the odds to $1.5$, so $P(V_H \mid \text{sell}) = 0.6$ and the bid is $99 + 2(0.6) = 100.2$.

**Solution 4.** As $\mu \to 0$ the spread goes to zero: with no informed traders there is nothing to be adversely selected on, and in this cost-free model the market maker can quote at the expected value. Real markets never reach zero because of inventory and processing costs. As $\mu \to 1$ the spread approaches $V_H - V_L$: the bid is the lowest possible value and the ask the highest, so no uninformed trader would ever trade. Trading dries up — a model of how markets freeze when everyone suspects the other side knows more (for example, in some credit markets in 2008).

**Solution 5.** The fund sells at the bid, $100 - 0.1 \times 2 = 99.8$, while the expected value is 100, so its expected cost is 0.2 (half the spread). With $\mu = 0.4$ the bid becomes $100 - 0.2 \times 2 = 99.6$ and the cost doubles to 0.4. Uninformed traders bear the full cost of other people's information, which is why large asset managers work hard to hide their orders (the Execution Algorithms module) and why venues that attract mostly uninformed flow can offer tighter spreads.

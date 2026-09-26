---
title: "Finance and Options Questions"
order: 11
est_minutes: 40
---

## Theory

Many trading firms say "no finance knowledge required", and they mean it for entry-level puzzles. But options market makers, bank strats desks and derivatives-focused hedge funds will test whether you understand how derivatives are priced, and everyone is impressed by a candidate who can reason about options cleanly. The good news: interviewers rarely want you to derive Black-Scholes. They want no-arbitrage reasoning, correct signs, and fast approximations. This lesson collects the ideas that come up most, each with a number first. It draws on Stage 2's No-Arbitrage and Pricing Logic and Options, Greeks and Volatility modules.

### Step 1: No-arbitrage is the master argument

An **arbitrage** is a strategy that costs nothing (or less than nothing) today and can never lose money, with some chance of making money. In liquid markets, prices must adjust so that arbitrages don't persist. Almost every pricing question in an interview can be answered with: "if the price were different, here's how I'd make free money, so it can't be".

The method: find two portfolios with the **same payoff in every future state**. They must have the same price today. If they don't, buy the cheap one and sell the expensive one.

### Step 2: Forward prices from cost of carry

A **forward** is an agreement to buy an asset at a fixed price $F$ on a future date $T$. Build the same payoff another way: borrow $S$ today, buy the stock, hold it to $T$. You own the stock at $T$ and owe $S e^{rT}$, where $r$ is the continuously compounded interest rate. If the stock pays a continuous dividend yield $q$, the dividends you receive reduce what you need. So

$$F = S e^{(r - q)T}.$$

Number first. $S = 100$, $r = 5\%$, $q = 2\%$, $T = 1$: $F = 100 e^{0.03} \approx 103.05$. If a dealer quoted a forward at 105, you would sell the forward, borrow to buy the stock and collect about $105 - 103.05 = 1.95$ at expiry, risk-free (ignoring costs).

### Step 3: Put-call parity

A **European call** with strike $K$ pays $\max(S_T - K, 0)$ at expiry; a **European put** pays $\max(K - S_T, 0)$. Long a call and short a put pays $S_T - K$ in every state: exactly the payoff of a forward bought at $K$. So

$$C - P = S - K e^{-rT}$$

for a non-dividend-paying stock. This is **put-call parity**, and it's the single most asked options formula in interviews. It holds regardless of the model or volatility, because it's pure no-arbitrage.

Number first. $S = 100$, $K = 100$, $r = 0$: $C - P = 0$, so at-the-money call and put have the same price. With $r > 0$ the call is worth more than the put, because $K e^{-rT} < K$.

### Step 4: Price bounds and shape in the strike

Without any model, no-arbitrage tells you:

- $C \le S$: a call can never be worth more than the stock it lets you buy.
- $C \ge \max(S - K e^{-rT}, 0)$: a call is worth at least its discounted intrinsic value.
- Call prices **fall** as the strike rises, and by no more than the strike difference (times the discount factor).
- Call prices are **convex** in the strike: a butterfly spread (long one $K - h$ call, short two $K$ calls, long one $K + h$ call) never pays negative, so it must cost at least zero.

Any price violating one of these is an arbitrage, and interviewers love asking you to find it.

![Call price vs strike falling and convex, between the upper bound C = S and the lower bound max(S − K, 0)](/diagrams/stage-7/quant-interview-mastery/11-call-vs-strike.svg)

### Step 5: The Greeks and their signs

The **Greeks** measure how an option's price responds to inputs (see Stage 2's lessons on each Greek):

| Greek | Meaning | Long call | Long put |
|---|---|---|---|
| Delta | change in price per 1 move in $S$ | 0 to 1 | $-1$ to 0 |
| Gamma | change in delta per 1 move in $S$ | positive | positive |
| Vega | change per 1 vol point | positive | positive |
| Theta | change per day passing | usually negative | usually negative |

Three facts come up often. An at-the-money call's delta is roughly 0.5 (a little above). Gamma is largest for at-the-money options and grows as expiry approaches. By parity, call delta minus put delta equals 1 (same strike and expiry).

### Step 6: The at-the-money approximation

For an at-the-money option with zero interest rate, Black-Scholes simplifies to approximately

$$C \approx P \approx 0.4\, S\, \sigma \sqrt{T},$$

where $\sigma$ is annualised volatility and $T$ is in years. The 0.4 is $1/\sqrt{2\pi} \approx 0.399$. A **straddle** (a call plus a put at the same strike) is then worth about $0.8\, S\, \sigma \sqrt{T}$, which is also the expected absolute move of the stock over the period.

Number first. $S = 100$, $\sigma = 20\%$, $T = 0.25$ (three months): $0.4 \times 100 \times 0.2 \times 0.5 = 4.0$. The exact Black-Scholes value is 3.99. This approximation is what options traders use in their heads all day.

### Step 7: Digitals are call spreads, and vol means convexity

A **digital call** pays 1 if $S_T > K$ and 0 otherwise. A tight call spread approximates it: long a call at $K - h$, short a call at $K + h$, scaled by $\frac{1}{2h}$, pays about 1 above $K$ and 0 below. So the digital's price is approximately

$$\frac{C(K - h) - C(K + h)}{2h} \approx -\frac{\partial C}{\partial K}.$$

In Black-Scholes this equals $e^{-rT} N(d_2)$, the discounted risk-neutral probability of finishing in the money.

Why do options gain value when volatility rises? Because the payoff is **convex** (Lesson 4, Step 5): extra volatility adds more upside than downside, since losses are capped at zero. That's Jensen's inequality. A long-gamma position earns about $\frac{1}{2}\Gamma (\Delta S)^2$ from each move, and pays theta for the privilege. Whether a delta-hedged option makes money depends on whether realised volatility beats the implied volatility you paid.

### Step 8: How to answer options questions

1. **State the no-arbitrage or payoff argument** before any formula.
2. **Use a quick approximation** (0.4 rule, parity, call spread) to get a number.
3. **Sanity-check signs and bounds.**
4. **Say what model assumption, if any, you used.** Parity and bounds need none; the 0.4 rule assumes Black-Scholes with small rates.

## Examples

### Example 1: Spotting a parity violation

Question: "Stock at 100, no dividends, zero rates. The 100-strike call is 6 and the 100-strike put is 4.5, same expiry. What do you do?"

**Model thought process.** "Parity says $C - P = S - K = 0$. Here $C - P = 1.5$, so the call is rich relative to the put. Sell the call, buy the put, buy the stock. Cash in today: $6 - 4.5 - 100 = -98.5$, so I borrow 98.5 at zero rate. At expiry, the short call plus long put pays $-(S_T - 100)$, and the stock is worth $S_T$, so I hold exactly 100, repay 98.5, keep 1.5 in every state." Arbitrage profit: 1.5 per unit.

### Example 2: A price in your head

Question: "Roughly what's a one-year at-the-money call on a 50 stock with 30% vol, zero rates?"

**Model thought process.** "$0.4 \times 50 \times 0.3 \times 1 = 6.0$." The exact Black-Scholes value is about 5.96. Then offer the follow-ups: "The put is also about 6 by parity since rates are zero. The straddle is about 12, which is roughly the expected absolute move of the stock over the year."

### Example 3: Greeks as intuition

Question: "What happens to the gamma of an at-the-money option as expiry approaches? And a deep out-of-the-money option?"

**Model thought process.** "At the money, gamma grows as expiry approaches: with little time left, a small move decides whether the option finishes in or out of the money, so delta swings between near 0 and near 1 quickly. Deep out of the money, gamma shrinks towards zero: with little time left, the option will almost surely expire worthless, and delta stays near 0." This is why options market makers worry about at-the-money options on expiry day (pin risk, see Stage 4's Options Market Making).

## Problems

**Problem 1.** A non-dividend stock trades at 102. A European call with strike 100 costs 10. (a) With zero rates, what must the same-expiry put cost? (b) With $r = 5\%$ continuously compounded and one year to expiry?

**Problem 2.** Estimate the price of a one-year at-the-money call on a stock at 50 with 30% volatility and zero rates. Also give the straddle price.

**Problem 3.** A stock is at 100 with 20% implied volatility. Estimate the price of a one-year at-the-money straddle, and interpret the number.

**Problem 4.** With the stock at 100, three-month calls struck at 99 and 101 cost 4.49 and 3.53. Estimate the price of a digital call paying 1 if the stock finishes above 100. What does that number represent?

**Problem 5.** $S = 100$, $r = 5\%$, dividend yield $q = 2\%$, one year. (a) What's the fair forward price? (b) A dealer offers to enter a forward at 105. Describe the arbitrage and its profit at expiry.

**Problem 6.** Stock at 100, zero rates, no dividends. (a) A 90-strike call is offered at 8. Is there an arbitrage? (b) A 100-strike call is bid at 101. Is there an arbitrage? Describe each trade.

## Solutions

**Solution 1.** (a) $P = C - S + K = 10 - 102 + 100 = 8$. (b) $P = C - S + K e^{-rT} = 10 - 102 + 100 e^{-0.05} = 10 - 102 + 95.12 = 3.12$. Higher rates make the put cheaper relative to the call, because the call holder effectively delays paying the strike.

**Solution 2.** $C \approx 0.4 \times 50 \times 0.30 \times 1 = 6.0$ (exact Black-Scholes: about 5.96). With zero rates, parity gives the put the same value, so the straddle is about $12$.

**Solution 3.** $0.8 \times 100 \times 0.20 \times 1 = 16$. The exact Black-Scholes value is about 15.93. Interpretation: the straddle pays $|S_T - 100|$, so its price is the market's estimate (under the pricing model) of the expected absolute move over the year, about 16 points or 16%. If you think the stock will move more than that on average, buy the straddle; less, sell it.

**Solution 4.** Call spread with $h = 1$: $\frac{4.49 - 3.53}{2} = \frac{0.96}{2} = 0.48$. With zero rates this approximates $N(d_2)$, the risk-neutral probability that the stock finishes above 100. It's a little under 0.5 because, under lognormal dynamics with zero drift in price, the median final price is slightly below today's price. (Black-Scholes gives $N(d_2) \approx 0.480$.)

**Solution 5.** (a) $F = 100 e^{(0.05 - 0.02)} = 100 e^{0.03} \approx 103.05$. (b) The forward at 105 is too expensive. Sell the forward at 105. Borrow about 98.02 and buy $e^{-0.02} \approx 0.9802$ shares, reinvesting every dividend in more shares, so you hold exactly one share at expiry. At expiry, deliver one share for 105 and repay the loan: $98.02 e^{0.05} \approx 103.05$. Profit $\approx 105 - 103.05 = 1.95$, whatever the stock does.

**Solution 6.** (a) Intrinsic value is $100 - 90 = 10 > 8$, so the call is below its lower bound. Buy the call for 8 and short the stock for 100: you receive 92. At expiry, if $S_T > 90$ exercise, buy the stock at 90 and close the short: you keep $92 - 90 = 2$. If $S_T \le 90$, buy the stock at $S_T$ to close the short: you keep $92 - S_T \ge 2$. At least 2 in every state. (b) A call can never be worth more than the stock. Sell the call at 101 and buy the stock at 100: you receive 1. At expiry, if exercised you deliver the stock and receive 100 more; if not, you still own the stock. Either way you never lose, and you keep at least 1.

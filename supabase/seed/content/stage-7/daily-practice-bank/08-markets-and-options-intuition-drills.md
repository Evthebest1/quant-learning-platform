---
title: "Markets and Options Intuition Drills"
order: 8
est_minutes: 25
---

## Theory

Trading interviews check that you can reason about prices quickly: "What move is the market pricing? Is this quote arbitrageable? Which way does this position make money?" None of it needs a full Black-Scholes calculation — a few shortcuts cover most questions. This drill set collects them (full treatment in No-Arbitrage & Pricing Logic and Options, Greeks & Volatility).

### Step 1: The rule of 16 — from annual to daily volatility

Volatility scales with the square root of time, and $\sqrt{252} \approx 15.9 \approx 16$. So

$$\text{daily move} \approx \frac{\text{annual volatility}}{16}.$$

A stock with 32% annual volatility typically moves about 2% a day. For a week, use $\sqrt{5/252} \approx 0.14$, i.e. roughly annual volatility divided by 7.

### Step 2: The at-the-money straddle shortcut

A **straddle** is a call plus a put with the same strike and expiry; it pays the absolute size of the move. For an **at-the-money** (ATM) straddle — strike equal to the current price $S$ — with little interest-rate effect,

$$\text{straddle} \approx 0.8 \, S \, \sigma \sqrt{T},$$

where $\sigma$ is annual implied volatility and $T$ is time in years. (0.8 comes from $\sqrt{2/\pi} \approx 0.798$, the expected absolute value of a standard normal.) A single ATM call or put is about half: $0.4 \, S \, \sigma \sqrt{T}$. Read backwards, the straddle price divided by $S$ is roughly the **expected absolute move** the market is pricing to expiry.

### Step 3: Put-call parity

For European options with the same strike $K$ and expiry $T$ on a non-dividend stock, with interest rate $r$:

$$C - P = S - K e^{-rT}.$$

Long a call and short a put is the same as owning a forward, so the two sides must match or there's an arbitrage. With $r \approx 0$ and $K = S$, the call and put have equal prices.

### Step 4: Forward prices by cost of carry

The fair forward price is the spot price grown at the cost of financing, minus any income the holder receives:

$$F = S e^{(r - q)T},$$

where $q$ is the dividend yield. Higher rates push forwards up; higher dividends push them down.

### Step 5: Delta signs and hedging

**Delta** is the change in an option's value for a 1-unit move in the underlying. Long calls have delta between 0 and 1; long puts between −1 and 0; ATM options are close to ±0.5. Selling an option flips the sign. Listed equity options usually cover 100 shares, so position delta in shares is

$$\text{contracts} \times 100 \times \delta.$$

To **delta hedge**, trade the underlying to bring total delta to zero.

### Step 6: No-arbitrage bounds

Some prices are impossible regardless of any model:

- A call can't be worth more than the stock; a put can't be worth more than the strike.
- A **call spread** (long the $K_1$ call, short the $K_2$ call, $K_1 < K_2$) pays between 0 and $K_2 - K_1$, so its price must lie between 0 and $K_2 - K_1$ (discounted).
- Call prices fall as the strike rises; put prices rise.

If a quote breaks one of these, you can lock in a riskless profit — the interviewer will want you to name the trade.

## Examples

### Example 1: Rule of 16

An index has implied volatility of 24%. The market is pricing a typical daily move of about $24/16 = 1.5\%$. If the index has been moving 3% a day, realized volatility is running near $3 \times 16 = 48\%$, double what options imply — options look cheap relative to recent moves.

### Example 2: Straddle from volatility

Stock at 50, implied volatility 40%, 3 months to expiry. ATM straddle $\approx 0.8 \times 50 \times 0.40 \times \sqrt{0.25} = 0.8 \times 50 \times 0.40 \times 0.5 = 8$. The ATM call alone is about 4.

### Example 3: Quick parity with zero rates

With $r = 0$, a 100-strike call trades at 7 and the stock at 103. Parity: $P = C - S + K = 7 - 103 + 100 = 4$. If the put is quoted at 5, it's rich: sell the put, buy the call, short the stock, for a riskless 1.

## Problems

**Problem 1.** A stock trades at 100 with implied volatility 32%. (a) What is the typical daily move? (b) Estimate the price of a 1-week (5 trading days) ATM straddle.

**Problem 2.** Stock at 100, strike 95, interest rate 4% (continuously compounded), 6 months to expiry, no dividends. The European call trades at 9.50. What must the European put be worth?

**Problem 3.** You are long 10 call contracts with delta 0.4 and short 5 put contracts with delta −0.3 (each contract covers 100 shares). What is your total delta in shares, and what stock trade makes you delta-neutral?

**Problem 4.** A stock trades at 50. The interest rate is 3% and the dividend yield is 1%, both continuously compounded. What is the fair 2-year forward price? What trade would you do if the forward traded at 51?

**Problem 5.** Before earnings, a stock trades at 120 and the ATM straddle expiring just after the announcement costs 6. (a) What absolute move is the market pricing, in percent? (b) What are the breakeven prices at expiry for a straddle buyer? (c) Roughly what one-standard-deviation move does this imply?

**Problem 6.** With interest rates near zero, a dealer quotes the 100/105 call spread at 5.30. Is there an arbitrage? If so, describe the trade and the minimum profit.

## Solutions

**Solution 1.** (a) $32\% / 16 = 2\%$ per day. (b) $0.8 \times 100 \times 0.32 \times \sqrt{5/252} \approx 0.8 \times 100 \times 0.32 \times 0.1409 \approx 3.61$. A quick version: weekly move $\approx 32\%/7 \approx 4.6\%$, times $0.8 \times 100$, about 3.7.

**Solution 2.** $K e^{-rT} = 95 e^{-0.02} \approx 93.12$. Parity: $P = C - S + K e^{-rT} = 9.50 - 100 + 93.12 = 2.62$.

**Solution 3.** Calls: $10 \times 100 \times 0.4 = +400$. Short puts: selling a put with delta −0.3 gives $+0.3$ per share-equivalent, so $5 \times 100 \times 0.3 = +150$. Total $+550$ shares. Sell 550 shares of stock to be delta-neutral.

**Solution 4.** $F = 50 e^{(0.03 - 0.01) \times 2} = 50 e^{0.04} \approx 52.04$. At 51 the forward is cheap: buy the forward at 51, short the stock at 50 (paying its dividends to the lender) and invest the proceeds at 3%. At expiry, take delivery at 51 and return the borrowed stock. The short-and-invest leg is worth about 52.04 in expiry money, so you lock in about $52.04 - 51 = 1.04$ per share.

**Solution 5.** (a) $6 / 120 = 5\%$ — the market expects an average absolute move of about 5%. (b) The buyer profits if the stock ends below $120 - 6 = 114$ or above $120 + 6 = 126$.

![V-shaped straddle P&L at expiry: a loss of 6 at 120, crossing zero at breakevens 114 and 126](/diagrams/stage-7/daily-practice-bank/08-straddle-breakevens.svg)

(c) Since expected absolute move $\approx 0.8$ times the standard deviation, the implied one-standard-deviation move is about $5\% / 0.8 = 6.25\%$, i.e. about 7.5 in price.

**Solution 6.** Yes. The spread's payoff at expiry is at most $105 - 100 = 5$, so with zero rates it can't be worth more than 5. Sell the spread at 5.30 (sell the 100 call, buy the 105 call). At expiry you pay out between 0 and 5, so you keep at least $5.30 - 5 = 0.30$ per spread.

![Short call spread P&L at expiry: 5.30 below 100, sloping down between 100 and 105, flat at +0.30 above 105, never below zero](/diagrams/stage-7/daily-practice-bank/08-call-spread-arbitrage.svg)

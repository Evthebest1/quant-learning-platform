---
title: "Log Returns vs. Simple Returns"
topic_tag: "math-stats"
---

Open any quant research notebook and you will see returns computed in one of two ways: as a percentage change, or as the difference of logarithms of prices. Beginners often assume these are two names for the same thing. For small moves they almost are. For anything else they behave very differently, and using the wrong one in the wrong place produces quietly wrong answers. The rule is short: **simple returns add across assets, log returns add across time.** This article explains why, with numbers you can check by hand.

## Two definitions

Suppose a price moves from $P_0$ to $P_1$.

The **simple return** (also called the arithmetic or percentage return) is the one everyone knows:

$$
R = \frac{P_1 - P_0}{P_0} = \frac{P_1}{P_0} - 1.
$$

The **log return** (or continuously compounded return) is

$$
r = \ln\left(\frac{P_1}{P_0}\right) = \ln(1 + R).
$$

The two are linked by $r = \ln(1+R)$ and $R = e^r - 1$. Given one, you can always recover the other, so no information is lost. The question is only which one makes the arithmetic you need easy and correct.

## Small moves: nearly identical

For small returns, $\ln(1+R) \approx R$. The approximation comes from the Taylor series $\ln(1+R) = R - R^2/2 + R^3/3 - \dots$, and when $R$ is small the squared term is tiny.

- A simple return of 1% is a log return of about 0.995%.
- A simple return of 10% is a log return of about 9.53%.
- A simple return of −30% is a log return of about −35.7%.

Daily stock returns are usually a few percent at most, so on a single day the two measures differ by very little. The difference grows fast as moves get larger, and it always goes the same way: the log return is *below* the simple return, because of that $-R^2/2$ term.

## Across time: log returns add

Take a hypothetical stock at \$100 that rises to \$110 on day one and falls to \$99 on day two.

Simple returns: day one is $+10\%$, day two is $(99 - 110)/110 = -10\%$. Add them and you get 0%. But the stock went from \$100 to \$99, a loss of 1%. Simple returns do not add over time; they *multiply*:

$$
(1 + R_1)(1 + R_2) - 1 = 1.10 \times 0.90 - 1 = -0.01.
$$

Log returns: day one is $\ln(1.10) \approx 0.0953$, day two is $\ln(0.90) \approx -0.1054$. Their sum is $-0.0101$, and $e^{-0.0101} - 1 \approx -0.01$. Exactly right. This is not luck. It is the defining property of the logarithm:

$$
\ln\frac{P_2}{P_0} = \ln\frac{P_2}{P_1} + \ln\frac{P_1}{P_0}.
$$

The log return over any long period is just the sum of the log returns over the sub-periods. That makes a lot of work much easier:

- **Aggregating.** A year's log return is the sum of its daily log returns. If the average daily log return is 0.0004 over 252 trading days, the annual log return is $252 \times 0.0004 = 0.1008$, which corresponds to a simple return of $e^{0.1008} - 1 \approx 10.6\%$.
- **Statistics.** Sums of many random pieces are what the central limit theorem is about, so modelling multi-period log returns as roughly normal is natural. Multi-period simple returns are products, which are much messier.
- **Symmetry.** A move from \$100 to \$200 and back to \$100 is $+100\%$ then $-50\%$ in simple terms, an "average" of $+25\%$ for a round trip that made nothing. In log terms it is $+0.693$ then $-0.693$, which averages to exactly zero. Log returns treat an up move and the move that undoes it as equal and opposite.
- **No impossible values.** A simple return can never go below $-100\%$, but a normal distribution fitted to simple returns will happily put probability there. Log returns range over the whole number line, so a normal model for them never implies a negative price.

## Across assets: simple returns add

Now a portfolio. You put half your money in asset A and half in asset B. Over a month, A gains 20% and B loses 20%.

With simple returns, the portfolio return is the weighted average of the asset returns:

$$
R_p = w_A R_A + w_B R_B = 0.5 \times 0.20 + 0.5 \times (-0.20) = 0.
$$

Check it with money: \$50 becomes \$60, \$50 becomes \$40, total \$100. Correct: the portfolio is flat.

Try the same with log returns: $\ln(1.2) \approx 0.1823$ and $\ln(0.8) \approx -0.2231$. Their weighted average is $-0.0204$, which would say the portfolio lost about 2%. It did not. The portfolio's actual log return is $\ln(1) = 0$. **Log returns do not average across assets.** The reason is the mirror image of before: portfolio value is a *sum* of positions, and the log of a sum is not the sum of logs.

So in practice:

- To compute a portfolio's return for one period, use simple returns and weights.
- To chain a single asset's or portfolio's returns over many periods, use log returns (or multiply gross simple returns, which is the same thing).

A common workflow is to compute the portfolio's simple return each day from simple asset returns, convert that daily number to a log return, and then sum across days.

## The link to volatility drag

There is one more reason log returns matter. The average log return per period is the growth rate your money actually compounds at. As the volatility drag article shows, for simple returns with mean $\mu$ and volatility $\sigma$,

$$
\mathbb{E}[r] \approx \mu - \frac{\sigma^2}{2}.
$$

So the mean of log returns is automatically "net of drag." If you report the average of simple returns you describe the expected return for a single period; if you report the average of log returns you describe the compounding rate. Both are useful, but they answer different questions, and mixing them up across a report or a backtest is a classic mistake.

## Common pitfalls

- **Summing simple returns over time** to get a cumulative return. It overstates the result whenever returns vary, sometimes by a lot over long periods.
- **Averaging log returns across assets** to get a portfolio return. It understates the portfolio's return.
- **Mixing conventions.** A risk model estimated on log returns and a PnL report computed from simple returns will not reconcile on volatile days. Pick one per purpose and label it.
- **Forgetting the conversion at the end.** Investors and managers think in simple returns. A log return of $0.10$ is a gain of about 10.5%, not 10%. Convert before presenting.

## Takeaways

- Simple return $R = P_1/P_0 - 1$; log return $r = \ln(P_1/P_0) = \ln(1 + R)$; convert with $R = e^r - 1$.
- For small moves they are almost equal; the log return is always the smaller of the two.
- Log returns add across time, which makes aggregation and statistical modelling clean.
- Simple returns add across assets (weighted), which makes portfolio returns clean.
- The mean log return is the compounding rate, roughly the mean simple return minus $\sigma^2/2$.

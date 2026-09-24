---
title: "Square-Root-of-Time Scaling and When It Breaks"
topic_tag: "math-stats"
---

A trader tells you a stock has 1% daily volatility. What is its annual volatility? Almost everyone in finance answers instantly: multiply by the square root of 252, and you get about 16%. This rule, **square-root-of-time scaling**, is used everywhere: annualizing volatility, scaling risk limits, pricing options, converting Sharpe ratios. It is also built on assumptions that often fail. Knowing when it breaks is worth more than knowing the rule.

## Why the square root?

Start with what adds up over time: **variance**, not volatility.

If daily returns $r_1, r_2, \dots, r_n$ are independent and each has variance $\sigma^2$, then the variance of their sum (the $n$-day return, using log returns) is

$$
\text{Var}(r_1 + r_2 + \cdots + r_n) = n\sigma^2.
$$

Take the square root to get volatility back:

$$
\sigma_n = \sigma\sqrt{n}.
$$

Intuition: independent random moves partially cancel. Some days are up, some are down, so the total wanders away from zero much more slowly than $n$ times a typical day. If every day moved the same direction, the total would grow like $n$. Because they're independent, it grows like $\sqrt{n}$.

With 1% daily volatility:

- Monthly (21 trading days): $0.01 \times \sqrt{21} \approx 4.6\%$.
- Annual (252 trading days): $0.01 \times \sqrt{252} \approx 15.9\%$.

The same logic, applied to expected returns (which scale like $n$) versus volatility (which scales like $\sqrt{n}$), is why the Sharpe ratio scales like $\sqrt{n}$: a daily Sharpe of 0.1 becomes roughly $0.1 \times \sqrt{252} \approx 1.6$ annually.

## Break 1: returns are autocorrelated

The derivation assumed independence. If today's return is correlated with yesterday's, the cross terms in the variance no longer vanish. The general formula for the $n$-day variance is

$$
\text{Var}\Big(\sum_{t=1}^{n} r_t\Big) = n\sigma^2 \left(1 + 2\sum_{k=1}^{n-1}\Big(1 - \frac{k}{n}\Big)\rho_k\right),
$$

where $\rho_k$ is the autocorrelation at lag $k$. The term in brackets is called the **variance ratio**. It equals 1 when returns are independent.

Worked number: suppose daily returns (hypothetically) follow a process with lag-one autocorrelation $\rho_1 = 0.1$ that decays geometrically ($\rho_k = 0.1^k$). Over a long horizon, the variance ratio approaches $(1 + 0.1)/(1 - 0.1) \approx 1.22$. Then

$$
\sigma_{\text{annual}} \approx 0.01 \times \sqrt{252 \times 1.22} \approx 17.5\%,
$$

not 15.9%. A simulation of 20,000 such hypothetical years gives an annual volatility of about 17.4%, confirming it. With *negative* autocorrelation of −0.1, the annual figure drops to about 14.4%.

Where you see this:

- **Trending (positively autocorrelated) returns** make long-horizon risk bigger than the rule predicts. Momentum-driven markets can do this.
- **Mean-reverting (negatively autocorrelated) returns** make long-horizon risk smaller. Bid-ask bounce in high-frequency prices creates exactly this, which is why annualizing volatility from tick data overstates the true figure.
- **Smoothed returns.** Illiquid assets marked with stale or appraised prices show strong positive autocorrelation. Their measured monthly volatility looks low, and scaling it by $\sqrt{12}$ understates the real annual risk.

## Break 2: volatility isn't constant

The rule uses one $\sigma$ for every day. Real volatility clusters: calm weeks follow calm weeks, turbulent weeks follow turbulent weeks. If you take today's daily volatility during a spike and scale it by $\sqrt{252}$, you assume the spike lasts all year. Volatility tends to revert toward its long-run level, so that overstates annual risk. Conversely, scaling a calm period's daily volatility understates it.

This is why volatility forecasts from GARCH-type models (see the time-series analysis module) have a **term structure**: short-horizon forecasts are close to current volatility, long-horizon forecasts drift toward the long-run average. Implied volatility surfaces in options markets show the same shape.

## Break 3: fat tails and short samples

For moderate horizons, sums of fat-tailed daily returns look more normal (the central limit theorem at work). But the square-root rule scales the *standard deviation*, not the extreme quantiles. Scaling a one-day 99% Value at Risk to ten days by $\sqrt{10}$, which regulators have historically allowed as a shortcut, can be misleading when tails are fat and the horizon includes jumps or liquidity crunches. A single 10-sigma day doesn't scale gracefully.

## Break 4: positions change

Scaling a one-day risk number to a month assumes you hold the same position for a month. Real traders cut losing positions, hedge, or add to winners. A strict stop-loss changes the shape of multi-day returns entirely. Risk over a horizon depends on your behavior during it, not just the market.

## Practical guidance

1. Use square-root-of-time as a default, not a law. It's usually a reasonable first approximation for liquid assets at daily-to-monthly horizons.
2. Check the autocorrelation of your returns. A quick variance-ratio test (compare the variance of $k$-day returns with $k$ times the variance of 1-day returns) tells you whether scaling is safe.
3. Don't annualize a volatility measured during an unusual period without thinking about how long that regime will last.
4. For tail risk measures, simulate or use historical multi-day windows rather than scaling one-day quantiles.

## Takeaways

- Variance adds across independent periods, so volatility scales with $\sqrt{n}$: 1% daily is about 15.9% annually.
- Positive autocorrelation makes long-horizon volatility larger than the rule; negative autocorrelation makes it smaller.
- With a hypothetical lag-one autocorrelation of 0.1, annual volatility is about 17.5% instead of 15.9%.
- Volatility clustering, fat tails, and changing positions all break the rule in practice.
- Verify with a variance-ratio check before trusting scaled risk numbers.

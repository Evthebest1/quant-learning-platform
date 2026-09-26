---
title: "Optimal Execution: The Almgren-Chriss Model"
order: 4
est_minutes: 34
---

## Theory

TWAP, VWAP and POV each pick a trading speed by convention. None of them asks "what is the *best* speed for this order, given how much I care about risk?" The Almgren-Chriss model (published around 2000, and still the backbone of most "implementation shortfall" algorithms) answers that question with a clean piece of optimization. It turns the impact-versus-risk trade-off from Lesson 1 into a formula, and its answer has a memorable shape: a hyperbolic sine.

### Step 1: The dilemma, with numbers

You must sell 1,000,000 shares of a \$50 stock by the end of the day. Two extremes:

- **Sell it all now.** Your price risk is zero (you are done immediately), but you blast through the order book and pay enormous impact.
- **Sell evenly over the day (TWAP).** Impact is much smaller, but for most of the day you still hold a big position whose value swings with the market. If the stock falls 2% while you are selling, you lose a lot.

The first extreme minimizes risk; the second (as we'll see) minimizes expected cost. The right answer for a real trader is somewhere in between, and the model tells you where.

### Step 2: Model the cost of trading fast

Let $x(t)$ be the number of shares you still hold at time $t$, starting from $x(0) = X$ and ending at $x(T) = 0$. The **trading rate** is $v(t) = -\,dx/dt$ (shares per day, positive when selling).

Assume **temporary impact** is linear in the rate: when you sell at rate $v$, each share gets a price $\eta v$ worse than the fair price, where $\eta$ is an impact coefficient (dollars per share, per unit of trading rate). Over a short interval $dt$ you sell $v\,dt$ shares, each costing $\eta v$, so the expected cost is

$$E[\text{cost}] = \int_0^T \eta\, v(t)^2 \, dt$$

The square is the key feature: trading twice as fast costs twice as much *per share*, on twice as many shares per unit time, so four times the cost rate. That strongly penalizes bursts.

For TWAP, $v = X/T$ is constant, so the cost is $\eta X^2 / T$. With $X = 1{,}000{,}000$, $T = 1$ day and $\eta = 2.5 \times 10^{-7}$, that is $2.5 \times 10^{-7} \times 10^{12} = 250{,}000$ dollars, or 50 bps of the 50 million dollar position.

A constant rate is in fact the cheapest way to finish by $T$: for a fixed total $\int v\,dt = X$, the integral of $v^2$ is smallest when $v$ is constant (by Cauchy-Schwarz). So TWAP is the **minimum expected cost** schedule.

There is also **permanent impact**: each share sold pushes the price down permanently by $\gamma$ per share. With linear permanent impact, the total cost is $\tfrac{1}{2}\gamma X^2$ whatever the schedule, so it does not affect which schedule is best. We drop it.

### Step 3: Model the risk of trading slowly

While you hold $x(t)$ shares, the price moves randomly. Model it as Brownian motion with volatility $\sigma$, in dollars per share per square root of a day (a \$50 stock with 2\% daily volatility has $\sigma = 1$). The dollar value of your remaining position changes by $x(t)\,\sigma\,dW$, and these changes are independent over time, so the variance of your final proceeds is

$$\text{Var}[\text{cost}] = \sigma^2 \int_0^T x(t)^2 \, dt$$

Holding a big position for a long time is risky. For TWAP, $x(t) = X(1 - t/T)$ and the integral gives $\sigma^2 X^2 T/3$, a standard deviation of $\sigma X \sqrt{T/3} \approx 577{,}000$ dollars in our example. That is more than twice the expected impact cost. A trader selling this position by TWAP faces a coin-flip of gains and losses much larger than what they are trying to save.

### Step 4: The objective — mean plus risk aversion times variance

Almgren and Chriss minimize a mean-variance objective, exactly like the portfolio optimization in Portfolio Theory & Risk:

$$\min_{x(\cdot)} \; E[\text{cost}] + \lambda \, \text{Var}[\text{cost}]$$

The **risk aversion** $\lambda$ (units: 1/dollars) says how many dollars of expected cost you'd pay to remove one unit of variance. $\lambda = 0$ is a risk-neutral trader who only cares about average cost. Large $\lambda$ is a trader who hates uncertainty.

### Step 5: Solve it

Substituting the two pieces, you minimize

$$\int_0^T \left( \eta\, \dot x(t)^2 + \lambda \sigma^2 x(t)^2 \right) dt$$

This is a calculus-of-variations problem. The Euler-Lagrange equation gives $2\eta \ddot x = 2\lambda\sigma^2 x$, i.e.

$$\ddot x = \kappa^2 x, \qquad \kappa = \sqrt{\frac{\lambda \sigma^2}{\eta}}$$

The general solution is a combination of $e^{\kappa t}$ and $e^{-\kappa t}$. Imposing $x(0) = X$ and $x(T) = 0$:

$$x(t) = X \, \frac{\sinh\big(\kappa (T - t)\big)}{\sinh(\kappa T)}$$

This is the **Almgren-Chriss trajectory**.

### Step 6: Read the answer

The single parameter $\kappa$ (units: 1/time) controls the shape, and it balances risk ($\lambda\sigma^2$) against impact ($\eta$):

- **$\kappa \to 0$** (no risk aversion, or huge impact): $\sinh(z) \approx z$, so $x(t) \to X(1 - t/T)$. You recover TWAP.
- **Large $\kappa$**: $\sinh$ behaves like an exponential, so $x(t) \approx X e^{-\kappa t}$ for most of the horizon. You **front-load**: sell a lot early, when the position (and therefore the risk) is largest, and taper off.

$1/\kappa$ is the trade's natural time scale, and $\ln 2/\kappa$ is roughly the **half-life** of the position. If that is much shorter than $T$, the deadline barely matters: a very risk-averse trader is essentially done after a few half-lives.

Two more intuitions. Higher volatility raises $\kappa$ (trade faster when prices are jumpy); a more illiquid stock (larger $\eta$) lowers $\kappa$ (trade slower when impact is expensive). Both match what an experienced trader would do by instinct.

![Almgren-Chriss holdings over the day: straight TWAP line at zero risk aversion, increasingly front-loaded as Î» grows](/diagrams/stage-4/execution-algorithms/04-ac-trajectories.svg)

### Step 7: The efficient frontier of execution

Each $\lambda$ gives one trajectory, and each trajectory has an expected cost and a variance. Plotting all of them gives an **efficient frontier of execution**, the direct analogue of the Markowitz frontier: for each level of risk, the cheapest schedule. Schedules off the frontier are wasteful.

One beautiful feature: at the TWAP end of the frontier, the curve is flat. Moving slightly away from TWAP cuts variance at first order while raising expected cost only at second order (because TWAP *minimizes* cost, small deviations cost almost nothing). So any trader with even a little risk aversion should front-load at least a bit. Pure TWAP is almost never optimal.

![Execution frontier of expected cost vs risk: flat near TWAP, steep as risk is pushed toward zero](/diagrams/stage-4/execution-algorithms/04-efficient-frontier.svg)

### Step 8: How desks use it — and its limits

Broker "implementation shortfall" or "arrival price" algorithms are Almgren-Chriss descendants. The client picks an **urgency** (low / medium / high), which is really a choice of $\lambda$; the algorithm computes a front-loaded schedule, and a lower-level engine executes each slice (Lesson 6).

Limitations to keep in mind: impact is assumed linear (Lesson 5 shows real impact is concave), volatility constant, no view on price direction, and impact that is either instantaneous (temporary) or permanent, with no gradual decay in between (Lesson 5, Step 7). Extensions add all of these — for example, if you expect the price to fall because of your own alpha signal, you should sell even faster than the risk-only solution says.

## Examples

### Example 1: Trajectories and their cost–risk trade-off

Sell 1,000,000 shares over one day in 10 intervals, with $\sigma = 1$ and $\eta = 2.5 \times 10^{-7}$. We compute the trajectory for four risk aversions and the resulting expected impact cost and risk (standard deviation), using the discrete-interval versions of the Step 2 and Step 3 integrals.

```python
import numpy as np

X = 1_000_000        # shares to sell
T = 1.0              # horizon: 1 trading day
N = 10               # number of trading intervals
tau = T / N
sigma = 1.0          # price vol in dollars per share per sqrt(day) (a 50 stock, 2% daily vol)
eta = 2.5e-7         # temporary impact: dollars per share per (share/day) of trading rate

def trajectory(lam):
    """Holdings x_0..x_N for risk aversion lam (continuous-time kappa)."""
    t = np.linspace(0, T, N + 1)
    if lam == 0:
        return X * (1 - t / T)                        # straight line = TWAP
    kappa = np.sqrt(lam * sigma**2 / eta)
    return X * np.sinh(kappa * (T - t)) / np.sinh(kappa * T)

def cost_and_risk(x):
    n = -np.diff(x)                                   # shares sold each interval
    impact = eta * np.sum(n**2) / tau                 # expected temporary-impact cost
    std = sigma * np.sqrt(tau * np.sum(x[1:]**2))     # std dev of P&L from price moves
    return impact, std

for lam in [0, 1e-6, 1e-5, 1e-4]:
    x = trajectory(lam)
    impact, std = cost_and_risk(x)
    print(f"lambda={lam:.0e}  impact={impact:>9,.0f}  risk_sd={std:>9,.0f}  "
          f"left after 1st interval={x[1]/X:.1%}")
```

```
lambda=0e+00  impact=  250,000  risk_sd=  533,854  left after 1st interval=90.0%
lambda=1e-06  impact=  296,605  risk_sd=  418,051  left after 1st interval=81.1%
lambda=1e-05  impact=  765,301  risk_sd=  198,296  left after 1st interval=53.1%
lambda=1e-04  impact=1,903,985  risk_sd=   43,194  left after 1st interval=13.5%
```

Read the rows as points on the efficient frontier. Moving from TWAP to $\lambda = 10^{-6}$ costs about 47,000 dollars of extra expected impact and removes about 116,000 dollars of standard deviation — a cheap improvement, as Step 7 predicted. Going to $\lambda = 10^{-4}$ nearly eliminates risk, but expected impact rises more than sevenfold: the trader sells 86.5% of the position in the first tenth of the day.

(The TWAP risk here, about 534,000, is a bit below the continuous-time 577,000 from Step 3, because the discrete version counts holdings only at the end of each interval.)

### Example 2: Half-life and midday position

With $\lambda = 10^{-5}$: $\kappa = \sqrt{10^{-5} \times 1 / (2.5 \times 10^{-7})} = \sqrt{40} \approx 6.32$ per day. The half-life is $\ln 2/6.32 \approx 0.110$ days, about 43 minutes of a 390-minute session. At midday ($t = 0.5$):

$$\frac{x(0.5)}{X} = \frac{\sinh(3.162)}{\sinh(6.325)} \approx 0.042$$

So only about 4% of the position is left by midday. The deadline at the close is almost irrelevant; this trader's schedule is driven by the half-life.

### Example 3: Choosing the urgency

A portfolio manager says: "I would pay 1 dollar of expected cost to avoid 1 million dollars-squared of variance." That is $\lambda = 10^{-6}$ per dollar. From Example 1, the resulting schedule leaves 81% of the position after the first tenth of the day (versus 90% for TWAP) — a mild front-load. A manager who is liquidating because of bad news about the company, and who fears a large drop, would choose a much higher $\lambda$, accepting several times the impact cost to lock in the price.

*Why this matters on a desk:* the urgency button on a broker algorithm is not a mood setting. It encodes a real trade-off, and the frontier tells the manager exactly what extra expected cost buys how much less uncertainty.

## Problems

**Problem 1.** With $\lambda = 4 \times 10^{-6}$, $\sigma = 0.5$ and $\eta = 10^{-7}$, compute $\kappa$. With $T = 1$ day, what fraction of the position remains at $t = 0.25$ and at $t = 0.5$?

**Problem 2.** Show that as $\kappa \to 0$ the Almgren-Chriss trajectory becomes the TWAP line $x(t) = X(1 - t/T)$.

**Problem 3.** A trader sells 500,000 shares by TWAP with $\eta = 4 \times 10^{-7}$. Compute the expected temporary-impact cost if $T = 2$ days and if $T = 0.5$ days. How does cost scale with $T$?

**Problem 4.** For the 2-day TWAP in Problem 3 with $\sigma = 0.8$, compute the continuous-time standard deviation of the cost. Comparing with Problem 3, what does stretching the horizon do to cost and to risk?

**Problem 5.** Explain why linear permanent impact does not change the optimal trajectory.

**Problem 6.** A trader must sell a position and also has a signal predicting the price will fall steadily over the day. Should they trade faster or slower than the Almgren-Chriss schedule without the signal? Why?

## Solutions

**Solution 1.** $\kappa^2 = 4 \times 10^{-6} \times 0.25 / 10^{-7} = 10$, so $\kappa \approx 3.162$ per day. Remaining fraction at $t$: $\sinh(\kappa(1 - t))/\sinh(\kappa)$. At $t = 0.25$: $\sinh(2.372)/\sinh(3.162) \approx 0.450$. At $t = 0.5$: $\sinh(1.581)/\sinh(3.162) \approx 0.197$. Compare TWAP's 0.75 and 0.50: this trader has sold about 55% after a quarter of the day.

**Solution 2.** For small $z$, $\sinh(z) \approx z$. So $x(t) \approx X \cdot \kappa(T - t)/(\kappa T) = X(T - t)/T = X(1 - t/T)$. Intuitively, with no risk aversion only the impact term matters, and the constant rate minimizes $\int v^2 dt$.

**Solution 3.** TWAP cost $= \eta X^2/T$ with $X^2 = 2.5 \times 10^{11}$. For $T = 2$: $4 \times 10^{-7} \times 2.5 \times 10^{11}/2 = 50{,}000$ dollars. For $T = 0.5$: $200{,}000$ dollars. Cost is inversely proportional to $T$: halving the time doubles the impact cost.

**Solution 4.** $\text{sd} = \sigma X \sqrt{T/3} = 0.8 \times 500{,}000 \times \sqrt{2/3} \approx 326{,}599$ dollars. Longer horizons cut cost like $1/T$ but raise risk like $\sqrt T$. The 2-day TWAP has a cost of 50,000 but a risk more than six times as large, which is why risk-averse traders don't stretch orders out indefinitely.

**Solution 5.** If each share sold moves the price permanently by $\gamma$ per share, the $k$-th share sold is affected by the $k - 1$ shares sold before it, whenever they were sold. The total cost is $\gamma(0 + 1 + \dots + (X-1)) \approx \tfrac12 \gamma X^2$, which depends only on the total $X$, not on the timing. A constant added to the objective doesn't change where the minimum is.

**Solution 6.** Faster. The expected cost of holding shares now includes an expected loss from the predicted fall, so every share still held carries both risk *and* a negative drift. That adds to the incentive to sell early, on top of risk aversion. Even a risk-neutral trader ($\lambda = 0$) with a falling-price forecast would front-load rather than use TWAP.

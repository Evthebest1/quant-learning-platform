---
title: "Cointegration and Spread Trading"
order: 6
est_minutes: 34
---

## Theory

Lesson 1 laid down a rule: prices are non-stationary, so don't model them directly — model returns. This lesson is about the most profitable exception to that rule. Sometimes two prices each wander unpredictably, yet wander *together*, so that the gap between them keeps snapping back. That gap is stationary, it has a mean, and it can be traded. The statistical name for this is **cointegration**, and it's the foundation of pairs trading and statistical arbitrage.

### Step 1: The intuition — two boats on one rope

Picture two rowing boats tied together by a 10-metre rope, drifting on the open sea. Where either boat will be in an hour is unpredictable — each follows a random walk. But the *distance between them* can never exceed 10 metres, and it keeps bouncing around within that range. If you only watched one boat, you couldn't forecast it. If you watch the gap, you can: when they're unusually far apart, they'll probably drift back together.

Replace the boats with two stocks whose fortunes are tied by economics: two share classes of the same company, an ETF and the basket of stocks it holds, two oil producers with similar costs, a stock listed in two countries. Each price is a random walk; the rope is the economic link that stops them drifting arbitrarily far apart.

![Two stacked panels: the top shows two simulated log-price series wandering together, each unpredictable on its own; the bottom shows the spread between them oscillating tightly around a flat mean, with dotted lines marking the ±2 z-score entry threshold](/diagrams/stage-3/time-series-analysis/06-cointegrated-pair-and-spread.svg)

Notice how much smoother the bottom panel is than the top two — that gap in wildness is exactly what a stationary spread buys you.

### Step 2: The definition

Recall that a series is **I(1)** if it's non-stationary but its first difference is stationary (log prices are the standard example), and **I(0)** if it's already stationary.

Two I(1) series $y_t$ and $x_t$ are **cointegrated** if there's a number $\beta$ such that the combination

$$s_t = y_t - \beta x_t$$

is I(0) — stationary. The series $s_t$ is the **spread**, and $\beta$ is the **hedge ratio** (or cointegrating coefficient). Usually we also allow a constant, so the spread fluctuates around some mean $\mu$ rather than around zero.

Concrete numbers: suppose $\beta = 1.25$, and today the log price of Y is $4.10$ and of X is $3.20$. The spread is $4.10 - 1.25 \times 3.20 = 0.10$. Tomorrow both log prices may move by several percent, but if the pair is cointegrated, the spread will tend to stay near its long-run average.

### Step 3: Cointegration is not correlation

These two ideas are easy to confuse, and they measure different things.

- **Correlation of returns** asks: on a given day, do the two stocks move in the same direction? It's about short-term co-movement.
- **Cointegration** asks: over time, do the *price levels* stay tied together? It's about long-run equilibrium.

Two stocks can have highly correlated daily returns yet drift apart permanently over years (each day they move similarly, but one has a slightly higher drift, and the gap grows without bound). And two series can have only modestly correlated daily returns yet be cointegrated, because any gap that opens gets closed eventually. For a mean-reversion trade, cointegration is what you need: correlation alone gives no reason for a gap to close.

### Step 4: The spurious regression trap

Why not just regress $y_t$ on $x_t$ and see if the fit is good? Because, as Lesson 1 warned, regressing one random walk on another *unrelated* random walk routinely produces a high $R^2$ and a "significant" slope. Both series wander, and OLS happily finds a line through two wandering clouds. The regression itself cannot tell you whether the relationship is real. What distinguishes a real relationship is whether the *residuals* — the spread — are stationary. In a spurious regression, the residuals are themselves a random walk.

### Step 5: Testing — the Engle–Granger two-step method

The classic test does exactly that check.

**Step 5a — estimate the hedge ratio.** Regress $y_t$ on a constant and $x_t$ by OLS on price levels. The slope is $\hat{\beta}$, and the residuals are the estimated spread $\hat{s}_t$.

**Step 5b — test the spread for a unit root.** Run the **Dickey–Fuller regression** on the spread's daily changes:

$$\Delta \hat{s}_t = a + b\, \hat{s}_{t-1} + e_t$$

where $\Delta \hat{s}_t = \hat{s}_t - \hat{s}_{t-1}$. This is an AR(1) in disguise: $b = \phi - 1$. If the spread is a random walk, $\phi = 1$ and $b = 0$: yesterday's level tells you nothing about today's change. If it mean-reverts, $b < 0$: a spread above its mean tends to fall. The test statistic is the t-statistic of $\hat{b}$. Strongly negative $\Rightarrow$ reject the unit root $\Rightarrow$ cointegrated.

**The critical values are special.** You can't use the normal $-1.96$, or even the standard Dickey–Fuller value of about $-2.86$. Because Step 5a chose $\hat{\beta}$ to make the residuals as small and "stationary-looking" as possible, the test must be stricter. For two series with a constant, the 5% **Engle–Granger critical value** is about $-3.34$ in large samples. A t-statistic of $-3.0$ would pass a naive test and fail the correct one.

The augmented version (ADF) adds a few lagged $\Delta \hat{s}$ terms to soak up extra autocorrelation; the logic is identical.

### Step 6: How fast does the gap close? Half-life again

The Dickey–Fuller regression gives you more than a yes/no. Since $\phi = 1 + b$, the spread's **half-life** (Lesson 3) is

$$h = \frac{-\ln 2}{\ln(1 + b)}$$

With $\hat{b} = -0.1$ (so $\phi = 0.9$) on daily data, $h = 6.6$ days. This number drives practical decisions: the typical holding period, how often to monitor, and whether the edge survives financing and transaction costs. A spread with a 200-day half-life might be statistically cointegrated but useless to trade.

### Step 7: Trading the spread with a z-score

To make "unusually wide" precise, standardise the spread using its estimated mean $\hat{\mu}$ and standard deviation $\hat{\sigma}_s$:

$$z_t = \frac{\hat{s}_t - \hat{\mu}}{\hat{\sigma}_s}$$

A typical rule set:

- **Enter** when $|z_t| > 2$. If $z_t > 2$ the spread is too wide: **short** the spread (sell Y, buy $\beta$ units of X). If $z_t < -2$: **long** the spread (buy Y, sell $\beta$ units of X).
- **Exit** when $z_t$ returns to $0$ (the spread is back at its mean).
- **Stop out** if $|z_t|$ exceeds, say, $4$, or the trade lasts several half-lives — a sign the relationship may have broken.

What does "buy the spread" mean in money? With log prices, a change in the spread is approximately $r_Y - \beta r_X$ (the return on Y minus $\beta$ times the return on X). So for every 100,000 of Y you buy, you sell $\beta \times 100{,}000$ of X. The position is roughly **market-neutral**: a move in the overall market hits both legs and largely cancels, leaving you exposed mainly to the spread.

### Step 8: What goes wrong in practice

Cointegration is a statement about the past, and relationships break:

- **Structural breaks.** A merger, a scandal, a new product or a regulatory change can cut the rope. The spread then drifts away and never returns; a trader following the z-score rule keeps adding to a losing position. Stop-loss rules exist for exactly this.
- **Unstable hedge ratio.** $\beta$ estimated on the last three years may not hold next year. Desks re-estimate on rolling windows or let $\beta$ vary over time with a Kalman filter (Lesson 8).
- **Look-ahead bias.** Estimating $\beta$, $\hat{\mu}$ and $\hat{\sigma}_s$ on the full sample and then "backtesting" on the same sample uses future information. Lesson 7 shows how to avoid this.
- **Data snooping.** Test 5000 random pairs at the 5% level and about 250 will "pass" by pure luck. Strong pairs trading starts from an economic reason for the rope, not a statistical screen alone.

## Examples

**Example 1: A real pair versus a spurious one.**
We simulate a cointegrated pair — X is a random walk in log price; Y equals $0.2 + 1.5X$ plus a stationary AR(1) spread with $\phi = 0.9$ — and an unrelated random walk W. We run Engle–Granger on both.

```python
import numpy as np

def ols(y, x):
    """Regress y on a constant and x. Returns (intercept, slope), residuals, slope std error."""
    X = np.column_stack([np.ones(len(x)), x])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ coef
    s2 = resid @ resid / (len(y) - 2)
    se = np.sqrt(s2 * np.linalg.inv(X.T @ X)[1, 1])
    return coef, resid, se

def engle_granger(y, x):
    coef, spread, _ = ols(y, x)                        # step 1: hedge ratio
    (a, b), _, se_b = ols(np.diff(spread), spread[:-1])  # step 2: does the spread mean-revert?
    return coef, spread, b, b / se_b

rng = np.random.default_rng(10)
T = 1000
x = np.cumsum(rng.normal(0, 0.01, T)) + 4.0            # log price of stock X: a random walk
s = np.zeros(T)
for t in range(1, T):                                   # stationary AR(1) spread
    s[t] = 0.9 * s[t - 1] + rng.normal(0, 0.01)
y = 0.2 + 1.5 * x + s                                   # log price of stock Y

coef, spread, b, t_stat = engle_granger(y, x)
print("hedge ratio (true 1.5):", round(coef[1], 3))
print("DF t-stat on spread:", round(t_stat, 2), " (5% Engle-Granger critical value about -3.34)")
print("half-life (days):", round(-np.log(2) / np.log(1 + b), 1))
z = (spread[-1] - spread.mean()) / spread.std()
print("today's z-score:", round(z, 2))

w = np.cumsum(rng.normal(0, 0.01, T)) + 4.0             # an unrelated random walk
coef2, spread2, b2, t2 = engle_granger(w, x)
r2 = 1 - spread2.var() / w.var()
print("unrelated pair: R^2 =", round(r2, 2), " DF t-stat =", round(t2, 2))
```

Output:

```
hedge ratio (true 1.5): 1.472
DF t-stat on spread: -7.59  (5% Engle-Granger critical value about -3.34)
half-life (days): 6.0
today's z-score: 0.17
unrelated pair: R^2 = 0.82  DF t-stat = -2.25
```

The real pair recovers a hedge ratio close to 1.5, a decisive DF statistic of $-7.59$, and a half-life of 6.0 days (the true value for $\phi = 0.9$ is 6.6). The unrelated pair has an impressive-looking $R^2 = 0.82$ — yet its DF statistic of $-2.25$ is nowhere near $-3.34$, correctly flagging the relationship as spurious.

*Why this matters on a desk:* $R^2$ on price levels is worthless as evidence of a tradeable relationship. The spread's stationarity is the only thing that matters.

**Example 2: Reading a live signal.**
A desk trades a pair with $\hat{\beta} = 1.25$, spread mean $\hat{\mu} = 0.05$ and spread standard deviation $\hat{\sigma}_s = 0.02$, all estimated on the previous two years. Today log Y $= 4.10$ and log X $= 3.20$. Spread: $4.10 - 1.25 \times 3.20 = 0.10$. Z-score: $(0.10 - 0.05)/0.02 = 2.5$. That's above the entry threshold of 2, so the desk shorts the spread: sell 1,000,000 of Y and buy 1,250,000 of X.

*Why this matters on a desk:* the trade profits if Y underperforms X by enough to bring the spread back toward $0.05$ — regardless of whether the market as a whole rises or falls. If the spread instead widens to a z-score of 4 ($0.13$), the stop-loss rule forces the desk out before a possibly broken relationship does more damage.

**Example 3: Why the special critical value matters.**
An analyst screens a pair and gets a DF t-statistic of $-3.05$ on the Engle–Granger spread. Using the standard Dickey–Fuller 5% critical value ($-2.86$) they declare it cointegrated. Using the correct Engle–Granger value ($-3.34$), it isn't.

*Why this matters on a desk:* the regression in step one has already bent the spread toward looking stationary. Ignoring that makes the test too lenient, and across a screen of thousands of pairs it lets through a large number of false "discoveries" — pairs that look great in-sample and bleed money live.

## Problems

**Problem 1.** A pair has hedge ratio $\hat{\beta} = 0.8$, spread mean $0.30$ and spread standard deviation $0.04$. Today log Y $= 3.50$ and log X $= 4.00$. Compute the spread and z-score. With entry at $|z| > 2$, what trade (if any) do you put on?

**Problem 2.** The Dickey–Fuller regression on an estimated spread gives $\hat{b} = -0.05$ with t-statistic $-2.9$. (a) Is the pair cointegrated at 5% using the Engle–Granger critical value? (b) If it were, what would the half-life be?

**Problem 3.** Give an example (can be hypothetical) of two assets whose daily returns are highly correlated but which are not cointegrated, and explain why a pairs trade on them would be dangerous.

**Problem 4.** For a cointegrated pair with $\hat{\beta} = 1.25$ in log prices, you want to go long the spread using 400,000 of Y. What position do you take in X? Explain why the position has little exposure to a broad market move that lifts X by 2%, assuming Y and X each move roughly in proportion to the market (with Y's sensitivity about 1.25 times X's, so Y rises about 2.5%).

**Problem 5.** A backtest estimates $\hat{\beta}$, $\hat{\mu}$ and $\hat{\sigma}_s$ using 2015–2024 data and then simulates trading the z-score rule over the same 2015–2024 period. Explain why the reported profit is likely overstated.

**Problem 6.** A spread had a half-life of 5 days for years. Over the last three months it has moved steadily from $z = 2$ to $z = 5$ without reverting. List two possible explanations and what you'd do in each case.

## Solutions

**Solution 1.** Spread $= 3.50 - 0.8 \times 4.00 = 0.30$. Z-score $= (0.30 - 0.30)/0.04 = 0$. The spread is exactly at its mean, so there's no trade. (If you already held a position from an earlier signal, $z = 0$ would be your exit.)

**Solution 2.** (a) No. The test statistic $-2.9$ is not more negative than the Engle–Granger critical value of about $-3.34$, so we cannot reject the unit root. (It would have passed the standard Dickey–Fuller value of $-2.86$, which is exactly the trap from Example 3.) (b) $h = -\ln 2/\ln(0.95) = 0.6931/0.0513 = 13.5$ days.

**Solution 3.** Example: two tech companies in the same sector whose stocks respond similarly to daily market and sector news, so their daily returns are highly correlated — but one has persistently faster earnings growth, so over years its price drifts steadily upward relative to the other. The gap between their log prices trends rather than mean-reverting. A pairs trade that shorts the "expensive" one whenever the gap looks wide will keep getting run over as the gap keeps widening; there's no rope pulling them back.

**Solution 4.** Buy 400,000 of Y and sell $1.25 \times 400{,}000 = 500{,}000$ of X. If a market move lifts X by about 2% and Y by about $1.25 \times 0.02 = 0.025$ (2.5%), the long leg gains about $0.025 \times 400{,}000 = 10{,}000$ and the short leg loses about $0.02 \times 500{,}000 = 10{,}000$. They cancel. The position's P&L is driven by $r_Y - 1.25\,r_X$, the change in the spread, not by the market's direction.

**Solution 5.** This is look-ahead bias. The hedge ratio, spread mean and standard deviation were computed using data from the entire period — including prices that, at any given simulated trade date, would not yet have been known. In particular, the full-sample mean is exactly the level the spread ends up oscillating around, so the backtest "knows" where the spread will revert to. A trader in 2016 had only data up to 2016. An honest backtest re-estimates the parameters using only past data at each point (a rolling or expanding window, Lesson 7), and its profits are typically noticeably lower.

**Solution 6.** Explanation 1: a **structural break** — news (a merger, a legal problem, a change in business mix) has changed the economic link, and the old equilibrium no longer applies. Action: exit via the stop-loss, investigate the news, and re-test cointegration on post-event data only before trading the pair again. Explanation 2: the **hedge ratio has drifted** — the relationship still exists but with a different $\beta$, so the spread computed with the old $\beta$ trends. Action: re-estimate $\beta$ on a recent window (or use a time-varying estimate such as a Kalman filter) and check whether the re-computed spread is stationary. In both cases, a trade running a dozen half-lives without converging should not be held on faith.

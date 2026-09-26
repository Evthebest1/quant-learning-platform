---
title: "From Signal to Portfolio"
order: 8
est_minutes: 34
---

## Theory

The previous lessons produced a composite score for every stock, tested for predictive power and checked against trading costs. The last step is turning that score into actual positions: how much of each stock to buy or short. This is where a lot of good signals get wasted, because a raw signal almost always carries **hidden bets** — on the market, on sectors, on styles — that the researcher never intended. This lesson covers the standard tools: dollar and beta neutrality, neutralization by regression, and sizing positions from signals.

### Step 1: The simplest portfolio — weights proportional to the signal

Given z-scores $z_i$ on one date, the most direct portfolio is

$$w_i = \frac{z_i - \bar{z}}{\sum_j |z_j - \bar{z}|}$$

Subtracting the mean $\bar{z}$ makes the weights sum to zero, and dividing by the sum of absolute values scales the **gross** book (longs plus shorts) to 1. Multiply by the capital you want to deploy — say \$200M gross, meaning \$100M long and \$100M short. Stocks with a high score get big longs, low scores big shorts, and middling scores small positions. It's crude but surprisingly hard to beat, and it is the baseline every fancier method is compared to.

### Step 2: Dollar neutral

A book is **dollar neutral** when the dollar value of its longs equals the dollar value of its shorts, i.e. $\sum_i w_i = 0$. Step 1's portfolio is dollar neutral by construction.

Dollar neutrality protects you against market moves *only if* your longs and shorts react to the market equally. They usually don't. If the signal favours high-beta stocks, the long side will rise more than the short side in a rally and fall more in a sell-off: a hidden market bet.

### Step 3: Beta neutral

Recall from the CAPM lesson that a stock's **beta** $\beta_i$ measures how much it moves per unit of market move. A portfolio's market exposure is the weighted sum $\sum_i w_i\beta_i$. The book is **beta neutral** when

$$\sum_i w_i \beta_i = 0$$

A number: \$10M of longs with average beta 1.2 against \$10M of shorts with average beta 0.9 is dollar neutral, but has net market exposure $12 - 9 = 3$ (millions of market-equivalent dollars). A 5% market rise adds about \$150,000, and a 5\% fall costs it — whatever the signal's skill. To fix it, either scale the short leg up to \$13.3M ($12/0.9$), or short \$3M of an index future on top.

Which to target? Beta neutral is the purer hedge of market risk, but betas are *estimates* and can be wrong. Many desks target both at once: zero dollar exposure and zero estimated beta.

### Step 4: Hidden bets beyond the market

The market is only the first hidden bet. A raw value signal loves banks and hates software (Lesson 4); a momentum signal might load on whatever sector rallied last year; almost any signal can tilt toward small or large companies. If sectors or styles move, those tilts can swamp the stock-picking you intended — and they are bets you can take far more cheaply with an ETF or futures if you actually want them.

The fix is **neutralization**: remove the part of the signal explained by these exposures, keeping only what is left.

### Step 5: Sector neutralization — the simplest case

To make a signal **sector neutral**, subtract each sector's average score from the scores of stocks in that sector (sector-demeaning). Now every sector's scores sum to zero, so in the Step 1 portfolio every sector's net weight is zero. The book is long the best banks and short the worst banks, long the best software firms and short the worst ones — but has no net bet on banks versus software.

### Step 6: Neutralization by regression — the general tool

To remove several exposures at once — sectors, beta, size — use regression across stocks on each date. Stack the exposures into a matrix $X$ ($N$ stocks by $K$ exposures: one dummy column per sector, a column of betas, a column of log market caps, …). Regress the signal $\mathbf{z}$ on $X$ and keep the residual:

$$\hat{\boldsymbol{\gamma}} = (X^\top X)^{-1}X^\top\mathbf{z}, \qquad \mathbf{e} = \mathbf{z} - X\hat{\boldsymbol{\gamma}}$$

The key property comes straight from the least-squares normal equations (the Least Squares lesson in Optimization Methods): the residual is orthogonal to every column of $X$,

$$X^\top\mathbf{e} = \mathbf{0}$$

Read that row by row. For a sector dummy column, it says the residuals in that sector sum to zero: sector neutral. For the beta column, it says $\sum_i e_i\beta_i = 0$: beta neutral. So a portfolio with weights proportional to $\mathbf{e}$ has **zero exposure to every column of $X$ at once**. Sector-demeaning in Step 5 is exactly this regression with only sector dummies.

This is the same orthogonalization as in Lesson 6, applied to risk exposures instead of other signals. With a full factor risk model (the Factor Models lesson), $X$ is the model's exposure matrix, and the result is a **factor-neutral** book.

### Step 7: Sizing — how big should each position be?

Weights proportional to z-scores treat every stock alike. Two refinements make sizes smarter.

**Convert scores to expected returns.** A widely used rule of thumb (due to Grinold) translates a z-score into a forecast of the stock's residual return:

$$\alpha_i = \text{IC} \times \sigma_i \times z_i$$

where $\sigma_i$ is the stock's residual volatility over the forecast horizon. A score of $z = 2$ on a stock with 30% annual volatility and an annual-horizon IC of 0.05 forecasts $0.05 \times 0.30 \times 2 = 0.03$, i.e. 3% a year. The formula has a nice logic: volatile stocks move more, so the same score implies a bigger expected move.

**Size by risk.** If stocks' residual risks were independent, the mean-variance weights (Mean-Variance lesson) would be $w_i \propto \alpha_i/\sigma_i^2 = \text{IC}\,z_i/\sigma_i$. In words: **scale positions by signal divided by volatility**. A very volatile stock gets a smaller position for the same score, so each name contributes a similar amount of risk.

**Practical limits** on top: cap each position (e.g. no name above 2% of gross) so a single data error or blow-up can't sink the book; limit positions to a fraction of each stock's daily trading volume; exclude stocks that are too expensive or impossible to borrow for shorting.

### Step 8: The full recipe

Putting the module together, a standard daily stat-arb process is:

1. Compute each raw signal from point-in-time data; winsorize and z-score (Lesson 3).
2. Combine into a composite with weights estimated out of sample (Lessons 5 and 6).
3. Neutralize the composite against sectors, beta and standard factors (this lesson).
4. Convert to target weights (proportional, or risk-scaled), apply caps.
5. Trade toward the targets with buffers or partial adjustment to control turnover (Lesson 7).
6. Scale the whole book to a target volatility or gross leverage.

Large desks replace steps 3 to 5 with a single optimizer — maximize expected alpha minus risk and cost penalties, subject to neutrality constraints (the Quadratic Programming lesson) — but the logic is identical.

## Examples

### Example 1: Neutralizing a signal with hidden sector and beta bets

200 stocks in four sectors. The raw signal is partly genuine stock-specific information, but it also leaks a sector tilt (it likes Tech and dislikes Energy) and a beta tilt (it likes high-beta stocks). We compare the portfolio's exposures before and after regression-neutralizing against sector dummies and beta.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(8)
N = 200
sector = rng.choice(["Tech", "Energy", "Banks", "Health"], size=N)
beta = rng.normal(1.0, 0.3, size=N)
tilt = pd.Series(sector).map({"Tech": 0.8, "Energy": -0.6, "Banks": 0.0, "Health": -0.2}).to_numpy()
signal = tilt + 1.0 * (beta - 1) + rng.normal(size=N)    # raw signal leaks sector and beta bets

def to_weights(s):
    s = s - s.mean()                                     # dollar neutral
    return s / np.abs(s).sum()                           # gross = 1

def report(name, w):
    by_sector = (pd.Series(w).groupby(sector).sum().round(3) + 0.0).to_dict()  # +0.0 drops "-0.0"
    print(f"{name}: net beta = {round(w @ beta, 3) + 0.0:.3f}, sector nets = {by_sector}")

report("raw        ", to_weights(signal))

X = np.column_stack([pd.get_dummies(sector).to_numpy(float), beta])  # sector dummies + beta
coef, *_ = np.linalg.lstsq(X, signal, rcond=None)
resid = signal - X @ coef                                # neutralized signal
report("neutralized", to_weights(resid))
print(f"corr(raw, neutralized) = {np.corrcoef(signal, resid)[0, 1]:.3f}")
```

```
raw        : net beta = 0.075, sector nets = {'Banks': 0.033, 'Energy': -0.213, 'Health': -0.006, 'Tech': 0.186}
neutralized: net beta = 0.000, sector nets = {'Banks': 0.0, 'Energy': 0.0, 'Health': 0.0, 'Tech': 0.0}
corr(raw, neutralized) = 0.892
```

The raw portfolio is dollar neutral, yet it is net long 18.6% of gross in Tech and net short 21.3% in Energy, with a net beta of 0.075 (a \$100M gross book behaves like \$7.5M long the market). After neutralization, every sector nets to zero and the beta exposure vanishes, exactly as $X^\top\mathbf{e} = \mathbf{0}$ promises. The neutralized signal still has correlation 0.89 with the raw one: we removed the unwanted bets while keeping most of the stock-level ranking.

(The intercept is not a separate column because the four sector dummies already add up to a column of ones; including both would make $X^\top X$ singular.)

### Example 2: Sector-demeaning by hand

Four stocks: A and B in Tech with scores 1.5 and 0.5; C and D in Energy with scores −0.5 and −1.5.

Raw proportional weights: the mean is 0 and the gross is 4, so $w = (0.375, 0.125, -0.125, -0.375)$. The whole book is long Tech and short Energy: it is a pure sector bet.

Sector-demeaned: Tech's average is 1.0, so A → 0.5 and B → −0.5; Energy's average is −1.0, so C → 0.5 and D → −0.5. Weights: $(0.25, -0.25, 0.25, -0.25)$. Now the book is long the better Tech stock against the worse one, and likewise in Energy, with zero net sector exposure. The information *within* each sector survives; the sector call is gone.

![Weights before and after sector-demeaning: raw long Tech short Energy, then zero net exposure within each sector](/diagrams/stage-4/statistical-arbitrage-and-signals/08-sector-demeaning.svg)

### Example 3: Risk-scaled sizing

Two stocks both have $z = 1.5$. Stock P has residual volatility 20% a year, stock Q 40%. With IC 0.05 (annual horizon):

- Expected residual returns: $\alpha_P = 0.05 \times 0.20 \times 1.5 = 0.015$ and $\alpha_Q = 0.05 \times 0.40 \times 1.5 = 0.030$.
- Risk-scaled weights $\propto \alpha/\sigma^2$: P gets $0.015/0.04 = 0.375$, Q gets $0.030/0.16 = 0.1875$.

Q is forecast to earn twice as much but is twice as volatile and gets *half* the position. Check the risk contributions: $0.375 \times 0.20 = 0.075$ and $0.1875 \times 0.40 = 0.075$ — equal. Equal scores, equal risk budgets.

## Problems

**Problem 1.** A book holds \$5M long of a stock with beta 1.4 and \$5M short of a stock with beta 0.7. What is its net beta-weighted market exposure? What is the P&L from a 10% market fall (ignoring stock-specific moves), and what index-future position would hedge it?

**Problem 2.** Five stocks: three Banks with scores 2.0, 1.0, 0.0 and two Tech with scores −1.0, 1.0. Sector-demean the scores and compute weights scaled to a gross book of 1.

**Problem 3.** Using $\alpha_i = \text{IC} \times \sigma_i \times z_i$ with a monthly IC of 0.04, monthly residual volatility of 8% and $z = -1.5$, compute the expected residual return over the month. Why must the IC and volatility refer to the same horizon?

**Problem 4.** Explain, using the normal equations of least squares, why weights proportional to the residual of a regression of the signal on $X$ have zero exposure to every column of $X$.

**Problem 5.** After proportional weighting, one stock gets 6% of the gross book because of an extreme score. Your risk policy caps names at 2%. Give two reasons such caps exist even when the signal is good.

**Problem 6.** Your stock-picking in a raw value book was excellent this year — within every sector, cheap stocks beat expensive ones — but the book lost money because it was net long banks and short tech, and tech rallied. What would neutralization have changed? Is there any case for *keeping* such a tilt?

## Solutions

**Solution 1.** Net beta exposure: $5 \times 1.4 - 5 \times 0.7 = 7 - 3.5 = 3.5$, i.e. the book behaves like \$3.5M long the market despite being dollar neutral. A 10\% market fall costs about $0.10 \times 3.5 = 0.35$, i.e. \$350,000. Hedge: short \$3.5M notional of an index future (beta 1), bringing net beta exposure to zero.

**Solution 2.** Banks average $(2 + 1 + 0)/3 = 1$, so demeaned scores are $1, 0, -1$. Tech average $0$, so scores stay $-1, 1$. Gross $= 1 + 0 + 1 + 1 + 1 = 4$. Weights: $0.25, 0, -0.25, -0.25, 0.25$. Each sector nets to zero, and the whole book is dollar neutral.

**Solution 3.** $\alpha = 0.04 \times 0.08 \times (-1.5) = -0.0048$, i.e. about −0.48% over the month: a short candidate. The formula converts a correlation (IC) into an expected return by scaling by how much the stock actually moves over the forecast horizon. An IC measured against monthly returns says how well scores rank *monthly* returns; multiplying it by an *annual* volatility would overstate the monthly forecast by about $\sqrt{12}$.

**Solution 4.** Ordinary least squares chooses $\hat{\boldsymbol{\gamma}}$ to solve $X^\top(\mathbf{z} - X\hat{\boldsymbol{\gamma}}) = \mathbf{0}$ — the normal equations — so the residual satisfies $X^\top\mathbf{e} = \mathbf{0}$. Row $k$ of this says $\sum_i x_{ik}e_i = 0$. Weights $w_i = c\,e_i$ for a constant $c$ therefore have $\sum_i x_{ik}w_i = 0$ for every exposure $k$: the portfolio's exposure to each column (a sector's net weight, the net beta, etc.) is exactly zero.

**Solution 5.** (1) Extreme scores are disproportionately likely to be data errors (a bad price, a mis-reported earnings figure), so the largest positions are exactly where the model is least trustworthy. (2) Single-stock event risk — a takeover, fraud, or earnings shock — can move one stock 30–50% overnight; a 6% position turns that into a 2–3% hit to the whole book, wiping out a large chunk of a year's return from one name. Also: large positions are harder to exit (liquidity), and for shorts, borrow can be recalled.

**Solution 6.** Neutralization (sector-demeaning or regressing out sector dummies) would have removed the net bank-vs-tech bet and kept only the within-sector stock-picking. The book would have made money this year from exactly the skill it demonstrated, without the sector loss. A case for keeping a tilt exists only if you have a *separate, tested* reason to expect the sector bet to pay — for instance, evidence that sector-level value predicts sector returns. Even then, desks usually size that bet explicitly and separately (often with sector ETFs or futures) rather than letting it ride implicitly inside a stock-picking signal, so its risk is known and deliberate.

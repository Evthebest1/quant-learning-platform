---
title: "Variance, Covariance, and Correlation"
order: 4
est_minutes: 30
---

## Theory

Expectation tells you where a random variable is centered, on average. It tells you nothing about how much it *wanders* around that center — and on a trading desk, the wandering is often the whole story. Two strategies can have identical expected return and utterly different risk profiles. Variance is how we quantify that wandering, and covariance is how we quantify whether two wandering things wander *together*. Nothing in modern portfolio theory, risk management, or hedging works without these two objects.

**Variance.** For a random variable $X$ with mean $\mu = E[X]$, the variance is the expected squared deviation from the mean:
$$\text{Var}(X) = E[(X-\mu)^2] = E[X^2] - (E[X])^2.$$
The second form (expand the square and apply linearity) is the one you'll actually use for computation almost every time — it's algebraically identical but usually far less arithmetic. Variance is in squared units (squared dollars, squared percent), which is awkward to interpret directly, so we usually report the **standard deviation** $\sigma = \sqrt{\text{Var}(X)}$, in the original units. In finance, standard deviation of returns is what everyone calls **volatility**.

Variance does *not* enjoy the free linearity that expectation does. For constants $a, b$:
$$\text{Var}(aX + b) = a^2 \text{Var}(X)$$
— note the shift $b$ vanishes entirely (shifting a distribution doesn't change its spread) and the scale $a$ gets squared. For two random variables, the general formula is:
$$\text{Var}(X+Y) = \text{Var}(X) + \text{Var}(Y) + 2\,\text{Cov}(X,Y),$$
and this cross term is precisely why we need a new concept.

**Covariance.** The covariance between $X$ and $Y$ measures whether they tend to move in the same direction (positive), opposite directions (negative), or show no linear relationship (near zero):
$$\text{Cov}(X,Y) = E[(X-\mu_X)(Y-\mu_Y)] = E[XY] - E[X]E[Y].$$
Notice $\text{Cov}(X,X) = \text{Var}(X)$ — variance is just a special case of covariance. If $X$ and $Y$ are independent, $\text{Cov}(X,Y) = 0$ (since $E[XY] = E[X]E[Y]$ under independence). **The converse is false** — zero covariance does not imply independence, only the absence of a *linear* relationship. Two variables can be perfectly dependent (say, $Y = X^2$ for symmetric $X$ centered at zero) and still have exactly zero covariance. This gap between "uncorrelated" and "independent" is one of the most-tested distinctions in quant interviews, and it matters practically too: correlation-based hedges can miss real nonlinear dependence that only shows up in the tails.

**Correlation.** Covariance's units (product of $X$'s and $Y$'s units) make it hard to compare across pairs of variables. The **correlation coefficient** rescales it to a clean, unitless number between $-1$ and $1$:
$$\rho_{X,Y} = \frac{\text{Cov}(X,Y)}{\sigma_X \sigma_Y}.$$
$\rho = 1$ means a perfect positive linear relationship, $\rho = -1$ a perfect negative one, $\rho = 0$ means no linear relationship. Correlation is the single number that shows up everywhere in portfolio construction, and its interpretation is entirely about *linear* co-movement — a subtlety we'll push further in Lesson 9 on joint distributions and again in Lesson 8 when tail dependence breaks the clean correlation story.

**Why this is the mathematical foundation of diversification.** Consider a two-asset portfolio with weights $w_1, w_2$ (summing to 1) in assets with returns $R_1, R_2$. Portfolio variance is:
$$\text{Var}(w_1 R_1 + w_2 R_2) = w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \,\text{Cov}(R_1, R_2).$$
If $\rho < 1$ (assets aren't perfectly correlated), this sum is strictly less than the naive weighted-average variance $(w_1\sigma_1 + w_2\sigma_2)^2$ you'd get if risks just added up linearly. That gap — the "diversification benefit" — is not a hand-wavy concept; it's a direct algebraic consequence of the cross term in the variance formula, and it shrinks toward zero as $\rho \to 1$. This is *the* mathematical reason "don't put all your eggs in one basket" works quantitatively, and it's why the entire discipline of portfolio construction is, underneath the jargon, an optimization problem over a covariance matrix.

**Why correlation is dangerous, not just useful.** Correlation estimated from historical data is itself a random quantity with sampling error (foreshadowing Lesson 10), and it is famously unstable exactly when you need it most: correlations between risky assets tend to be low in calm markets and spike toward 1 in crises, as everyone sells everything simultaneously to raise cash. A risk model built on a calm-period correlation matrix will badly underestimate the variance of a portfolio during a stress event, because the true cross term $2w_1w_2\text{Cov}(R_1,R_2)$ is much larger than the model assumed. This "correlation breakdown" phenomenon is a leading real-world cause of risk models failing exactly during the periods they're supposed to protect against — a theme that connects directly to the fat-tails discussion in Lesson 8.

**The covariance matrix.** For a portfolio of $n$ assets, all pairwise variances and covariances are organized into an $n \times n$ covariance matrix $\Sigma$, where $\Sigma_{ii} = \text{Var}(R_i)$ and $\Sigma_{ij} = \text{Cov}(R_i, R_j)$. Portfolio variance for weight vector $w$ is the compact quadratic form $w^T \Sigma w$ — this single expression is the mathematical heart of mean-variance optimization (Markowitz portfolio theory), which you'll meet formally in a later stage of this curriculum, but it is entirely built from the two concepts in this lesson. Understanding variance and covariance cold, including exactly what they do and don't tell you, is a prerequisite for every risk model you'll ever build or trust.

## Examples

**Example 1 — Computing variance directly.**
A trade's P&L $X$ takes values $-100, 0, 200$ with probabilities $0.3, 0.4, 0.3$. Find $\text{Var}(X)$.
$E[X] = 0.3(-100)+0.4(0)+0.3(200) = -30+0+60=30$.
$E[X^2] = 0.3(10000)+0.4(0)+0.3(40000) = 3000+0+12000=15000$.
$\text{Var}(X) = 15000 - 30^2 = 15000-900=14100$. Standard deviation $\sigma = \sqrt{14100}\approx 118.7$.
*Why this matters on a desk*: an average trade P&L of \$30 with a standard deviation near \$119 tells you this bet's typical swing dwarfs its typical gain — a Sharpe-type ratio built from these two numbers (covered formally later) would already flag this as noisy compared to its edge.

**Example 2 — Diversification benefit, concretely.**
Two strategies each have $\sigma = 10\%$ annualized volatility. Compare an equal-weight (50/50) combined portfolio's volatility when $\rho = 1$ versus $\rho = 0$.
$\text{Var}_{\text{combo}} = 0.5^2(0.10)^2 + 0.5^2(0.10)^2 + 2(0.5)(0.5)\rho(0.10)(0.10) = 0.005 + 0.005\rho$.
At $\rho=1$: $\text{Var} = 0.01 \Rightarrow \sigma = 10\%$ (no benefit — volatility just averages).
At $\rho=0$: $\text{Var} = 0.005 \Rightarrow \sigma = \sqrt{0.005}\approx7.07\%$.
*Why this matters on a desk*: combining two equally-risky, uncorrelated strategies at 50/50 cuts portfolio volatility by roughly 30% for free, with zero change in expected return — this is the single cleanest numerical demonstration of why correlation, not just expected return, drives allocation decisions.

**Example 3 — Covariance and hedge ratios.**
A trader holds a stock position and wants to hedge with a correlated futures contract. Suppose $\text{Var}(\Delta S) = 25$ (stock price change variance), $\text{Var}(\Delta F) = 16$ (futures price change variance), and $\text{Cov}(\Delta S, \Delta F) = 15$. The minimum-variance hedge ratio is $h^* = \text{Cov}(\Delta S,\Delta F)/\text{Var}(\Delta F)$.
$h^* = 15/16 = 0.9375$.
*Why this matters on a desk*: this is literally the formula used to size a futures hedge against a cash position — it falls directly out of minimizing $\text{Var}(\Delta S - h\Delta F)$ over $h$, a one-line calculus exercise once you have variance and covariance in hand.

## Problems

**Problem 1.** A random variable $X$ has $E[X]=50$, $E[X^2]=2600$. Find $\text{Var}(X)$ and $\sigma_X$.

**Problem 2.** Daily returns of two stocks have $\sigma_A = 2\%$, $\sigma_B = 3\%$, and $\rho_{A,B} = 0.4$. Find $\text{Cov}(A,B)$ and the variance of an equally-weighted (50/50) portfolio of the two.

**Problem 3.** If $\text{Var}(X) = 9$ and $Y = 4X - 7$, find $\text{Var}(Y)$ and the correlation $\rho_{X,Y}$ (careful: think about what a linear transformation does to correlation, not just variance).

**Problem 4.** A portfolio manager holds three uncorrelated assets, each with variance 100 (in return-percent-squared units), equally weighted (1/3 each). Find the portfolio variance, and compare it to the case where all three are pairwise correlated at $\rho = 0.6$.

**Problem 5 (brainteaser).** Prove, using only the definition of variance, that $\text{Var}(X) \geq 0$ always, and identify the exact condition under which $\text{Var}(X) = 0$.

**Problem 6 (finance-flavored, harder).** Two trading strategies, X and Y, both have zero covariance with each other ($\text{Cov}(X,Y)=0$), and $Y$ is defined as $Y = X^2 - E[X^2]$ where $X$ has a symmetric distribution around zero (so $E[X]=0$, and by symmetry $E[X^3]=0$). Verify that $\text{Cov}(X,Y) = 0$ using the definition and $E[X^3]=0$, and explain why this does NOT mean $X$ and $Y$ are independent, given that $Y$ is a deterministic function of $X$.

## Solutions

**Solution 1.**
$\text{Var}(X) = E[X^2] - (E[X])^2 = 2600 - 2500 = 100$.
$\sigma_X = \sqrt{100} = 10$.

**Solution 2.**
$\text{Cov}(A,B) = \rho_{A,B}\,\sigma_A\sigma_B = 0.4 \times 0.02 \times 0.03 = 0.00024$.
Portfolio variance: $\text{Var}(0.5A+0.5B) = 0.25(0.02)^2 + 0.25(0.03)^2 + 2(0.5)(0.5)(0.00024)$
$= 0.25(0.0004) + 0.25(0.0009) + 0.00012 = 0.0001 + 0.000225 + 0.00012 = 0.000445$.
Portfolio $\sigma = \sqrt{0.000445} \approx 0.0211$, i.e., about 2.11%, comfortably below the simple average of 2.5%, reflecting the diversification benefit from $\rho = 0.4 < 1$.

**Solution 3.**
$\text{Var}(Y) = \text{Var}(4X - 7) = 4^2\text{Var}(X) = 16 \times 9 = 144$ (the constant $-7$ drops out).
For correlation: a linear transformation $Y = aX+b$ with $a>0$ always gives $\rho_{X,Y} = 1$ exactly (perfect positive linear relationship), since $\text{Cov}(X,Y) = a\,\text{Var}(X)$ and $\sigma_Y = |a|\sigma_X$, so $\rho = \dfrac{a\,\text{Var}(X)}{\sigma_X \cdot a\sigma_X} = 1$ when $a>0$ (it would be $-1$ if $a<0$). Here $a=4>0$, so $\rho_{X,Y}=1$.

**Solution 4.**
Uncorrelated case: $\text{Var} = 3 \times (1/3)^2 \times 100 = 3 \times (1/9) \times 100 = 33.33$.
Correlated case ($\rho=0.6$ pairwise, three pairs): 
$\text{Var} = 3(1/3)^2(100) + 2\binom{3}{2}\text{-pairs terms}$. More directly: $\text{Var} = \sum_i w_i^2\sigma_i^2 + \sum_{i\ne j} w_iw_j\text{Cov}(i,j)$.
Diagonal sum (as above) = 33.33. Off-diagonal: there are $3\times2=6$ ordered pairs $(i,j)$, $i\ne j$, each contributing $w_iw_j\rho\sigma_i\sigma_j = (1/3)(1/3)(0.6)(100) = 20/3 \approx 6.667$ per ordered pair (using $\sigma_i\sigma_j=100$ since variances are 100, so $\sigma_i=\sigma_j=10$, giving $\rho\sigma_i\sigma_j=0.6\times100=60$, times $w_iw_j=1/9$: $60/9\approx6.667$). Six such pairs: $6\times 6.667 = 40$.
Total correlated variance $\approx 33.33+40=73.33$, more than double the uncorrelated case — a stark illustration of how positive correlation among holdings erodes diversification even when individual position sizes and risks are unchanged.

**Solution 5.**
By definition, $\text{Var}(X) = E[(X-\mu)^2]$. The quantity $(X-\mu)^2$ is a square of a real number, hence always $\geq 0$ for every possible outcome of $X$. Since $(X-\mu)^2 \geq 0$ pointwise, its expectation — a probability-weighted average of non-negative numbers — must also be $\geq 0$ (a weighted average of non-negative numbers can never be negative). 
$\text{Var}(X) = 0$ if and only if $(X-\mu)^2 = 0$ with probability 1, i.e., $X = \mu$ with probability 1 — the random variable is degenerate, taking a single fixed value with certainty and never actually varying. This is the formal sense in which variance being zero means "there's no randomness at all left in $X$."

**Solution 6.**
$\text{Cov}(X,Y) = E[XY] - E[X]E[Y]$. Since $E[X]=0$, this reduces to $\text{Cov}(X,Y)=E[XY]=E[X(X^2-E[X^2])] = E[X^3] - E[X]E[X^2] = E[X^3] - 0 = E[X^3]$.
Given the symmetric distribution assumption, $E[X^3]=0$, so $\text{Cov}(X,Y)=0$ exactly.
Yet $Y$ is a deterministic, exact function of $X$ ($Y=X^2-E[X^2]$) — knowing $X$ tells you $Y$ with certainty, the strongest possible form of dependence. This is the canonical proof-by-construction that zero covariance (and hence zero correlation) says nothing about dependence in general — it only rules out *linear* co-movement. The relationship here is purely quadratic (symmetric around the mean), which covariance, being built from a linear inner product, is structurally blind to. Any risk model relying solely on correlation to capture co-movement between two variables like this would completely miss a very real and predictable relationship between them.

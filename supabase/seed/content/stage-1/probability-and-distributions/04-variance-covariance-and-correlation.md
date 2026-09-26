---
title: "Variance, Covariance, and Correlation"
order: 4
est_minutes: 30
---

## Theory

Expectation tells you where a random variable is centered, on average. It tells you nothing about how much it *wanders* around that center — and on a trading desk, the wandering is often the whole story. Two strategies can have identical expected return and utterly different risk profiles. This lesson builds, step by step, the tools that quantify wandering (variance) and shared wandering (covariance and correlation) — nothing in modern portfolio theory, risk management, or hedging works without these.

**Step 1: Build the intuition for "spread" before the formula.** Picture two trade outcomes with the exact same average. Series A always pays exactly \$30, no exceptions. Series B pays one of $-100$, $0$, or $200$ dollars, in some mix that also averages to 30. Both have identical expected value, but they clearly are not the same bet — Series B swings wildly around its average while Series A never moves at all. You need a number that captures this difference, and the natural place to start is with each outcome's *deviation* from the mean, $X - \mu$.

**Step 2: Why you square the deviation.** If you just averaged the raw deviations $X-\mu$, you'd always get exactly zero — positive and negative deviations cancel out, by the very definition of the mean. To measure spread, you need every deviation to count as a positive contribution regardless of direction, so square each deviation first, then average the squares. That's the entire idea behind **variance**:
$$\text{Var}(X) = E[(X-\mu)^2].$$
For actual computation, there's an algebraically identical but usually far less arithmetic-heavy version, obtained by expanding the square and applying linearity from Lesson 3:
$$\text{Var}(X) = E[X^2] - (E[X])^2.$$
You'll use this second form almost every time you compute variance by hand.

**Step 3: Fixing the units problem — standard deviation.** Because variance is built from *squared* deviations, its units are squared too — squared dollars, squared percent — which is awkward to interpret directly (what does "squared percent" even mean to a trader?). Taking the square root brings you back to the original units: $\sigma = \sqrt{\text{Var}(X)}$, the **standard deviation**. In finance, standard deviation of returns is what everyone calls **volatility** — the number quoted on every risk report, precisely because it lives in the same units as the returns themselves.

**Step 4: What happens to variance under simple transformations.** Expectation was linear (Lesson 3) — shifting or scaling a variable shifted or scaled its expectation by exactly the same amount. Variance does *not* enjoy that same free ride, and it's worth seeing precisely how it differs. For constants $a, b$:
$$\text{Var}(aX + b) = a^2 \text{Var}(X).$$
Two things to notice. First, the shift $b$ vanishes entirely — sliding an entire distribution left or right doesn't change how spread out it is, only where it's centered. Second, the scale factor $a$ gets *squared*, not left alone: because variance itself is built from squared deviations, doubling the scale of $X$ quadruples its variance, not merely doubles it.

**Step 5: Combining two random variables — where a new concept becomes necessary.** What is $\text{Var}(X+Y)$? If variance behaved like expectation, you might guess $\text{Var}(X)+\text{Var}(Y)$ and stop there. The general formula has an extra piece:
$$\text{Var}(X+Y) = \text{Var}(X) + \text{Var}(Y) + 2\,\text{Cov}(X,Y).$$
That cross term didn't come from nowhere — it falls straight out of expanding $E[((X-\mu_X)+(Y-\mu_Y))^2]$ the way you'd expand any squared binomial, $(a+b)^2 = a^2+2ab+b^2$. The middle, cross-multiplied piece is precisely why we need a new concept: it captures something $\text{Var}(X)$ and $\text{Var}(Y)$ individually cannot — whether $X$ and $Y$ tend to move together.

**Step 6: Covariance — measuring "move together."** Define covariance directly from that cross term:
$$\text{Cov}(X,Y) = E[(X-\mu_X)(Y-\mu_Y)] = E[XY] - E[X]E[Y].$$

![Three scatter plots: positive covariance shows an upward-sloping cloud, zero covariance shows a round cloud, negative covariance shows a downward-sloping cloud](/diagrams/stage-1/probability-and-distributions/04-covariance-sign-scatter.svg)

Work through the sign with concrete cases. If $X$ and $Y$ tend to be above their means at the same time (and below their means at the same time), most of the products $(X-\mu_X)(Y-\mu_Y)$ are positive-times-positive or negative-times-negative — either way positive — so the average is positive: **positive covariance**, the upward-sloping cloud on the left. If one tends to be above its mean exactly when the other is below, the products are consistently negative: **negative covariance**, the downward-sloping cloud on the right. If there's no such pattern, positive and negative products roughly cancel out: covariance near zero, the round cloud in the middle.

A useful special case falls straight out of the definition: setting $Y=X$ gives $\text{Cov}(X,X) = E[(X-\mu_X)^2] = \text{Var}(X)$ — variance is just covariance of a variable with itself. And if $X$ and $Y$ are independent (Lesson 2), then $E[XY]=E[X]E[Y]$, so $\text{Cov}(X,Y)=0$ automatically.

**Step 7: The trap — the converse is false.** It's tempting to read Step 6's last sentence backwards and assume zero covariance means independence. It does not, and this gap is one of the most-tested distinctions in quant interviews. Here's why: covariance only measures *linear* co-movement — it asks "do these two tend to move in a straight-line relationship?" — and says nothing about curved or non-monotonic relationships. Take $Y = X^2$ for a variable $X$ symmetric around zero: when $X$ is very positive, $Y$ is large; when $X$ is very negative, $Y$ is *also* large, since squaring erases the sign. $Y$ is completely determined by $X$ — the strongest possible dependence — yet the positive and negative swings of $X$ contribute canceling terms to the covariance sum, and it works out to exactly zero. Two variables can be perfectly dependent and still show zero covariance. Practically, this matters because correlation-based hedges can miss real nonlinear dependence that only shows up in the tails.

**Step 8: Correlation — fixing covariance's units problem too.** Just like variance had an awkward squared-units problem fixed by taking a square root, covariance has an analogous problem: its units are the *product* of $X$'s and $Y$'s units, which makes it impossible to compare covariances across different pairs of variables (is a covariance of 40 between two stocks "a lot"? You can't tell without more context). The fix is to rescale by both standard deviations, producing a clean, unitless number confined to $[-1,1]$:
$$\rho_{X,Y} = \frac{\text{Cov}(X,Y)}{\sigma_X \sigma_Y}.$$
$\rho = 1$ means a perfect positive linear relationship, $\rho = -1$ a perfect negative one, $\rho = 0$ means no linear relationship. Because it's unitless and bounded, correlation is the single number that shows up everywhere in portfolio construction — but remember Step 7's warning: its interpretation is entirely about *linear* co-movement, a subtlety we'll push further in Lesson 9 on joint distributions and again in Lesson 8 when tail dependence breaks the clean correlation story.

**Step 9: Why this is the mathematical foundation of diversification.** Now put Steps 5 through 8 to work on the question that makes this lesson matter to a trading desk. Consider a two-asset portfolio with weights $w_1, w_2$ (summing to 1) in assets with returns $R_1, R_2$. Applying Step 5's formula directly to the weighted sum $w_1R_1+w_2R_2$:
$$\text{Var}(w_1 R_1 + w_2 R_2) = w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \,\text{Cov}(R_1, R_2).$$
Here's the payoff of building this step by step: if $\rho < 1$ (the assets aren't perfectly correlated), this sum is strictly *less* than the naive weighted-average variance $(w_1\sigma_1 + w_2\sigma_2)^2$ you'd get if risks just added up linearly.

![Curve of combined 50/50 portfolio volatility against correlation, running from about 7% at ρ=0 up to 10% at ρ=1](/diagrams/stage-1/probability-and-distributions/04-diversification-vs-correlation.svg)

That gap — the "diversification benefit," plotted here for two 10%-vol strategies as $\rho$ ranges from $-1$ to $1$ — is not a hand-wavy concept; it's a direct algebraic consequence of the cross term in Step 5's formula, and it shrinks to zero exactly at $\rho=1$, where the curve touches the flat 10% line. This is *the* mathematical reason "don't put all your eggs in one basket" works quantitatively, and it's why the entire discipline of portfolio construction is, underneath the jargon, an optimization problem over a covariance matrix (Step 11 below).

**Step 10: Why correlation is dangerous, not just useful.** Correlation estimated from historical data is itself a random quantity with sampling error (foreshadowing Lesson 10), and it is famously unstable exactly when you need it most: correlations between risky assets tend to be low in calm markets and spike toward 1 in crises, as everyone sells everything simultaneously to raise cash. A risk model built on a calm-period correlation matrix will badly underestimate the variance of a portfolio during a stress event, because the true cross term $2w_1w_2\text{Cov}(R_1,R_2)$ in Step 9's formula is much larger than the model assumed. This "correlation breakdown" phenomenon is a leading real-world cause of risk models failing exactly during the periods they're supposed to protect against — a theme that connects directly to the fat-tails discussion in Lesson 8.

**Step 11: Scaling up — the covariance matrix.** Steps 6 through 9 handled two assets at a time. For a real portfolio of $n$ assets, you need every pairwise variance and covariance simultaneously, organized into an $n \times n$ **covariance matrix** $\Sigma$, where the diagonal entries are variances ($\Sigma_{ii} = \text{Var}(R_i)$) and the off-diagonal entries are covariances ($\Sigma_{ij} = \text{Cov}(R_i, R_j)$). Portfolio variance for a weight vector $w$ collapses into the compact quadratic form $w^T \Sigma w$ — nothing more than Step 9's two-asset formula generalized to handle every pair simultaneously. This single expression is the mathematical heart of mean-variance optimization (Markowitz portfolio theory), which you'll meet formally in a later stage of this curriculum, but it is entirely built from the two concepts in this lesson. Understanding variance and covariance cold, including exactly what they do and don't tell you, is a prerequisite for every risk model you'll ever build or trust.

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

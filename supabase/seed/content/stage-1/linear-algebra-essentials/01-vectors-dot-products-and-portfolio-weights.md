---
title: "Vectors, Dot Products, and Portfolio Weights"
order: 1
est_minutes: 25
---

## Theory

Let's start with the object you'll use more than any other in this whole curriculum: the vector. Forget the physics-class arrows for a second. A vector is just an ordered list of numbers. If you hold four positions — say Apple, Nvidia, a Treasury bond ETF, and cash — your portfolio can be written as a vector of dollar amounts:

$$v = \begin{bmatrix} 40{,}000 \\ 25{,}000 \\ 20{,}000 \\ 15{,}000 \end{bmatrix}$$

That's it. Four numbers, one for each asset, in a fixed order that you define. The "order" part matters — a vector isn't a bag of numbers, it's a list where position has meaning. Position 1 is always AAPL, position 2 is always NVDA, and so on, for every vector you ever compare to this one.

The first thing you do with a dollar-amount vector like this is normalize it into a **weight vector**. Divide every entry by the total portfolio value (\$100,000 here):

$$w = \begin{bmatrix} 0.40 \\ 0.25 \\ 0.20 \\ 0.15 \end{bmatrix}$$

Notice the entries sum to 1. That's not a coincidence, it's the defining property of a weight vector: it tells you what fraction of the book is riding on each asset, and the fractions have to add up to the whole book. Every portfolio you'll ever analyze — a stat-arb book, a risk-parity fund, a simple 60/40 — is, at its core, a weight vector sitting on top of a list of assets.

Now, two operations you need cold.

**Vector addition and scalar multiplication.** You add vectors entry by entry, and you scale a vector by multiplying every entry by the same number. If you want to double your position sizes, you compute $2w$. If you want to combine two sub-portfolios into one book, you add their dollar vectors. This is completely mechanical, but it's the foundation for the idea that portfolios are *linear combinations* of positions — a concept that becomes important the moment you start thinking about factor exposures (lesson 3) and hedging.

**The dot product.** This is the one operation that does more work in quant finance than any other piece of linear algebra. For two vectors $a$ and $b$ of the same length $n$:

$$a \cdot b = a^T b = \sum_{i=1}^n a_i b_i$$

You multiply corresponding entries and sum the results. Geometrically, the dot product measures how much two vectors point in the same direction — it's related to the angle between them via $a \cdot b = \|a\|\|b\|\cos\theta$. But in trading, you'll use it constantly in a much more literal, arithmetic sense: it's a **weighted sum**.

Here's the single most important application, and the reason this lesson exists: **expected portfolio return is a dot product.** If $w$ is your weight vector and $r$ is a vector of expected (or realized) returns for the same assets in the same order, then your portfolio return is:

$$R_p = w^T r = \sum_{i=1}^n w_i r_i$$

That's the whole idea of "portfolio return" compressed into one line of algebra. No matter how many assets you hold — four or four thousand — the portfolio return is always just the dot product of the weight vector and the return vector. This is why quants don't think of a portfolio as "a bunch of trades," they think of it as a single vector living in a space with as many dimensions as there are assets in the universe.

A second core idea: **vector length (norm)**. The norm of a vector is $\|v\| = \sqrt{v \cdot v} = \sqrt{\sum v_i^2}$. For a weight vector, the squared norm $\|w\|^2 = \sum w_i^2$ shows up constantly as a crude concentration measure — it's the basis of the Herfindahl index used to measure how diversified (or concentrated) a portfolio is. A portfolio split evenly across $n$ names has $\|w\|^2 = 1/n$; a portfolio that's 100% one name has $\|w\|^2 = 1$. Small norm, diversified; norm close to 1, concentrated. You'll see this idea again when we get to quadratic forms and portfolio variance in lesson 8 — variance itself is built from squared terms in exactly this spirit.

One more thing worth internalizing early: **orthogonality**. Two vectors are orthogonal if $a \cdot b = 0$. In trading terms, this is the mathematical definition of "market-neutral with respect to a factor" — if your position vector has zero dot product with a factor-exposure vector, you have no net exposure to that factor. A dollar-neutral long/short book, for instance, is constructed so that its weight vector's dot product with the "all ones" vector is zero: $w^T \mathbf{1} = 0$, meaning longs and shorts cancel in dollar terms. Keep that in the back of your mind — we'll build on it heavily once we get to matrices and factor models.

The desk-level takeaway: every time you see "portfolio return," "portfolio exposure," or "net exposure to X," someone is computing a dot product, whether they call it that or not. Getting fluent with $w^T r$ now makes matrix multiplication (which is just a bundle of dot products) feel obvious later instead of mysterious.

## Examples

**Example 1 — Basic dot product.**
Let $a = \begin{bmatrix} 2 \\ -1 \\ 3 \end{bmatrix}$ and $b = \begin{bmatrix} 4 \\ 5 \\ -2 \end{bmatrix}$.

$$a \cdot b = (2)(4) + (-1)(5) + (3)(-2) = 8 - 5 - 6 = -3$$

*Why this matters on a desk:* this is the exact arithmetic you run, entry by entry, whenever you compute a weighted sum of anything — P&L contributions, factor loadings, risk contributions. Get comfortable doing it by hand for 3-4 entries; for real books it's just the same loop run thousands of times.

**Example 2 — Portfolio return from weights and returns.**
You run a 3-asset portfolio with weights $w = \begin{bmatrix} 0.5 \\ 0.3 \\ 0.2 \end{bmatrix}$ (50% in Asset A, 30% in Asset B, 20% in Asset C). Over the month, the assets returned $r = \begin{bmatrix} 0.08 \\ -0.02 \\ 0.05 \end{bmatrix}$ (8%, -2%, 5%).

$$R_p = w^T r = (0.5)(0.08) + (0.3)(-0.02) + (0.2)(0.05) = 0.04 - 0.006 + 0.01 = 0.044$$

Your portfolio returned 4.4% for the month.

*Why this matters on a desk:* this is literally the formula behind every "portfolio performance" number you'll ever see on a risk report. Attribution reports just break this same sum into pieces — Asset A "contributed" 4.0 percentage points, Asset B contributed -0.6, Asset C contributed 1.0, and they sum to 4.4%.

**Example 3 — Checking dollar-neutrality with a dot product.**
A long/short book has positions (in $ thousands) $p = \begin{bmatrix} 100 \\ 60 \\ -80 \\ -80 \end{bmatrix} across four names. Check whether the book is dollar-neutral by taking the dot product with the all-ones vector $\mathbf{1} = \begin{bmatrix}1\\1\\1\\1\end{bmatrix}$:

$$p \cdot \mathbf{1} = 100 + 60 - 80 - 80 = 0$$

The book is exactly dollar-neutral — gross longs ($160k) equal gross shorts ($160k).

*Why this matters on a desk:* risk managers check net exposure constraints exactly this way — a dot product against a vector of 1's (or against a sector/factor indicator vector) is the fastest way to verify a neutrality constraint is actually being respected in real time.

## Problems

**Problem 1.** Compute the dot product of $a = \begin{bmatrix} 1 \\ 6 \\ -2 \end{bmatrix}$ and $b = \begin{bmatrix} 3 \\ -1 \\ 4 \end{bmatrix}$.

**Problem 2.** A portfolio holds dollar amounts $v = \begin{bmatrix} 30{,}000 \\ 50{,}000 \\ 20{,}000 \end{bmatrix}$ across three assets. Compute the weight vector $w$.

**Problem 3.** Using the weight vector from Problem 2 and expected returns $r = \begin{bmatrix} 0.10 \\ 0.04 \\ -0.06 \end{bmatrix}$, compute the expected portfolio return $w^T r$.

**Problem 4.** Compute the Euclidean norm $\|v\|$ of $v = \begin{bmatrix} 3 \\ 4 \\ 0 \end{bmatrix}$, and the squared norm $\|w\|^2$ of the weight vector $w = \begin{bmatrix} 0.6 \\ 0.3 \\ 0.1 \end{bmatrix}$. Which of two portfolios is more concentrated: this one, or an equal-weight portfolio across the same 3 assets?

**Problem 5.** A long/short book has positions $p = \begin{bmatrix} 120 \\ -50 \\ -70 \\ 40 \\ -40 \end{bmatrix}$ (in \$ thousands). Is the book dollar-neutral? If not, what is the net dollar exposure?

**Problem 6 (harder, finance-flavored).** You manage a portfolio with weights $w = \begin{bmatrix} 0.25 \\ 0.25 \\ 0.25 \\ 0.25 \end{bmatrix}$ across four assets. Asset 4 is a hedge with returns that are the exact opposite of Asset 1's, i.e., if Asset 1 returns $x$, Asset 4 returns $-x$. Show algebraically (using the dot product formula for portfolio return) why any return realization of Asset 1, call it $x$, contributes zero net effect to $R_p$ from the combined Asset 1 + Asset 4 position, regardless of the value of $x$. Then compute $R_p$ if Asset 2 returns 6% and Asset 3 returns -2% (Asset 1 = $x$, Asset 4 = $-x$, for any $x$).

## Solutions

**Solution 1.**
$$a \cdot b = (1)(3) + (6)(-1) + (-2)(4) = 3 - 6 - 8 = -11$$

**Solution 2.**
Total portfolio value: $30{,}000 + 50{,}000 + 20{,}000 = 100{,}000$.
$$w = \begin{bmatrix} 30{,}000/100{,}000 \\ 50{,}000/100{,}000 \\ 20{,}000/100{,}000 \end{bmatrix} = \begin{bmatrix} 0.30 \\ 0.50 \\ 0.20 \end{bmatrix}$$
Check: $0.30 + 0.50 + 0.20 = 1.00$. Good.

**Solution 3.**
$$w^T r = (0.30)(0.10) + (0.50)(0.04) + (0.20)(-0.06) = 0.030 + 0.020 - 0.012 = 0.038$$
Expected portfolio return is 3.8%.

**Solution 4.**
$$\|v\| = \sqrt{3^2 + 4^2 + 0^2} = \sqrt{9+16+0} = \sqrt{25} = 5$$
$$\|w\|^2 = 0.6^2 + 0.3^2 + 0.1^2 = 0.36 + 0.09 + 0.01 = 0.46$$
Compare to equal weight across 3 assets: $w_{eq} = (1/3, 1/3, 1/3)$, so $\|w_{eq}\|^2 = 3 \times (1/3)^2 = 1/3 \approx 0.333$.
Since $0.46 > 0.333$, the given portfolio ($0.6/0.3/0.1$) is more concentrated than the equal-weight portfolio.

**Solution 5.**
$$p \cdot \mathbf{1} = 120 - 50 - 70 + 40 - 40 = 0$$
Step by step: $120 - 50 = 70$; $70 - 70 = 0$; $0 + 40 = 40$; $40 - 40 = 0$.
The book is dollar-neutral — net exposure is \$0.

**Solution 6.**
Write out the contribution of positions 1 and 4 to $R_p = w^T r$:
$$w_1 r_1 + w_4 r_4 = (0.25)(x) + (0.25)(-x) = 0.25x - 0.25x = 0$$
This is zero for *any* value of $x$, because the two weights are equal (both 0.25) and the returns are exact negatives of each other. Algebraically, whatever Asset 1 contributes, Asset 4 subtracts back out exactly — that's the definition of a perfect hedge at equal weight.
Now with Asset 2 = 6% and Asset 3 = -2%:
$$R_p = 0 + (0.25)(0.06) + (0.25)(-0.02) = 0.015 - 0.005 = 0.010$$
$R_p = 1.0\%$, entirely driven by Assets 2 and 3, regardless of what $x$ turns out to be. This is the algebraic backbone of hedge construction: pair positions so their weighted contributions cancel, and your portfolio return becomes insensitive to that risk source.

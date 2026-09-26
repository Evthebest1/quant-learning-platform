---
title: "Quadratic Forms and Portfolio Variance"
order: 8
est_minutes: 30
---

## Theory

Every lesson in this course has been building toward one formula. If you've ever seen a risk report quote "portfolio volatility" or "portfolio variance," the number came from exactly this expression:

$$\sigma_p^2 = w^T \Sigma w$$

where $w$ is your weight vector (lesson 1) and $\Sigma$ is the covariance matrix (lesson 3). This lesson is entirely about understanding this one formula — where it comes from, how to compute it by hand, and why its structure (a **quadratic form**) tells you something deep about risk that no other formula in this course does.

**Step 1: build the idea of a quadratic form on a concrete number first.** Suppose $x_1 = 3$. The plain number $x_1$ is "degree 1" — nothing fancy. But $x_1^2 = 9$ is "degree 2" — you multiplied the variable by itself. A **quadratic form** is what happens when you generalize squaring a single number to squaring (and cross-multiplying) an entire vector's worth of entries, using a matrix to control exactly how the entries get combined.

**Step 2: the formal definition, and expanding it to see why the name fits.** For a square matrix $M$ and a vector $x$, the expression $x^TMx$ is called a quadratic form. Don't just accept that label — expand it for a 2×2 case and watch what comes out. With $M=\begin{bmatrix}a&b\\c&d\end{bmatrix}$ and $x=\begin{bmatrix}x_1\\x_2\end{bmatrix}$:

$$x^TMx = ax_1^2 + (b+c)x_1x_2 + dx_2^2$$

Look at every term: $ax_1^2$ and $dx_2^2$ are squared terms, and $(b+c)x_1x_2$ is a cross term — but notice there is nothing of degree 1 (no lone $x_1$ or $x_2$) and nothing constant. Every single term is degree 2 in the entries of $x$, exactly matching Step 1's idea of "squaring," just spread across two variables instead of one. Compare this to the dot product from lesson 1 ($a \cdot b$, degree 1 in each vector) and matrix-vector multiplication ($Ax$, also degree 1) — a quadratic form is a genuinely different, higher-order object, built by sandwiching a matrix between a vector and its own transpose.

**Step 3: deriving $w^T\Sigma w$ from first principles, not memorizing it.** This formula isn't something to memorize blindly — it falls directly out of the ordinary statistical definition of variance, so let's walk through that derivation rather than asserting the result. Start from what you already know: portfolio return is $R_p = w^Tr = \sum_i w_ir_i$ (lesson 1) — a weighted sum of the individual asset returns.

Now recall (or accept as a standard statistics fact) that the variance of a weighted sum of random variables expands into a double sum over every pair of variables, weighted by their covariance:

$$\text{Var}(R_p) = \text{Var}\left(\sum_i w_i r_i\right) = \sum_i\sum_j w_iw_j\,\text{Cov}(r_i,r_j) = \sum_i\sum_j w_iw_j\Sigma_{ij}$$

Unpack what that double sum actually contains: the terms where $i=j$ are just $w_i^2\text{Var}(r_i)$ — each asset's own variance, weighted by its squared weight. The terms where $i \ne j$ are the cross-covariance pieces — every pair of *different* assets, weighted by both of their weights together. Now compare that expanded double sum to Step 2's expansion of $w^T\Sigma w$: they are identical, term for term. So portfolio variance being a quadratic form isn't a coincidence or a loose analogy — it's a direct algebraic consequence of "variance of a sum involves every pairwise covariance," restated compactly using matrix notation. Every diversification benefit, every hedge, every risk reduction a portfolio manager has ever described qualitatively is hiding inside this double sum.

Picture $w^T\Sigma w$ as literally tracing out ellipses in weight space — using the $\Sigma=\begin{bmatrix}4&1\\1&9\end{bmatrix}$ from Example 1 below, the weight point $w=(0.6,0.4)$ sits exactly on the $\sigma_p^2=3.36$ contour:

![Concentric ellipse contours of portfolio variance over weight space, with the point w=(0.6, 0.4) marked on the 3.36 contour](/diagrams/stage-1/linear-algebra-essentials/08-portfolio-variance-contour.svg)

**Step 4: connecting this straight back to eigenvalues — now provable in one line.** In lesson 6, you were told (but not shown) that if $v$ is a unit eigenvector of $\Sigma$ with eigenvalue $\lambda$, the "synthetic portfolio" $v$ has variance exactly $\lambda$. With the quadratic form in hand, you can now prove that claim yourself, step by step:

$$v^T\Sigma v = v^T(\lambda v) = \lambda(v^Tv) = \lambda\|v\|^2 = \lambda \cdot 1 = \lambda$$

Walk through each equals sign: the first substitutes $\Sigma v = \lambda v$, the definition of an eigenvector from lesson 6. The second pulls the scalar $\lambda$ out front, since it multiplies every entry uniformly. The third recognizes $v^Tv$ as exactly $\|v\|^2$ (the squared norm from lesson 1, since $v^Tv$ is $v$ dotted with itself). The fourth uses the fact that $v$ was chosen to have unit length, so $\|v\|^2 = 1$. The whole chain collapses to $\lambda$. *Why does this matter beyond being tidy algebra?* It's the rigorous reason PCA (lesson 7) genuinely finds "directions of maximum variance," not just directions that happen to look important: among all unit vectors, the quadratic form $w^T\Sigma w$ is maximized exactly at the top eigenvector, and that maximum value is exactly the top eigenvalue. Quadratic forms are the rigorous justification for everything lessons 6 and 7 asserted intuitively without proof.

**Step 5: positive semi-definiteness — the property that makes $\Sigma$ a legitimate covariance matrix at all.** Here's a basic fact worth stating plainly: variance can never be negative — there's no such thing as "negative wiggle." Since $\sigma_p^2 = w^T\Sigma w$ represents a variance for *any* weight vector $w$ you might choose, a legitimate covariance matrix must satisfy $w^T\Sigma w \ge 0$ for every possible $w$, with no exceptions. A symmetric matrix with this property is called **positive semi-definite** (PSD); if the inequality is strict ($>0$) for every nonzero $w$, it's called **positive definite**.

This connects directly back to lesson 6: a symmetric matrix is PSD if and only if *all* of its eigenvalues are $\ge 0$ (and positive definite if all eigenvalues are strictly $>0$). That gives you a completely mechanical, no-judgment-required test — scan the eigenvalues, flag any negative one:

![Bar charts comparing a valid covariance matrix with two positive eigenvalues against an invalid one with a negative eigenvalue flagged in red](/diagrams/stage-1/linear-algebra-essentials/08-psd-vs-not-eigenvalues.svg)

It's not just an odd result when one is negative — it's internally inconsistent, because Step 4's logic means that eigenvalue equals the variance of some specific portfolio combination, and a negative variance is nonsense. This exact check is a standard sanity test quants run on any estimated covariance matrix before trusting it inside an optimizer.

**Step 6: pushing one level further — which asset is actually driving the risk?** Once you have $\sigma_p^2 = w^T\Sigma w$, you can ask a sharper, more useful question: how much does *each individual asset* contribute to that total portfolio variance? Start with $\Sigma w$ — plain matrix-vector multiplication from lesson 2 — which produces a vector with one entry per asset. Each entry of $\Sigma w$ is called that asset's **marginal contribution to variance** (formally, $\partial \sigma_p^2/\partial w_i = 2(\Sigma w)_i$, though you don't need calculus to use the result). Multiply each entry of $\Sigma w$ by that same asset's weight $w_i$, and sum across all assets, and you recover the whole total exactly:

$$w^T(\Sigma w) = \sum_i w_i(\Sigma w)_i = \sigma_p^2$$

Read this as a decomposition, not just an identity: "asset $i$ contributes $w_i(\Sigma w)_i$ to total portfolio variance," and every asset's contribution adds up to the whole. This is exactly what risk-contribution reports show on every institutional risk system, and it's built from nothing more than the pieces of $w^T\Sigma w$ you already know how to compute by hand.

**The full circle.** Lesson 1 gave you $w$ and the dot product. Lessons 2-3 gave you matrices and $\Sigma$. Lessons 4-5 gave you the tools to solve and invert systems (used constantly in portfolio *optimization*, where you minimize $w^T\Sigma w$ subject to constraints — a topic for a later stage, but the objective function is exactly this quadratic form). Lessons 6-7 gave you the structural decomposition of $\Sigma$ into independent risk directions. This lesson ties all of it into the single number that risk management, portfolio construction, and performance attribution all ultimately report: portfolio variance, $w^T\Sigma w$.

## Examples

**Example 1 — Computing portfolio variance directly from the quadratic form.**
Two assets, $\Sigma = \begin{bmatrix} 4 & 1 \\ 1 & 9 \end{bmatrix}$ (variances 4 and 9, covariance 1), weights $w=\begin{bmatrix}0.6\\0.4\end{bmatrix}$.

First compute $\Sigma w$:
$$\Sigma w = \begin{bmatrix} (4)(0.6)+(1)(0.4) \\ (1)(0.6)+(9)(0.4) \end{bmatrix} = \begin{bmatrix} 2.4+0.4 \\ 0.6+3.6 \end{bmatrix} = \begin{bmatrix} 2.8 \\ 4.2 \end{bmatrix}$$

Then $w^T(\Sigma w)$:
$$\sigma_p^2 = (0.6)(2.8)+(0.4)(4.2) = 1.68+1.68 = 3.36$$

Portfolio variance is 3.36 (portfolio volatility $=\sqrt{3.36}\approx1.833$).

*Why this matters on a desk:* this two-step "compute $\Sigma w$ first, then dot with $w$" is exactly how you'd hand-verify any risk system's reported portfolio volatility number for a small book.

**Example 2 — Risk contribution breakdown (marginal contribution to variance).**
Using the same $\Sigma w = \begin{bmatrix}2.8\\4.2\end{bmatrix}$ and $w=\begin{bmatrix}0.6\\0.4\end{bmatrix}$ from Example 1, each asset's contribution to total variance is $w_i(\Sigma w)_i$:
Asset 1: $(0.6)(2.8)=1.68$. Asset 2: $(0.4)(4.2)=1.68$.
Check: $1.68+1.68=3.36=\sigma_p^2$ ✓ — contributions sum to the total, exactly as the theory promised.

Interesting result: despite Asset 1 having a *smaller* weight (0.6 vs a natural comparison) and lower own-variance (4 vs 9), it contributes *equally* to total risk as Asset 2, because it carries more portfolio weight to compensate.

*Why this matters on a desk:* "which position is really driving my risk" is answered by exactly this calculation — a position can look small in dollar terms but be a large risk contributor (or vice versa), and $w_i(\Sigma w)_i$ is how you find out.

**Example 3 — Confirming positive definiteness via eigenvalues (a portfolio risk scenario).**
A proposed 2-asset covariance matrix is $\Sigma = \begin{bmatrix} 2 & 3 \\ 3 & 2 \end{bmatrix}$. Before using it in any calculation, check validity.
Trace $=4$, $\det(\Sigma)=(2)(2)-(3)(3)=4-9=-5$.
Characteristic equation: $\lambda^2-4\lambda-5=0 \Rightarrow (\lambda-5)(\lambda+1)=0 \Rightarrow \lambda_1=5,\lambda_2=-1$.
One eigenvalue is **negative** ($-1$). This matrix is NOT positive semi-definite, and therefore cannot be a legitimate covariance matrix — some portfolio combination would be assigned negative variance.
Confirm directly: take $w$ along the $\lambda_2=-1$ eigenvector direction. Solving $(\Sigma+I)v=0$: $\begin{bmatrix}3&3\\3&3\end{bmatrix}v=0 \Rightarrow v_1=-v_2$, e.g. $v=(1,-1)$. Then $v^T\Sigma v = (1)(-1)\cdot(-1)=$ let's just compute directly: $\Sigma v = \begin{bmatrix}2(1)+3(-1)\\3(1)+2(-1)\end{bmatrix}=\begin{bmatrix}-1\\1\end{bmatrix}$, and $v^T(\Sigma v)=(1)(-1)+(-1)(1)=-2 <0$, confirming a negative "variance" for this weight combination — impossible for a real covariance matrix.

*Why this matters on a desk:* this exact check (compute eigenvalues, look for any negative one) is the standard first sanity test before feeding any estimated or stress-adjusted covariance matrix into a portfolio optimizer — a broken $\Sigma$ can otherwise produce optimizer output that looks confident but is built on nonsense.

## Problems

**Problem 1.** Compute the portfolio variance $w^T\Sigma w$ for $\Sigma = \begin{bmatrix} 5 & 2 \\ 2 & 3 \end{bmatrix}$ and $w = \begin{bmatrix} 0.5 \\ 0.5 \end{bmatrix}$.

**Problem 2.** For the same $\Sigma$ and $w$ as Problem 1, compute each asset's contribution to total portfolio variance and verify they sum to your answer from Problem 1.

**Problem 3 (finance-flavored).** A portfolio manager compares two weight schemes on the same $\Sigma = \begin{bmatrix} 4 & -2 \\ -2 & 4 \end{bmatrix}$: Scheme A, $w_A=\begin{bmatrix}0.5\\0.5\end{bmatrix}$, and Scheme B, $w_B=\begin{bmatrix}1\\0\end{bmatrix}$ (all in Asset 1). Compute the portfolio variance under each scheme and explain why Scheme A has lower risk despite holding the same two assets.

**Problem 4.** Check whether $\Sigma = \begin{bmatrix} 3 & 4 \\ 4 & 3 \end{bmatrix}$ is a valid (positive semi-definite) covariance matrix by computing its eigenvalues.

**Problem 5 (finance-flavored, harder).** A 3-asset portfolio has $\Sigma = \begin{bmatrix} 4 & 0 & 0 \\ 0 & 9 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ (a diagonal covariance matrix — no correlation between any pair of assets) and weights $w=\begin{bmatrix}0.5\\0.3\\0.2\end{bmatrix}$. Compute $\sigma_p^2$, and explain in one sentence why a diagonal $\Sigma$ makes the quadratic form collapse to a simple weighted sum of $w_i^2\Sigma_{ii}$ terms with no cross terms.

**Problem 6.** Prove algebraically (general $n$, not a specific numeric example) that if $\Sigma$ is diagonal with entries $\sigma_1^2,\ldots,\sigma_n^2$ on the diagonal, then $w^T\Sigma w = \sum_{i=1}^n w_i^2\sigma_i^2$, starting from the double-sum definition $w^T\Sigma w = \sum_i\sum_j w_iw_j\Sigma_{ij}$.

## Solutions

**Solution 1.**
$$\Sigma w = \begin{bmatrix} 5(0.5)+2(0.5) \\ 2(0.5)+3(0.5) \end{bmatrix} = \begin{bmatrix} 3.5 \\ 2.5 \end{bmatrix}$$
$$\sigma_p^2 = w^T(\Sigma w) = (0.5)(3.5)+(0.5)(2.5) = 1.75+1.25 = 3.0$$

**Solution 2.**
Contribution of Asset 1: $w_1(\Sigma w)_1 = (0.5)(3.5)=1.75$.
Contribution of Asset 2: $w_2(\Sigma w)_2 = (0.5)(2.5)=1.25$.
Sum: $1.75+1.25=3.0$, matching Solution 1 exactly.

**Solution 3.**
Scheme A: $\Sigma w_A = \begin{bmatrix}4(0.5)+(-2)(0.5)\\-2(0.5)+4(0.5)\end{bmatrix}=\begin{bmatrix}2-1\\-1+2\end{bmatrix}=\begin{bmatrix}1\\1\end{bmatrix}$.
$$\sigma_{p,A}^2 = (0.5)(1)+(0.5)(1) = 1.0$$
Scheme B: $\Sigma w_B = \begin{bmatrix}4(1)+(-2)(0)\\-2(1)+4(0)\end{bmatrix}=\begin{bmatrix}4\\-2\end{bmatrix}$.
$$\sigma_{p,B}^2 = (1)(4)+(0)(-2) = 4.0$$
Scheme A's variance (1.0) is much lower than Scheme B's (4.0), even though both assets individually have variance 4. This is because the two assets have **negative covariance** ($-2$): holding them together (Scheme A) lets their fluctuations partly cancel out (diversification), while Scheme B is fully concentrated in Asset 1 and gets none of that offsetting benefit — it's exposed to Asset 1's full standalone variance of 4.

**Solution 4.**
Trace $=6$, $\det(\Sigma)=(3)(3)-(4)(4)=9-16=-7$.
$\lambda^2-6\lambda-7=0 \Rightarrow (\lambda-7)(\lambda+1)=0 \Rightarrow \lambda_1=7,\lambda_2=-1$.
Since $\lambda_2=-1<0$, this matrix is **not** positive semi-definite — it is not a valid covariance matrix.

**Solution 5.**
$$\Sigma w = \begin{bmatrix} 4(0.5) \\ 9(0.3) \\ 1(0.2) \end{bmatrix} = \begin{bmatrix} 2.0 \\ 2.7 \\ 0.2 \end{bmatrix}$$
$$\sigma_p^2 = (0.5)(2.0)+(0.3)(2.7)+(0.2)(0.2) = 1.0+0.81+0.04 = 1.85$$
Because $\Sigma$ is diagonal, every off-diagonal entry $\Sigma_{ij}$ ($i\ne j$) is zero, so every cross term $w_iw_j\Sigma_{ij}$ in the double sum vanishes, leaving only the $i=j$ terms $w_i^2\Sigma_{ii}$ — the quadratic form collapses to a simple sum with no diversification cross-terms because there is no covariance between any pair of assets to begin with.

**Solution 6.**
Start from $w^T\Sigma w = \sum_{i=1}^n\sum_{j=1}^n w_iw_j\Sigma_{ij}$. Split the double sum into the diagonal terms ($i=j$) and off-diagonal terms ($i\ne j$):
$$\sum_i\sum_j w_iw_j\Sigma_{ij} = \sum_{i=1}^n w_i^2\Sigma_{ii} + \sum_{i\ne j} w_iw_j\Sigma_{ij}$$
Since $\Sigma$ is diagonal, $\Sigma_{ij}=0$ for every $i\ne j$ by definition, so every term in the second sum is exactly zero:
$$\sum_{i\ne j} w_iw_j\Sigma_{ij} = \sum_{i\ne j} w_iw_j(0) = 0$$
And $\Sigma_{ii}=\sigma_i^2$ by definition of the diagonal entries being the individual variances. Substituting:
$$w^T\Sigma w = \sum_{i=1}^n w_i^2\sigma_i^2 + 0 = \sum_{i=1}^n w_i^2\sigma_i^2$$
which is exactly the claimed identity, and it's the algebraic reason an uncorrelated portfolio's total variance is just a plain weighted sum of squared weights times individual variances — no diversification cross-terms to account for.

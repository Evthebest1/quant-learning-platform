---
title: "Quadratic Forms and Portfolio Variance"
order: 8
est_minutes: 30
---

## Theory

Every lesson in this course has been building toward one formula. If you've ever seen a risk report quote "portfolio volatility" or "portfolio variance," the number came from exactly this expression:

$$\sigma_p^2 = w^T \Sigma w$$

where $w$ is your weight vector (lesson 1) and $\Sigma$ is the covariance matrix (lesson 3). This lesson is entirely about understanding this one formula — where it comes from, how to compute it by hand, and why its structure (a **quadratic form**) tells you something deep about risk that no other formula in this course does.

**What is a quadratic form?** For a square matrix $M$ and a vector $x$, the expression $x^TMx$ is called a quadratic form. Let's expand it for a 2×2 case to see why the name fits. With $M=\begin{bmatrix}a&b\\c&d\end{bmatrix}$ and $x=\begin{bmatrix}x_1\\x_2\end{bmatrix}$:

$$x^TMx = ax_1^2 + (b+c)x_1x_2 + dx_2^2$$

Every term is degree 2 in the entries of $x$ — squared terms and cross terms, but nothing linear, nothing constant. That's what makes it "quadratic." Compare this to the dot product from lesson 1 ($a\cdot b$, degree 1 in each vector) and matrix-vector multiplication ($Ax$, also degree 1) — a quadratic form is a genuinely different, higher-order object, built by sandwiching a matrix between a vector and its own transpose.

**Deriving $w^T\Sigma w$ from first principles.** This isn't a formula to memorize blindly — it falls directly out of the definition of variance. Portfolio return is $R_p = w^Tr = \sum_i w_ir_i$ (lesson 1). Variance of a sum is:

$$\text{Var}(R_p) = \text{Var}\left(\sum_i w_i r_i\right) = \sum_i\sum_j w_iw_j\,\text{Cov}(r_i,r_j) = \sum_i\sum_j w_iw_j\Sigma_{ij}$$

using the standard rule that the variance of a weighted sum expands into a double sum of weighted covariances (where the $i=j$ terms are just $w_i^2\text{Var}(r_i)$, and $i\ne j$ terms are the cross-covariance pieces). Now look closely: $\sum_i\sum_j w_iw_j\Sigma_{ij}$ is *exactly* the expanded form of $w^T\Sigma w$. So portfolio variance being a quadratic form isn't a coincidence or an analogy — it's a direct algebraic consequence of "variance of a sum involves every pairwise covariance," restated compactly using matrix notation. Every diversification benefit, every hedge, every risk reduction you've ever heard a portfolio manager describe qualitatively is hiding inside this double sum.

**Why this connects straight back to eigenvalues.** In lesson 6 we asserted that if $v$ is a unit eigenvector of $\Sigma$ with eigenvalue $\lambda$, the "synthetic portfolio" $v$ has variance exactly $\lambda$. Now you can prove it in one line:

$$v^T\Sigma v = v^T(\lambda v) = \lambda(v^Tv) = \lambda\|v\|^2 = \lambda \cdot 1 = \lambda$$

(using $\Sigma v = \lambda v$ and $\|v\|=1$ for a unit eigenvector). That's it — the quadratic form applied to an eigenvector collapses to just the eigenvalue, because the matrix's action on its own eigenvector is pure scaling. This is why PCA (lesson 7) genuinely finds "directions of maximum variance": among all unit vectors, the quadratic form $w^T\Sigma w$ is maximized exactly at the top eigenvector, and its maximum value is exactly the top eigenvalue. Quadratic forms are the rigorous justification for everything lessons 6 and 7 asserted intuitively.

**Positive semi-definiteness — the property that makes $\Sigma$ a valid covariance matrix.** Variance can never be negative. Since $\sigma_p^2 = w^T\Sigma w$ represents a variance for *any* weight vector $w$, a legitimate covariance matrix must satisfy $w^T\Sigma w \ge 0$ for every possible $w$. A symmetric matrix with this property is called **positive semi-definite** (PSD); if the inequality is strict ($>0$) for every nonzero $w$, it's **positive definite**. This connects directly to lesson 6: a symmetric matrix is PSD if and only if *all* its eigenvalues are $\ge 0$ (and positive definite if all eigenvalues are strictly $>0$). This gives you a completely mechanical test: if you ever compute or receive a supposed "covariance matrix" with a negative eigenvalue, something is broken — it's not internally consistent, because it would imply some portfolio combination has negative variance, which is nonsense. This exact check (negative or zero eigenvalues) is a standard sanity test quants run on any estimated covariance matrix before trusting it in an optimizer.

**Marginal and component contributions to risk.** Once you have $\sigma_p^2 = w^T\Sigma w$, you can ask a sharper question: how much does *each individual asset* contribute to total portfolio variance? The vector $\Sigma w$ (just matrix-vector multiplication, lesson 2) gives each asset's **marginal contribution to variance** — literally $\partial \sigma_p^2/\partial w_i = 2(\Sigma w)_i$. Multiplying entrywise by $w_i$ and summing recovers the total: $w^T(\Sigma w) = \sum_i w_i(\Sigma w)_i = \sigma_p^2$. This decomposition — "asset $i$ contributes $w_i(\Sigma w)_i$ to total portfolio variance" — is exactly what risk-contribution reports show on every institutional risk system, and it's built from nothing more than the pieces of $w^T\Sigma w$ you already know how to compute.

**The full circle.** Lesson 1 gave you $w$ and the dot product. Lessons 2-3 gave you matrices and $\Sigma$. Lesson 4-5 gave you the tools to solve and invert systems (used constantly in portfolio *optimization*, where you minimize $w^T\Sigma w$ subject to constraints — a topic for a later stage, but the objective function is exactly this quadratic form). Lessons 6-7 gave you the structural decomposition of $\Sigma$ into independent risk directions. This lesson ties all of it into the single number that risk management, portfolio construction, and performance attribution all ultimately report: portfolio variance, $w^T\Sigma w$.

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

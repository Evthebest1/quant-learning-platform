---
title: "Eigenvalues and Eigenvectors"
order: 6
est_minutes: 32
---

## Theory

You now know a matrix can rotate, stretch, and mix directions all at once (lesson 2). Eigenvalues and eigenvectors answer a very specific, very valuable question about any square matrix: **are there any special directions that the matrix does NOT rotate or mix — directions it only stretches or shrinks?**

Formally, $v$ (a nonzero vector) is an eigenvector of $A$ with eigenvalue $\lambda$ if:

$$Av = \lambda v$$

In words: applying the matrix to $v$ produces something pointing in exactly the same (or exactly opposite) direction as $v$, just scaled by the number $\lambda$. No rotation, no mixing with other directions — pure stretching. This is a strong, special condition; most vectors get rotated *and* scaled by a general matrix, but eigenvectors are the exceptions that get scaled only.

**Why should you care?** Because for a symmetric matrix — and every covariance matrix is symmetric, as you saw in lesson 3 — the eigenvectors turn out to be **mutually orthogonal** (perpendicular to each other) and there are exactly $n$ of them for an $n\times n$ matrix. This is a genuinely deep fact called the spectral theorem, and it means you can decompose *any* covariance matrix into a set of independent, non-overlapping "pure risk directions." Each eigenvector points along one such direction, and its corresponding eigenvalue tells you exactly how much variance lives along that direction. This is not an abstract curiosity — it is *the* mathematical foundation of Principal Component Analysis (lesson 7) and of how risk managers decompose portfolio risk into independent, ranked sources.

**Computing eigenvalues: the characteristic equation.** Rearrange $Av=\lambda v$ as $(A-\lambda I)v = 0$. For a nonzero $v$ to satisfy this, $(A-\lambda I)$ must be singular (lesson 5!) — otherwise the only solution would be $v=0$. So eigenvalues are exactly the values of $\lambda$ that make $\det(A-\lambda I)=0$. For a 2×2 matrix $A=\begin{bmatrix}a&b\\c&d\end{bmatrix}$:

$$\det(A-\lambda I) = (a-\lambda)(d-\lambda) - bc = \lambda^2 - (a+d)\lambda + (ad-bc) = 0$$

This is called the **characteristic polynomial**, and $(a+d)$ is the **trace** (sum of diagonal entries) while $(ad-bc)$ is the determinant. Note something useful for sanity-checking: the sum of the eigenvalues always equals the trace of $A$, and the product of the eigenvalues always equals $\det(A)$. Once you have a $\lambda$, you find its eigenvector by solving $(A-\lambda I)v=0$ — which, per lesson 4/5, is a system with infinitely many solutions along one direction (that direction *is* the eigenvector, unique only up to scaling).

**Eigenvalues of a covariance matrix are variances along independent directions.** Here's the payoff. Suppose $\Sigma$ is a covariance matrix and $v$ is one of its (unit-length) eigenvectors with eigenvalue $\lambda$. Think of $v$ as defining a "synthetic portfolio" — a specific combination of your assets. The variance of that synthetic portfolio turns out to be exactly $\lambda$ (we'll prove this cleanly using quadratic forms in lesson 8, but you can see the mechanism now: $\Sigma v = \lambda v$ means applying the risk matrix to this special direction just rescales it by $\lambda$, so $\lambda$ literally *is* the variance in that direction). Since a covariance matrix's eigenvectors are orthogonal, this means every covariance matrix, no matter how tangled the correlations look in its raw entries, can be re-expressed as a set of *uncorrelated* synthetic portfolios, each with its own clean variance. Untangling correlated risk into independent, ranked pieces is one of the single most useful things you can do with a covariance matrix, and it falls directly out of the eigenvalue equation.

**Ranking risk: the dominant eigenvalue.** Sort the eigenvalues from largest to smallest: $\lambda_1 \ge \lambda_2 \ge \cdots \ge \lambda_n$. The eigenvector for $\lambda_1$ points along the direction of *maximum* variance in your asset universe — the single combination of assets that swings the most. In real equity covariance matrices, this direction is almost always dominated by broad market moves (everything selling off or rallying together), which is why "the market factor" so often emerges naturally as the top eigenvector rather than being hand-picked. Smaller eigenvalues correspond to progressively more localized, idiosyncratic risk directions.

**Diagonalization, briefly.** If you collect all $n$ orthonormal eigenvectors as columns of a matrix $Q$, and put the eigenvalues on the diagonal of a matrix $\Lambda$, then for a symmetric matrix:

$$\Sigma = Q\Lambda Q^T$$

This is called an eigen-decomposition, and it's an exact rewriting of $\Sigma$ — no information lost, no approximation. It says: "to understand this covariance matrix, first rotate into the eigenvector basis ($Q^T$), where risk is purely diagonal (just $\Lambda$, no cross-terms), then rotate back ($Q$)." This single equation is the mathematical bridge to lesson 7 (PCA is *exactly* this decomposition, with a specific interpretation layered on top) and lesson 8 (quadratic forms become trivial to analyze once you're in this rotated, diagonal basis).

**A quick note on non-symmetric matrices.** General (non-symmetric) matrices can have complex eigenvalues, or fewer than $n$ independent eigenvectors, and the clean orthogonal decomposition above doesn't apply. You'll mostly work with symmetric matrices in this curriculum (covariance and correlation matrices are always symmetric), so the guarantees above — real eigenvalues, orthogonal eigenvectors, full decomposition — will hold throughout. Just be aware the clean picture here is a special (though for you, usual) case.

The desk-level takeaway: eigenvalues and eigenvectors of a covariance matrix are not a mathematical curiosity bolted onto finance — they *are* the rigorous version of "what are the real, independent sources of risk in this book, and how big is each one?" Every risk decomposition report that talks about "the first principal risk factor explaining 60% of variance" is reading straight off an eigen-decomposition.

## Examples

**Example 1 — Finding eigenvalues and eigenvectors of a symmetric 2×2 matrix.**
$A = \begin{bmatrix} 4 & 1 \\ 1 & 4 \end{bmatrix}$.
Characteristic equation: $\lambda^2 - (4+4)\lambda + (16-1) = \lambda^2-8\lambda+15=0$.
Factor: $(\lambda-5)(\lambda-3)=0$, so $\lambda_1=5, \lambda_2=3$.
Check: sum $=8=$ trace ✓; product $=15=\det(A)=16-1=15$ ✓.

Eigenvector for $\lambda_1=5$: solve $(A-5I)v=0$: $\begin{bmatrix}-1&1\\1&-1\end{bmatrix}v=0 \Rightarrow -v_1+v_2=0 \Rightarrow v_1=v_2$. Take $v_1=\begin{bmatrix}1\\1\end{bmatrix}$ (normalize later if needed).

Eigenvector for $\lambda_2=3$: solve $(A-3I)v=0$: $\begin{bmatrix}1&1\\1&1\end{bmatrix}v=0 \Rightarrow v_1+v_2=0 \Rightarrow v_1=-v_2$. Take $v_2=\begin{bmatrix}1\\-1\end{bmatrix}$.

Check orthogonality: $(1,1)\cdot(1,-1) = 1-1=0$ ✓.

*Why this matters on a desk:* this is the exact hand-computation you'd run to verify a risk system's principal-component output on a toy 2-asset case before trusting it on a 500-asset covariance matrix.

**Example 2 — Interpreting eigenvalues of a covariance matrix.**
A 2-asset covariance matrix is $\Sigma = \begin{bmatrix} 3 & 2 \\ 2 & 3 \end{bmatrix}$ (in variance units, e.g., %² for clean numbers). Characteristic equation: $\lambda^2-6\lambda+(9-4)=\lambda^2-6\lambda+5=0 \Rightarrow (\lambda-5)(\lambda-1)=0$, so $\lambda_1=5,\lambda_2=1$.
Eigenvector for $\lambda_1=5$: $(\Sigma-5I)v=0 \Rightarrow \begin{bmatrix}-2&2\\2&-2\end{bmatrix}v=0 \Rightarrow v_1=v_2$, direction $(1,1)/\sqrt2$ (normalized) — the "both assets move together" direction.
Eigenvector for $\lambda_2=1$: direction $(1,-1)/\sqrt2$ — the "assets move opposite" direction.

Total variance in the system is $\lambda_1+\lambda_2=6$, matching the trace ($3+3=6$). The first eigenvector explains $5/6\approx83\%$ of total variance — the two assets are dominated by a common, co-moving risk source, with only a small idiosyncratic spread component.

*Why this matters on a desk:* "83% of variance explained by the first factor" is precisely the kind of headline number a risk report gives you, and now you can see it's nothing more than $\lambda_1/(\lambda_1+\lambda_2)$.

**Example 3 — A degenerate case: repeated eigenvalues.**
$\Sigma = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}$ (two uncorrelated assets with identical variance). Characteristic equation: $(2-\lambda)^2=0 \Rightarrow \lambda=2$ (repeated). *Every* nonzero vector is an eigenvector here (check: $\Sigma v = 2v$ for any $v$), because the matrix scales all directions equally — there's no "dominant direction" to find.

*Why this matters on a desk:* when eigenvalues are equal (or very close), PCA (lesson 7) has no reliable way to pick a dominant direction — the "top factor" becomes arbitrary/unstable, which is a genuine practical warning sign when you see near-equal eigenvalues in a real risk decomposition.

## Problems

**Problem 1.** Find the eigenvalues of $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$.

**Problem 2.** Find the eigenvectors corresponding to each eigenvalue found in Problem 1.

**Problem 3.** Verify for your answer to Problems 1-2 that the sum of eigenvalues equals the trace of $A$, and the product equals $\det(A)$.

**Problem 4 (finance-flavored).** A 2-asset covariance matrix is $\Sigma = \begin{bmatrix} 6 & -2 \\ -2 & 3 \end{bmatrix}$. Find its eigenvalues, and compute what fraction of total variance is explained by the largest eigenvalue.

**Problem 5 (finance-flavored, harder).** For the $\Sigma$ in Problem 4, find the eigenvector corresponding to the largest eigenvalue, normalize it to unit length, and interpret it as a synthetic portfolio: does it imply the two assets should be combined with the same sign (both long) or opposite signs (long/short) to capture the dominant risk direction?

**Problem 6.** Explain, without doing any new computation, why a $3\times 3$ covariance matrix with eigenvalues $\lambda_1=10, \lambda_2=0.001, \lambda_3=0.0001$ might indicate a near-singular (ill-conditioned) covariance matrix, connecting this back to lesson 5's discussion of determinants.

## Solutions

**Solution 1.**
Trace $=5+2=7$, $\det(A)=(5)(2)-(2)(2)=10-4=6$.
Characteristic equation: $\lambda^2-7\lambda+6=0 \Rightarrow (\lambda-6)(\lambda-1)=0$.
$$\lambda_1=6, \quad \lambda_2=1$$

**Solution 2.**
For $\lambda_1=6$: $(A-6I)v=0 \Rightarrow \begin{bmatrix}-1&2\\2&-4\end{bmatrix}v=0 \Rightarrow -v_1+2v_2=0 \Rightarrow v_1=2v_2$. Take $v=\begin{bmatrix}2\\1\end{bmatrix}$.
For $\lambda_2=1$: $(A-I)v=0 \Rightarrow \begin{bmatrix}4&2\\2&1\end{bmatrix}v=0 \Rightarrow 4v_1+2v_2=0 \Rightarrow v_2=-2v_1$. Take $v=\begin{bmatrix}1\\-2\end{bmatrix}$.
Check orthogonality: $(2,1)\cdot(1,-2)=2-2=0$ ✓.

**Solution 3.**
Sum: $6+1=7=$ trace ✓. Product: $6\times1=6=\det(A)$ ✓ (computed above as 6).

**Solution 4.**
Trace $=6+3=9$, $\det(\Sigma)=(6)(3)-(-2)(-2)=18-4=14$.
$\lambda^2-9\lambda+14=0 \Rightarrow (\lambda-7)(\lambda-2)=0 \Rightarrow \lambda_1=7,\lambda_2=2$.
Total variance $=9$. Fraction explained by largest eigenvalue: $7/9\approx77.8\%$.

**Solution 5.**
For $\lambda_1=7$: $(\Sigma-7I)v=0 \Rightarrow \begin{bmatrix}-1&-2\\-2&-4\end{bmatrix}v=0 \Rightarrow -v_1-2v_2=0 \Rightarrow v_1=-2v_2$. Take $v=\begin{bmatrix}-2\\1\end{bmatrix}$ (or equivalently $\begin{bmatrix}2\\-1\end{bmatrix}$, same direction).
Normalize: $\|v\|=\sqrt{4+1}=\sqrt5$, so unit eigenvector $\hat v = \begin{bmatrix}-2/\sqrt5\\1/\sqrt5\end{bmatrix}$.
The two entries have **opposite signs** ($-2/\sqrt5$ and $+1/\sqrt5$), meaning the dominant risk direction is a long/short combination (long Asset 2, short Asset 1, or vice versa) — consistent with the negative covariance ($-2$) between the two assets: their biggest combined swings come from moving in opposite directions, not together.

**Solution 6.**
$\det(\Sigma) = \lambda_1\lambda_2\lambda_3$ for any (symmetric) matrix, since the determinant equals the product of the eigenvalues. Here that product is $10 \times 0.001 \times 0.0001 = 0.000001$, an extremely small number relative to the scale of the matrix's largest eigenvalue (10). A determinant that tiny relative to the matrix's overall scale is exactly the ill-conditioning signature from lesson 5 — the matrix is technically invertible ($\det \ne 0$) but numerically very close to singular. Practically, this means two of the three "risk directions" ($\lambda_2$ and $\lambda_3$) carry almost no variance at all, suggesting the underlying assets are nearly perfectly correlated or redundant, and any inverse of $\Sigma$ (e.g., for portfolio optimization) would have huge, unstable entries — a red flag to apply shrinkage before using this matrix in any optimizer.

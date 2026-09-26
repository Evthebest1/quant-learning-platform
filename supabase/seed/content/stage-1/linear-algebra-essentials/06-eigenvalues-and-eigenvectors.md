---
title: "Eigenvalues and Eigenvectors"
order: 6
est_minutes: 32
---

## Theory

You now know a matrix can rotate, stretch, and mix directions all at once (lesson 2). This lesson asks one very specific, very valuable question about any square matrix: **are there any special directions that the matrix does NOT rotate or mix — directions it only stretches or shrinks, leaving them pointing exactly where they started?**

**Step 1: picture the special case before naming it.** For a general vector, multiplying by a matrix can send it off in some new direction entirely — that's the "rotate and mix" behavior from lesson 2. But imagine, for a moment, a vector $v$ that happens to be built exactly right for a particular matrix $A$, such that $Av$ comes back out pointing along the *exact same line* $v$ was already on — just longer, shorter, or flipped to the opposite direction, nothing else. That's an unusually clean, special outcome, and it's rare enough among all possible vectors that it deserves its own name.

**Step 2: the formal definition.** A nonzero vector $v$ is called an **eigenvector** of $A$, with corresponding **eigenvalue** $\lambda$ (a single number), if:

$$Av = \lambda v$$

Read this as: applying the matrix to $v$ produces something pointing in exactly the same (or exactly opposite) direction as $v$ — just scaled by the number $\lambda$. No rotation, no mixing with other directions, pure stretching (or shrinking, or flipping sign if $\lambda$ is negative). This is a strong condition. Most vectors, fed through a general matrix, get rotated *and* scaled at once; eigenvectors are the specific exceptions that get scaled only — the picture below shows exactly this contrast for $A=\begin{bmatrix}4&1\\1&4\end{bmatrix}$ (the matrix from Example 1 below): its two eigenvectors only stretch, while an ordinary vector like $u=(1,0)$ gets rotated into a new direction entirely.

![Left panel: two eigenvectors of A only get longer along their own line. Right panel: a generic vector u gets both rotated and scaled](/diagrams/stage-1/linear-algebra-essentials/06-eigenvectors-unchanged-direction.svg)

**Step 3: why this is worth caring about, not just a curiosity.** Here's the payoff, and it's specific to a structural fact you already know: for a **symmetric** matrix — and every covariance matrix is symmetric, as you saw in lesson 3 — the eigenvectors turn out to be **mutually orthogonal** (perpendicular to each other, in the sense of lesson 1), and there are exactly $n$ of them for an $n \times n$ matrix. This deep result is called the **spectral theorem**, and it means something genuinely useful: you can decompose *any* covariance matrix into a set of independent, non-overlapping "pure risk directions." Each eigenvector points along one such direction, and its eigenvalue tells you exactly how much variance lives along it. This isn't abstract — it is *the* mathematical foundation of Principal Component Analysis (lesson 7) and of how risk managers decompose portfolio risk into independent, ranked sources.

**Step 4: finding eigenvalues — deriving the characteristic equation, one move at a time.** Start from the defining equation $Av = \lambda v$, and rearrange it so everything sits on one side: $Av - \lambda v = 0$, which is the same as $(A - \lambda I)v = 0$ (inserting the identity matrix $I$ from lesson 2 so that $\lambda v$ can be written as $\lambda I v$, matching the shape of $Av$). Now ask: for a *nonzero* $v$ to satisfy $(A-\lambda I)v = 0$, what must be true of the matrix $(A - \lambda I)$? By lesson 4/5 logic, a matrix equation $Mv=0$ with a nonzero solution $v$ requires $M$ to be **singular** — otherwise $v=0$ would be the only solution. So: eigenvalues are exactly the values of $\lambda$ that make $\det(A - \lambda I) = 0$.

For a 2×2 matrix $A = \begin{bmatrix}a&b\\c&d\end{bmatrix}$, write that determinant out using lesson 5's 2×2 formula:

$$\det(A-\lambda I) = (a-\lambda)(d-\lambda) - bc = \lambda^2 - (a+d)\lambda + (ad-bc) = 0$$

This is called the **characteristic polynomial** — an ordinary quadratic equation in $\lambda$, solvable by factoring or the quadratic formula. Two of its pieces are worth naming: $(a+d)$ is called the **trace** of $A$ (just the sum of the diagonal entries), and $(ad-bc)$ is $\det(A)$, the determinant from lesson 5. That gives you a genuinely handy sanity check, worth using every time: the sum of the eigenvalues always equals the trace of $A$, and the product of the eigenvalues always equals $\det(A)$ — check both after every eigenvalue computation you do.

**Step 5: finding the eigenvector once you have an eigenvalue.** Once a specific value of $\lambda$ solves the characteristic equation, plug it back into $(A-\lambda I)v = 0$ and solve for $v$. Per lessons 4 and 5, this is a system with infinitely many solutions all lying along one direction — and that direction *is* the eigenvector, unique only up to scaling (if $v$ is an eigenvector, so is $2v$, or $-v$, or any nonzero multiple of $v$; only the direction matters, not the length).

**Step 6: the actual payoff for risk work — eigenvalues of a covariance matrix are variances.** Suppose $\Sigma$ is a covariance matrix and $v$ is one of its eigenvectors, normalized to unit length ($\|v\| = 1$), with eigenvalue $\lambda$. Think of $v$ as defining a "synthetic portfolio" — a specific combination of your underlying assets. Here's the claim: the variance of that synthetic portfolio is exactly $\lambda$. You'll prove this cleanly using quadratic forms in lesson 8, but you can already see the mechanism: $\Sigma v = \lambda v$ says that applying the risk matrix to this one special direction does nothing but rescale it by $\lambda$ — no mixing with other directions — so $\lambda$ literally *is* the amount of variance concentrated along that direction. Since a covariance matrix's eigenvectors are orthogonal (Step 3), this means every covariance matrix, no matter how tangled the correlations look in its raw entries, can be re-expressed as a set of *uncorrelated* synthetic portfolios, each with its own clean, isolated variance. Untangling correlated risk into independent, ranked pieces is one of the single most useful things you can do with a covariance matrix, and it falls directly out of the eigenvalue equation.

**Step 7: ranking risk by size — the dominant eigenvalue.** Sort the eigenvalues from largest to smallest: $\lambda_1 \ge \lambda_2 \ge \cdots \ge \lambda_n$. By Step 6, the eigenvector attached to $\lambda_1$ points along the single direction of *maximum* variance in your asset universe — the one combination of assets that swings the most. In real equity covariance matrices, this direction is almost always dominated by broad market moves (everything selling off or rallying together), which is why "the market factor" so often emerges naturally as the top eigenvector rather than being hand-picked by a modeler. Smaller eigenvalues correspond to progressively more localized, idiosyncratic risk directions — real but smaller sources of co-movement.

**Step 8: diagonalization — packaging all $n$ eigenvectors together.** If you collect all $n$ orthonormal eigenvectors as columns of a matrix $Q$, and place the eigenvalues along the diagonal of a matrix $\Lambda$ (with zeros elsewhere), then for a symmetric matrix:

$$\Sigma = Q\Lambda Q^T$$

This is called an **eigen-decomposition**, and it's an exact rewriting of $\Sigma$ — no information lost, nothing approximated. Read it as a three-step round trip: $Q^T$ first rotates you into the eigenvector basis, where risk becomes purely diagonal (just $\Lambda$, with zero cross-terms between directions); then $Q$ rotates you back to where you started. This single equation is the mathematical bridge to lesson 7 (PCA is *exactly* this decomposition, with a specific interpretation layered on top) and lesson 8 (quadratic forms become trivial to analyze once you're sitting in this rotated, diagonal basis).

**Step 9: a note on matrices that aren't symmetric.** General (non-symmetric) matrices can have complex eigenvalues, or fewer than $n$ independent eigenvectors, and the clean orthogonal decomposition of Step 8 doesn't apply to them. You'll mostly work with symmetric matrices throughout this curriculum, since covariance and correlation matrices are always symmetric, so the guarantees above — real eigenvalues, orthogonal eigenvectors, a full decomposition — will hold throughout your work here. Just be aware the clean picture in this lesson is a special (though, for your purposes, usual) case.

**The desk-level takeaway.** Eigenvalues and eigenvectors of a covariance matrix are not a mathematical curiosity bolted onto finance — they *are* the rigorous version of "what are the real, independent sources of risk in this book, and how big is each one?" Every risk decomposition report that talks about "the first principal risk factor explaining 60% of variance" is reading straight off an eigen-decomposition.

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

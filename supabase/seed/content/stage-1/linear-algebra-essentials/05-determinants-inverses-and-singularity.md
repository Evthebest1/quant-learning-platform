---
title: "Determinants, Inverses, and When Systems Break Down"
order: 5
est_minutes: 30
---

## Theory

Lesson 4 ended on a cliffhanger: sometimes $Ax=b$ has a unique solution, sometimes none, sometimes infinitely many, and the deciding factor is a property of $A$ itself. This lesson gives that property a name and a number: the **determinant**, and shows you the formal tool for solving $Ax=b$ directly, the **inverse matrix**.

**The determinant, for 2×2 first.** For $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, the determinant is:

$$\det(A) = ad - bc$$

One number, computed from four. Here's what it means: $|\det(A)|$ is the factor by which $A$ scales area. If you take the unit square and apply the transformation $A$ to it, the resulting parallelogram has area exactly $|\det(A)|$. If $\det(A) = 0$, the transformation squashes the unit square down to a line or a point — it **collapses a dimension**. That collapse is the geometric root of everything else in this lesson: a matrix that destroys information (flattens 2D onto a 1D line) cannot be undone, because you can't reconstruct the original 2D input from a 1D output. That's exactly why $\det(A) = 0$ means $A$ has no inverse.

**For 3×3**, the determinant is computed by cofactor expansion along a row (commonly the first):

$$\det(A) = a_{11}(a_{22}a_{33}-a_{23}a_{32}) - a_{12}(a_{21}a_{33}-a_{23}a_{31}) + a_{13}(a_{21}a_{32}-a_{22}a_{31})$$

It looks busier, but it's the same idea: each term is a coefficient times the determinant of the 2×2 matrix left after deleting that coefficient's row and column, with alternating signs. You won't hand-compute 10×10 determinants (software does that), but you need the 2×2 and 3×3 mechanics cold, because they're what make the *concept* of singularity concrete rather than abstract.

**Singular matrices — the financial meaning.** A matrix is called **singular** when $\det(A) = 0$. In lesson 4 terms, this is exactly the condition under which $Ax=b$ fails to have a unique solution — either no solution or infinitely many, depending on $b$. In finance, a singular exposure matrix means your hedge instruments are **redundant**: at least one instrument's factor exposures are a linear combination of the others', so you don't actually have as much independent hedging power as the instrument count suggests. A singular covariance matrix (which shows up constantly with real market data, e.g., when you have more assets than historical time periods, or when two assets are perfectly correlated) means the risk model believes there's a portfolio combination with *exactly zero* variance — a mathematical "sure thing" that's almost always an artifact of insufficient data rather than a real arbitrage. Recognizing near-singularity (a determinant very close to zero, or as we'll see in lesson 6, a very small eigenvalue) is one of the most important sanity checks a quant runs before trusting any optimization built on a covariance matrix.

**The inverse.** When $\det(A) \ne 0$, $A$ has a unique inverse $A^{-1}$ satisfying $A^{-1}A = AA^{-1} = I$. For 2×2:

$$A^{-1} = \frac{1}{\det(A)}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$$

Notice the determinant sits in the denominator — this is the algebraic reason singular matrices have no inverse: you'd be dividing by zero. Once you have $A^{-1}$, solving $Ax=b$ is immediate:

$$x = A^{-1}b$$

This is the clean, general solution to every "solve backward for the weights" problem from lesson 4. In practice, quants almost never compute $A^{-1}$ explicitly for large matrices (numerically it's wasteful and can be unstable); they use more efficient solvers under the hood. But conceptually, $x = A^{-1}b$ is *the* formula to have in your head, because it's how you reason about sensitivity: if $b$ shifts a little, $x$ shifts by $A^{-1}\Delta b$, and how "big" $A^{-1}$ is (how much it amplifies small changes) tells you how fragile your solution is.

**Conditioning — why "invertible" isn't always "safe."** A matrix can be technically invertible ($\det(A) \ne 0$) but *close* to singular, meaning $\det(A)$ is tiny relative to the matrix's entries. In that case, $A^{-1}$ has huge entries, and $x = A^{-1}b$ becomes wildly sensitive to small errors or noise in $b$ or $A$. This is called being **ill-conditioned**, and it's the practical, everyday version of singularity that shows up in real risk models constantly — e.g., when two assets in your universe are 99% correlated rather than exactly 100%. The math says you *can* solve for a hedge, but the answer might call for an enormous, unstable long/short position in two nearly-identical instruments to "perfectly" cancel a tiny, probably-noise-driven difference between them. A good quant treats an inverse with huge entries as a red flag, not a green light — this is precisely why real risk systems apply shrinkage or regularization to covariance matrices before inverting them (a topic for a later stage, but the intuition starts here).

**Determinant properties worth knowing.** $\det(AB) = \det(A)\det(B)$ (determinants multiply through matrix products), $\det(A^T) = \det(A)$, and $\det(A^{-1}) = 1/\det(A)$. These aren't just trivia — $\det(AB)=\det(A)\det(B)$ tells you that if either transformation in a chain collapses a dimension, the whole chain does too, no matter how well-behaved the other matrix is. In the $\Sigma = B\Omega B^T + D$ factor model from lesson 3, this is part of why the $D$ term (idiosyncratic variance) matters practically as well as theoretically: without it, if you have fewer factors than assets, $B\Omega B^T$ alone is guaranteed singular (it can't have full rank), and adding a strictly positive diagonal $D$ is exactly what restores invertibility.

The desk-level takeaway: determinants and inverses aren't a computational chore, they're your diagnostic tool for asking "is this hedge, this optimization, or this risk model actually well-posed, or am I about to divide by (nearly) zero and get an answer that looks precise but is actually noise amplified to absurdity?"

## Examples

**Example 1 — 2×2 determinant and inverse.**
$A = \begin{bmatrix} 4 & 2 \\ 3 & 5 \end{bmatrix}$.
$$\det(A) = (4)(5)-(2)(3) = 20-6=14$$
$$A^{-1} = \frac{1}{14}\begin{bmatrix} 5 & -2 \\ -3 & 4 \end{bmatrix} = \begin{bmatrix} 5/14 & -1/7 \\ -3/14 & 2/7 \end{bmatrix}$$
Check: $AA^{-1}$ should be $I$. $(4)(5/14)+(2)(-3/14) = 20/14-6/14=14/14=1$ ✓ (top-left entry).

*Why this matters on a desk:* this exact 2×2 inversion is what you'd run by hand to double-check a solver's hedge-ratio output before you size a trade off it.

**Example 2 — Detecting a singular exposure matrix.**
Two hedge instruments have factor exposures (market, rate): Instrument E = $(2, 1)$, Instrument F = $(4, 2)$.
$$A = \begin{bmatrix} 2 & 4 \\ 1 & 2 \end{bmatrix}, \quad \det(A) = (2)(2)-(4)(1) = 4-4=0$$
Singular. Notice Instrument F's exposures are exactly $2\times$ Instrument E's — no independent information, confirming the determinant's verdict geometrically.

*Why this matters on a desk:* before wiring up an automated hedge-sizing tool, checking $\det(A) \approx 0$ catches redundant-instrument setups that would otherwise produce a division-by-near-zero blowup in the sizing formula.

**Example 3 — Solving a hedge system via the inverse, and flagging ill-conditioning.**
A hedge system is $A = \begin{bmatrix} 1 & 0.99 \\ 1 & 1.00 \end{bmatrix}$, $b = \begin{bmatrix} 10 \\ 10.5 \end{bmatrix}$ (two nearly-identical instruments).
$$\det(A) = (1)(1.00)-(0.99)(1) = 1.00-0.99=0.01$$
Small but nonzero — technically invertible.
$$A^{-1} = \frac{1}{0.01}\begin{bmatrix} 1.00 & -0.99 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 100 & -99 \\ -100 & 100 \end{bmatrix}$$
$$x = A^{-1}b = \begin{bmatrix} 100(10)+(-99)(10.5) \\ -100(10)+100(10.5) \end{bmatrix} = \begin{bmatrix} 1000-1039.5 \\ -1000+1050 \end{bmatrix} = \begin{bmatrix} -39.5 \\ 50 \end{bmatrix}$$

Notice how large these entries are relative to $b$'s size (10, 10.5) — that's ill-conditioning showing up directly in the answer.

*Why this matters on a desk:* a $-39.5 / +50$ position pair to solve a system whose inputs were only $10$ and $10.5$ is a giant red flag — it means the "solution" is mostly noise amplification from the near-singular matrix, not a real trading signal, and no risk desk should size a position off this without questioning the setup first.

## Problems

**Problem 1.** Compute $\det(A)$ for $A = \begin{bmatrix} 6 & 3 \\ 2 & 4 \end{bmatrix}$, and state whether $A$ is invertible.

**Problem 2.** Compute $A^{-1}$ for the $A$ in Problem 1.

**Problem 3.** Compute $\det(B)$ for $B = \begin{bmatrix} 1 & 2 & 0 \\ 3 & 1 & 1 \\ 0 & 2 & 4 \end{bmatrix}$ using cofactor expansion along the first row.

**Problem 4 (finance-flavored).** Two hedge instruments have exposures (market, credit): Instrument G = $(1, 2)$, Instrument H = $(3, 6)$. Compute the determinant of the exposure matrix and interpret the result in plain financial terms.

**Problem 5 (finance-flavored, harder).** A 2-instrument hedge system is given by $A = \begin{bmatrix} 2 & 1 \\ 1 & 0.5 \end{bmatrix}$ and target $b = \begin{bmatrix} 30 \\ 15 \end{bmatrix}$. Compute $\det(A)$. Can you conclude anything about the solvability of $Ax = b$ for this specific $b$? (Hint: think back to lesson 4's "no solution vs. infinitely many" distinction, and check if $b$ is proportional to a column of $A$ the same way the columns are proportional to each other.)

**Problem 6.** Verify $\det(AB) = \det(A)\det(B)$ for $A = \begin{bmatrix} 2 & 0 \\ 1 & 3 \end{bmatrix}$ and $B = \begin{bmatrix} 1 & 4 \\ 2 & 1 \end{bmatrix}$ by computing both sides independently.

## Solutions

**Solution 1.**
$$\det(A) = (6)(4)-(3)(2) = 24-6=18$$
Since $18 \ne 0$, $A$ is invertible.

**Solution 2.**
$$A^{-1} = \frac{1}{18}\begin{bmatrix} 4 & -3 \\ -2 & 6 \end{bmatrix} = \begin{bmatrix} 4/18 & -3/18 \\ -2/18 & 6/18 \end{bmatrix} = \begin{bmatrix} 2/9 & -1/6 \\ -1/9 & 1/3 \end{bmatrix}$$
Check top-left of $AA^{-1}$: $(6)(2/9)+(3)(-1/9) = 12/9-3/9=9/9=1$ ✓.

**Solution 3.**
Expand along row 1: $a_{11}=1, a_{12}=2, a_{13}=0$.
$$\det(B) = 1\cdot\det\begin{bmatrix}1&1\\2&4\end{bmatrix} - 2\cdot\det\begin{bmatrix}3&1\\0&4\end{bmatrix} + 0\cdot(\dots)$$
First minor: $(1)(4)-(1)(2)=4-2=2$.
Second minor: $(3)(4)-(1)(0)=12-0=12$.
$$\det(B) = 1(2) - 2(12) + 0 = 2 - 24 = -22$$

**Solution 4.**
$$\det\begin{bmatrix}1&3\\2&6\end{bmatrix} = (1)(6)-(3)(2) = 6-6=0$$
The exposure matrix is singular. Instrument H's exposures $(3,6)$ are exactly $3\times$ Instrument G's $(1,2)$ — Instrument H provides no independent hedging capability beyond what Instrument G already offers. You effectively have only one usable hedging dimension despite holding two instruments, and you cannot independently target market and credit exposure with this pair.

**Solution 5.**
$$\det(A) = (2)(0.5)-(1)(1) = 1-1=0$$
Singular — the columns $(2,1)$ and $(1,0.5)$ are proportional (column 2 = 0.5 × column 1). For this specific $b=(30,15)$: check if $b$ is also proportional to the columns in the same ratio — $30/2=15$ and $15/1=15$, both give the same ratio (15), and $b = 15 \times$ column 1 $= 15\times(2,1) = (30,15)$ ✓. Since $b$ *is* consistent with the column direction, the system has **infinitely many solutions** rather than none — any $x$ satisfying $2x_1+x_2=30$ (equivalently $x_1+0.5x_2=15$) works, e.g. $x=(15,0)$ or $x=(10,10)$ both check out.

**Solution 6.**
Left side: $\det(A) = (2)(3)-(0)(1)=6$. $\det(B)=(1)(1)-(4)(2)=1-8=-7$. Product: $6\times(-7)=-42$.
Right side: compute $AB = \begin{bmatrix} (2)(1)+(0)(2) & (2)(4)+(0)(1) \\ (1)(1)+(3)(2) & (1)(4)+(3)(1) \end{bmatrix} = \begin{bmatrix} 2 & 8 \\ 7 & 7 \end{bmatrix}$.
$$\det(AB) = (2)(7)-(8)(7) = 14-56=-42$$
Both sides equal $-42$, confirming $\det(AB)=\det(A)\det(B)$.

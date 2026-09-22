---
title: "Matrices and Linear Transformations"
order: 2
est_minutes: 28
---

## Theory

Once you're comfortable with vectors, the natural next question is: what *acts on* a vector to produce another vector? The answer is a matrix. A matrix is a rectangular grid of numbers, and its most important job in this entire course is to represent a **linear transformation** — a rule that takes an input vector and produces an output vector, in a way that respects addition and scaling.

Formally, a transformation $T$ is linear if for all vectors $u, v$ and scalars $c$:

$$T(u + v) = T(u) + T(v), \qquad T(cu) = cT(u)$$

Every linear transformation between finite-dimensional spaces can be written as multiplication by a matrix: $T(x) = Ax$. This is one of the deepest and most useful facts in the whole subject, because it means "linear transformation" and "matrix" are two names for the same idea, and you can reason about either one using the other.

**How matrix-vector multiplication actually works.** If $A$ is an $m \times n$ matrix (m rows, n columns) and $x$ is a vector with $n$ entries, then $Ax$ is a vector with $m$ entries, where each output entry is a dot product of a row of $A$ with $x$:

$$(Ax)_i = \sum_{j=1}^n A_{ij} x_j$$

So matrix-vector multiplication is nothing new — it's just $m$ dot products stacked into a vector. This is why lesson 1 wasn't a detour; the dot product *is* the atomic operation, and a matrix is just a way of organizing many dot products at once.

**Why quants care: a matrix as a "book of exposures."** Suppose you trade 3 assets, and each asset has a known sensitivity ("beta") to 2 risk factors — say, the market factor and an interest-rate factor. You can write this as a $3 \times 2$ exposure matrix $B$:

$$B = \begin{bmatrix} 1.2 & -0.3 \\ 0.8 & 0.5 \\ 1.0 & 0.0 \end{bmatrix}$$

Row 1 says Asset 1 has market beta 1.2 and rate beta -0.3. Now if factor returns for the month are $f = \begin{bmatrix} f_{mkt} \\ f_{rate} \end{bmatrix}$, then $Bf$ gives you a 3-vector: the factor-driven return of each asset. This is the entire mathematical machinery behind a factor model, and it's just matrix-vector multiplication. We'll go much deeper into this in lesson 3, but the intuition should click now: **a matrix transforms a small set of factor moves into asset-level effects.**

**Matrices as geometric transformations.** It helps to also see matrices acting on the plane, because it builds intuition for what "transformation" really means, and this intuition transfers directly to portfolio construction. Consider:

$$R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$$

Applied to any vector in $\mathbb{R}^2$, $R$ rotates it 90° counterclockwise. Consider instead:

$$S = \begin{bmatrix} 2 & 0 \\ 0 & 0.5 \end{bmatrix}$$

This scales the first coordinate by 2 and shrinks the second by half — a stretch along one axis and a compression along the other. In portfolio terms, a diagonal matrix like $S$ is exactly what you get when you rescale each asset's position independently without mixing assets together — no cross-terms, no rotation, just per-asset scaling. That's precisely what a diagonal covariance matrix (no correlation between assets) looks like, and it's why "diagonal" will keep reappearing as the mathematically simple, intuition-building special case throughout this course.

**Two special matrices worth memorizing now.** The **identity matrix** $I$ has 1's on the diagonal and 0's elsewhere; $Ix = x$ for any $x$ — it's the "do nothing" transformation, and it plays the same role for matrices that the number 1 plays for ordinary multiplication. The **zero matrix** sends every vector to the zero vector. You'll use the identity constantly, especially once we get to matrix inverses in lesson 5, where $A^{-1}A = I$ is the defining property of an inverse.

**Linear combinations of columns — the other way to read $Ax$.** There's a second, equally important way to interpret matrix-vector multiplication: $Ax$ is a *linear combination of the columns of $A$*, weighted by the entries of $x$. If $A$ has columns $a_1, a_2, \dots, a_n$, then:

$$Ax = x_1 a_1 + x_2 a_2 + \cdots + x_n a_n$$

This reframing is enormously useful in trading. If each column of $A$ is a "basis strategy" (say, a momentum sleeve, a value sleeve, a carry sleeve), and $x$ is how much capital you allocate to each sleeve, then $Ax$ is your combined position vector across the underlying assets. Every multi-strategy book, every combination of trading signals, is a linear combination of columns — which is exactly matrix-vector multiplication viewed from this angle.

**Why this all matters going forward.** In lesson 3 we'll extend this to matrix-*matrix* multiplication, which is what you need to build covariance matrices and multi-factor models properly. In lesson 6 you'll learn that certain special vectors, when multiplied by a matrix, don't rotate or mix at all — they just get scaled. Those are eigenvectors, and they're the key to understanding what a matrix "really does" at a structural level, especially for covariance matrices in risk analysis. None of that works without the mechanical fluency you're building here: knowing exactly what $Ax$ means, computed two equivalent ways (dot products of rows, or a linear combination of columns), and knowing how to read a matrix as either a geometric transformation or a book of financial exposures.

## Examples

**Example 1 — Basic matrix-vector multiplication, computed both ways.**
Let $A = \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix}$ and $x = \begin{bmatrix} 4 \\ -1 \end{bmatrix}$.

Row-by-row (dot products):
$$Ax = \begin{bmatrix} (2)(4) + (1)(-1) \\ (0)(4) + (3)(-1) \end{bmatrix} = \begin{bmatrix} 8 - 1 \\ 0 - 3 \end{bmatrix} = \begin{bmatrix} 7 \\ -3 \end{bmatrix}$$

Column combination check: $x_1 = 4$, $x_2 = -1$, columns are $a_1 = \begin{bmatrix}2\\0\end{bmatrix}$, $a_2 = \begin{bmatrix}1\\3\end{bmatrix}$.
$$4a_1 + (-1)a_2 = \begin{bmatrix}8\\0\end{bmatrix} + \begin{bmatrix}-1\\-3\end{bmatrix} = \begin{bmatrix}7\\-3\end{bmatrix}$$
Same answer both ways, as it must be.

*Why this matters on a desk:* being able to sanity-check a matrix multiplication two independent ways is exactly how you catch a transposed-matrix bug before it costs you money.

**Example 2 — Factor exposure matrix applied to a factor move.**
Using the exposure matrix from the theory section, $B = \begin{bmatrix} 1.2 & -0.3 \\ 0.8 & 0.5 \\ 1.0 & 0.0 \end{bmatrix}$, suppose this month the market factor returns $+3\%$ and the rate factor returns $-1\%$: $f = \begin{bmatrix} 0.03 \\ -0.01 \end{bmatrix}$.

$$Bf = \begin{bmatrix} (1.2)(0.03) + (-0.3)(-0.01) \\ (0.8)(0.03) + (0.5)(-0.01) \\ (1.0)(0.03) + (0.0)(-0.01) \end{bmatrix} = \begin{bmatrix} 0.036 + 0.003 \\ 0.024 - 0.005 \\ 0.030 + 0 \end{bmatrix} = \begin{bmatrix} 0.039 \\ 0.019 \\ 0.030 \end{bmatrix}$$

So the factor model predicts Asset 1 returns 3.9%, Asset 2 returns 1.9%, Asset 3 returns 3.0% purely from these two factor moves.

*Why this matters on a desk:* this is exactly how a risk system decomposes "what should have happened" to each position given known market moves, before comparing it to what actually happened (the residual, or "alpha," is the difference).

**Example 3 — A rotation matrix on a position vector (geometric intuition).**
Let $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ and $v = \begin{bmatrix} 5 \\ 2 \end{bmatrix}$.
$$Rv = \begin{bmatrix} (0)(5)+(-1)(2) \\ (1)(5)+(0)(2) \end{bmatrix} = \begin{bmatrix} -2 \\ 5 \end{bmatrix}$$
This is $v$ rotated 90° counterclockwise — notice the length is preserved: $\|v\| = \sqrt{29}$ and $\|Rv\| = \sqrt{4+25}=\sqrt{29}$.

*Why this matters on a desk:* rotation matrices themselves are rare in P&L work, but the *length-preserving* property previews an important idea — some transformations preserve risk (norm) while reshuffling direction, and distinguishing "reshuffling" from "scaling" is exactly what eigen-decomposition (lesson 6) formalizes.

## Problems

**Problem 1.** Compute $Ax$ for $A = \begin{bmatrix} 3 & -2 \\ 1 & 4 \end{bmatrix}$ and $x = \begin{bmatrix} 2 \\ 5 \end{bmatrix}$.

**Problem 2.** For the same $A$ as Problem 1, verify your answer by writing $Ax$ as a linear combination of the columns of $A$.

**Problem 3.** A $2\times 2$ diagonal matrix $D = \begin{bmatrix} 3 & 0 \\ 0 & -1 \end{bmatrix}$ acts on $v = \begin{bmatrix} 4 \\ 6 \end{bmatrix}$. Compute $Dv$ and describe in words what a diagonal matrix does geometrically.

**Problem 4 (finance-flavored).** A 3-asset book has factor exposures to 2 factors given by $B = \begin{bmatrix} 0.9 & 0.2 \\ 1.1 & -0.4 \\ 0.5 & 0.6 \end{bmatrix}$. This week, the two factors return $f = \begin{bmatrix} 0.02 \\ 0.01 \end{bmatrix}$. Compute the factor-predicted return vector $Bf$ for the three assets.

**Problem 5 (finance-flavored, harder).** Using the same $B$ from Problem 4, an allocator wants to combine "strategy 1" (column 1 of $B$) and "strategy 2" (column 2 of $B$) with weights $x_1 = 5$ and $x_2 = -2$ (i.e., long 5 units of strategy 1, short 2 units of strategy 2). Compute the resulting combined asset-level exposure vector $Bx$ where $x = \begin{bmatrix}5\\-2\end{bmatrix}$, and state which of the 3 assets ends up with the largest absolute net exposure.

**Problem 6.** Is the transformation $T(x) = Ax + b$ (where $b \ne 0$ is a constant vector) a linear transformation according to the definition given in the theory? Justify your answer using the two defining properties.

## Solutions

**Solution 1.**
$$Ax = \begin{bmatrix} (3)(2) + (-2)(5) \\ (1)(2) + (4)(5) \end{bmatrix} = \begin{bmatrix} 6 - 10 \\ 2 + 20 \end{bmatrix} = \begin{bmatrix} -4 \\ 22 \end{bmatrix}$$

**Solution 2.**
Columns of $A$: $a_1 = \begin{bmatrix}3\\1\end{bmatrix}$, $a_2 = \begin{bmatrix}-2\\4\end{bmatrix}$. With $x_1=2, x_2=5$:
$$2a_1 + 5a_2 = \begin{bmatrix}6\\2\end{bmatrix} + \begin{bmatrix}-10\\20\end{bmatrix} = \begin{bmatrix}-4\\22\end{bmatrix}$$
Matches Solution 1.

**Solution 3.**
$$Dv = \begin{bmatrix} (3)(4) \\ (-1)(6) \end{bmatrix} = \begin{bmatrix} 12 \\ -6 \end{bmatrix}$$
A diagonal matrix scales each coordinate independently and does not mix them — the first coordinate is stretched by a factor of 3, and the second is scaled by -1, which flips its sign (a reflection) with no change in magnitude.

**Solution 4.**
$$Bf = \begin{bmatrix} (0.9)(0.02)+(0.2)(0.01) \\ (1.1)(0.02)+(-0.4)(0.01) \\ (0.5)(0.02)+(0.6)(0.01) \end{bmatrix} = \begin{bmatrix} 0.018+0.002 \\ 0.022-0.004 \\ 0.010+0.006 \end{bmatrix} = \begin{bmatrix} 0.020 \\ 0.018 \\ 0.016 \end{bmatrix}$$
Predicted returns: Asset 1 = 2.0%, Asset 2 = 1.8%, Asset 3 = 1.6%.

**Solution 5.**
$$Bx = 5\begin{bmatrix}0.9\\1.1\\0.5\end{bmatrix} + (-2)\begin{bmatrix}0.2\\-0.4\\0.6\end{bmatrix} = \begin{bmatrix}4.5\\5.5\\2.5\end{bmatrix} + \begin{bmatrix}-0.4\\0.8\\-1.2\end{bmatrix} = \begin{bmatrix}4.1\\6.3\\1.3\end{bmatrix}$$
Absolute values: 4.1, 6.3, 1.3. Asset 2 has the largest absolute net exposure at 6.3.

**Solution 6.**
No, $T(x) = Ax + b$ with $b \neq 0$ is **not** linear (technically it's called "affine"). Check the scaling property: $T(cx) = A(cx) + b = cAx + b$, but $cT(x) = c(Ax+b) = cAx + cb$. These are equal only if $cb = b$ for all $c$, which fails unless $b=0$. Concretely, take $c=0$: $T(0) = A(0)+b = b \neq 0$ in general, but a true linear transformation must always send the zero vector to the zero vector (from $T(0\cdot x) = 0 \cdot T(x) = 0$). Since $T(0) \ne 0$ here, $T$ fails linearity. This distinction matters in finance because a return model with a nonzero intercept (an "alpha" term) is affine, not linear — worth flagging precisely, since sloppy language conflates the two constantly.

---
title: "Matrix Multiplication in Practice: Covariance Matrices and Factor Models"
order: 3
est_minutes: 30
---

## Theory

Matrix-vector multiplication (lesson 2) answered "what happens to one vector?" This lesson asks a bigger question: what happens if you chain two transformations together, or apply the same transformation to a whole batch of vectors at once? The answer is matrix-*matrix* multiplication, and it's the exact operation that builds the two objects you'll live inside for the rest of your quant career: the covariance matrix and the multi-factor model.

**Step 1: the shape rule, before any arithmetic.** Before you can multiply two matrices, their shapes have to be compatible, and it's worth internalizing this before touching a single number. If $A$ is $m \times n$ (m rows, n columns) and $B$ is $n \times p$, the "inner" dimensions — $A$'s column count and $B$'s row count — have to match ($n = n$). When they do, the product $C = AB$ has shape $m \times p$: it borrows its row count from $A$ and its column count from $B$. Write that shape rule out explicitly, because it's the single most common source of "why won't this multiply" errors:

$$(m \times n)(n \times p) = (m \times p)$$

**Step 2: what a single entry of the product actually is.** Here's the mechanical fact underneath the shape rule: entry $(i,j)$ of $C = AB$ is a dot product — specifically, the dot product of row $i$ of $A$ with column $j$ of $B$.

$$C_{ij} = \sum_{k=1}^n A_{ik}B_{kj}$$

Nothing new is happening arithmetically here; you're doing exactly what you did in lesson 2 for a matrix times a vector, except now you repeat it once for *every column* of $B$, not just once for a single vector. Picture it as: take row $i$ of $A$, dot it against column 1 of $B$ to get entry $(i,1)$; dot it against column 2 of $B$ to get entry $(i,2)$; and so on across all of $B$'s columns. Do that for every row of $A$, and you've filled in the entire product matrix.

**Step 3: order matters — and this genuinely trips people up.** Coming from ordinary number arithmetic, you're used to $3 \times 5$ and $5 \times 3$ meaning the same thing. Matrix multiplication breaks that habit: it is **not commutative**, meaning $AB \ne BA$ in general — and sometimes one order isn't even shape-valid while the other is. This isn't a quirk to memorize and move past; it reflects something real. The order of multiplication encodes *which transformation happens first*, and in finance that order is never arbitrary — exposures get applied to factor moves, never the other way around. *Why this matters on a desk:* if a risk number ever looks wrong by a suspiciously large margin, checking whether two matrices got multiplied in the wrong order is one of the first, cheapest things to try, precisely because both orders can sometimes "work" shape-wise while producing completely different — and wrong — numbers.

**Step 4: building a covariance matrix from returns — the single most important matrix in this course.** Let's build this up piece by piece rather than stating the formula cold. Suppose you have historical returns for $n$ assets over $T$ time periods. Arrange them as a $T \times n$ matrix $X$: each column is one asset's return history over time, and — this detail matters — every entry has already been **de-meaned**, meaning you've subtracted that column's own average return from every entry in it, so each column now averages to zero.

Now consider $X^TX$. Since $X^T$ is $n \times T$ and $X$ is $T \times n$, by the shape rule from Step 1 this product is $n \times n$ — square, with one row and one column per asset. Using Step 2, entry $(i,j)$ of $X^TX$ is the dot product of asset $i$'s de-meaned return history with asset $j$'s de-meaned return history, literally $\sum_t x_{ti}x_{tj}$. That sum is, up to a scaling constant, exactly the statistical definition of covariance between two return series. Divide the whole matrix by $T-1$, and you get the **sample covariance matrix**:

$$\Sigma = \frac{1}{T-1} X^T X$$

The diagonal entries ($i=j$, an asset dotted with itself) are each asset's own variance; the off-diagonal entries are the pairwise covariances between different assets. Notice something structural falls out for free: entry $(i,j)$ and entry $(j,i)$ are both "asset $i$'s history dotted with asset $j$'s history," and a dot product doesn't care which vector you list first ($a \cdot b = b \cdot a$ always). So $\Sigma_{ij} = \Sigma_{ji}$ for every pair — the matrix is **symmetric**. This isn't incidental; it's a structural fact you'll lean on hard in lessons 6 through 8.

This one formula, $\Sigma = \frac{1}{T-1}X^TX$, is the bridge between "a spreadsheet of historical returns" and "the risk model that drives every variance, correlation, and hedge-ratio calculation on the desk." Every time risk management quotes you a correlation between two names, someone computed this matrix.

**Step 5: chaining two matrices together to build a multi-factor model.** In lesson 2 you saw a single exposure matrix $B$ (assets × factors) turn a factor-return vector into an asset-return vector: $r = Bf$. Now add two more pieces. A factor covariance matrix $\Omega$ (factors × factors) tells you how the factors themselves move together. An idiosyncratic variance matrix $D$ (diagonal, one entry per asset) captures the risk in each asset that the factors *don't* explain. Chain all three together, and the standard multi-factor risk model expresses the full asset-level covariance matrix as:

$$\Sigma = B \Omega B^T + D$$

![Flow diagram: assets map into factor space via B transpose, Omega propagates covariance there, B maps back to assets, then D is added to give Sigma](/diagrams/stage-1/linear-algebra-essentials/03-factor-model-flow.svg)

Read it left to right as the picture shows, not as one dense block: $B^T$ first maps an asset-space object into factor-space; $\Omega$ then propagates covariance *within* factor-space; the outer $B$ maps the result back out into asset-space; and finally $D$ adds back the slice of risk each asset carries on its own, independent of any factor. *Why go through all this instead of just measuring $\Sigma$ directly from asset returns?* Because building an $n \times n$ covariance matrix directly for, say, 3,000 stocks needs an enormous amount of clean data and tends to produce a noisy, often singular (lesson 5 term — hang tight) matrix. But if you only have $k$ factors (say $k=20$), $\Omega$ is a manageable $20 \times 20$ matrix you can estimate reliably, and $B\Omega B^T$ turns that small, reliable estimate into a well-behaved $3000 \times 3000$ covariance matrix. Shrinking a huge, noisy estimation problem into a small, reliable one by funneling it through a factor structure is one of the most important practical ideas in all of quantitative risk management — and it is *nothing more than matrix multiplication, chained twice*.

**Step 6: the transpose, formally — and why it keeps showing up.** You've used $X^T$ and $B^T$ above without pinning down exactly what the transpose does: $A^T$ flips a matrix's rows into columns, so $(A^T)_{ij} = A_{ji}$. Two facts about it are worth having ready, because you'll use them constantly. First, $(AB)^T = B^T A^T$ — notice the order of the two matrices reverses when you transpose a product. Second, a matrix $M$ is called **symmetric** if $M = M^T$ (flipping it does nothing, because it was already mirror-image across its diagonal). Covariance matrices, correlation matrices, and the $B\Omega B^T$ term above are all symmetric by construction — you can check the last one directly: $(B\Omega B^T)^T = B\Omega^T B^T = B\Omega B^T$ whenever $\Omega$ itself is symmetric, using the reversal rule twice. This isn't a side note — so much of the theory in lessons 6 through 8 (eigen-decomposition, quadratic forms) is stated specifically, and only, for symmetric matrices, precisely because covariance matrices always have this shape.

**The desk-level takeaway.** Matrix multiplication isn't abstract bookkeeping — it's the literal mechanism by which raw return data becomes a covariance matrix, and by which a handful of macro factors becomes a full cross-asset risk model. Every risk system you'll ever touch is running these two multiplications, at scale, continuously.

## Examples

**Example 1 — Basic matrix multiplication, checking dimensions.**
Let $A = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$ (2×2) and $B = \begin{bmatrix} 3 & 1 \\ -1 & 2 \end{bmatrix}$ (2×2).

$$AB = \begin{bmatrix} (1)(3)+(2)(-1) & (1)(1)+(2)(2) \\ (0)(3)+(1)(-1) & (0)(1)+(1)(2) \end{bmatrix} = \begin{bmatrix} 1 & 5 \\ -1 & 2 \end{bmatrix}$$

Now check $BA$:
$$BA = \begin{bmatrix} (3)(1)+(1)(0) & (3)(2)+(1)(1) \\ (-1)(1)+(2)(0) & (-1)(2)+(2)(1) \end{bmatrix} = \begin{bmatrix} 3 & 7 \\ -1 & 0 \end{bmatrix}$$

$AB \ne BA$, confirming non-commutativity.

*Why this matters on a desk:* if you ever get a risk number that looks wrong by a wide margin, "did I multiply the matrices in the wrong order" is one of the first things to check — the shapes might even both "work," which makes the bug silent.

**Example 2 — Building a small covariance matrix from returns.**
Two assets, 3 months of de-meaned returns (already had the mean subtracted), as columns of $X$:

$$X = \begin{bmatrix} 0.02 & -0.01 \\ -0.01 & 0.03 \\ -0.01 & -0.02 \end{bmatrix}$$

(Column 1 = Asset A de-meaned returns, column 2 = Asset B.) Compute $X^TX$:

$$X^T = \begin{bmatrix} 0.02 & -0.01 & -0.01 \\ -0.01 & 0.03 & -0.02 \end{bmatrix}$$

$$X^TX = \begin{bmatrix} (0.02)^2+(-0.01)^2+(-0.01)^2 & (0.02)(-0.01)+(-0.01)(0.03)+(-0.01)(-0.02) \\ \text{(same, symmetric)} & (-0.01)^2+(0.03)^2+(-0.02)^2 \end{bmatrix}$$

Top-left: $0.0004+0.0001+0.0001 = 0.0006$. Off-diagonal: $-0.0002-0.0003+0.0002 = -0.0003$. Bottom-right: $0.0001+0.0009+0.0004=0.0014$.

$$X^TX = \begin{bmatrix} 0.0006 & -0.0003 \\ -0.0003 & 0.0014 \end{bmatrix}$$

Divide by $T-1 = 2$: $\Sigma = \begin{bmatrix} 0.0003 & -0.00015 \\ -0.00015 & 0.0007 \end{bmatrix}$.

*Why this matters on a desk:* the negative off-diagonal entry tells you these two assets moved in opposite directions over this sample — exactly the kind of pair a stat-arb desk hunts for, and it comes straight out of $X^TX$.

**Example 3 — Two-factor risk model, computing $B\Omega B^T$.**
Two assets, one factor (to keep it hand-computable): $B = \begin{bmatrix} 1.2 \\ 0.8 \end{bmatrix}$ (market beta only), factor variance $\Omega = [0.04]$ (a 1×1 "matrix," i.e., the market's variance is 4%² = 0.0016... let's just use $\Omega = 0.04$ meaning 4% variance in decimal-squared terms for clean numbers), idiosyncratic variances $D = \begin{bmatrix} 0.01 & 0 \\ 0 & 0.02 \end{bmatrix}$.

$$B\Omega B^T = \begin{bmatrix}1.2\\0.8\end{bmatrix}(0.04)\begin{bmatrix}1.2 & 0.8\end{bmatrix} = 0.04\begin{bmatrix}1.44 & 0.96\\0.96 & 0.64\end{bmatrix} = \begin{bmatrix}0.0576 & 0.0384\\0.0384&0.0256\end{bmatrix}$$

Add $D$:
$$\Sigma = \begin{bmatrix}0.0576+0.01 & 0.0384\\0.0384&0.0256+0.02\end{bmatrix} = \begin{bmatrix}0.0676 & 0.0384\\0.0384&0.0456\end{bmatrix}$$

*Why this matters on a desk:* Asset 1's total variance (0.0676) is mostly market-driven (0.0576 out of 0.0676), while its covariance with Asset 2 (0.0384) comes *entirely* from their shared market exposure — that's the whole point of a factor model: it tells you not just how much risk there is, but where it comes from.

## Problems

**Problem 1.** Let $A = \begin{bmatrix} 2 & 0 \\ 1 & 3 \end{bmatrix}$ and $B = \begin{bmatrix} 1 & 4 \\ 2 & -1 \end{bmatrix}$. Compute $AB$.

**Problem 2.** For the same $A$ and $B$, compute $BA$ and confirm it differs from $AB$.

**Problem 3.** Two assets, 3 months of de-meaned returns as columns of $X = \begin{bmatrix} 0.03 & 0.01 \\ -0.02 & -0.03 \\ -0.01 & 0.02 \end{bmatrix}$. Compute $X^TX$ and the sample covariance matrix $\Sigma = \frac{1}{T-1}X^TX$.

**Problem 4 (finance-flavored).** A single-factor model has exposures $B = \begin{bmatrix} 1.5 \\ 0.5 \\ -1.0 \end{bmatrix}$ for 3 assets, factor variance $\Omega = 0.02$, and idiosyncratic variances $D = \text{diag}(0.005, 0.008, 0.006)$. Compute the full covariance matrix $\Sigma = B\Omega B^T + D$.

**Problem 5 (finance-flavored, harder).** Using the covariance matrix from Problem 4, what is the covariance between Asset 1 and Asset 3? What does the *sign* of this covariance tell you about how these two assets tend to move relative to each other, given their factor exposures?

**Problem 6.** Verify the identity $(AB)^T = B^T A^T$ using $A = \begin{bmatrix} 1 & 2 \\ 3 & 0 \end{bmatrix}$ and $B = \begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}$: compute $(AB)^T$ directly, then compute $B^TA^T$, and confirm they match.

## Solutions

**Solution 1.**
$$AB = \begin{bmatrix} (2)(1)+(0)(2) & (2)(4)+(0)(-1) \\ (1)(1)+(3)(2) & (1)(4)+(3)(-1) \end{bmatrix} = \begin{bmatrix} 2 & 8 \\ 7 & 1 \end{bmatrix}$$

**Solution 2.**
$$BA = \begin{bmatrix} (1)(2)+(4)(1) & (1)(0)+(4)(3) \\ (2)(2)+(-1)(1) & (2)(0)+(-1)(3) \end{bmatrix} = \begin{bmatrix} 6 & 12 \\ 3 & -3 \end{bmatrix}$$
Clearly $AB = \begin{bmatrix}2&8\\7&1\end{bmatrix} \ne \begin{bmatrix}6&12\\3&-3\end{bmatrix} = BA$.

**Solution 3.**
$$X^T = \begin{bmatrix} 0.03 & -0.02 & -0.01 \\ 0.01 & -0.03 & 0.02 \end{bmatrix}$$
Top-left of $X^TX$: $0.03^2+(-0.02)^2+(-0.01)^2 = 0.0009+0.0004+0.0001=0.0014$.
Off-diagonal: $(0.03)(0.01)+(-0.02)(-0.03)+(-0.01)(0.02) = 0.0003+0.0006-0.0002=0.0007$.
Bottom-right: $0.01^2+(-0.03)^2+0.02^2 = 0.0001+0.0009+0.0004=0.0014$.
$$X^TX = \begin{bmatrix} 0.0014 & 0.0007 \\ 0.0007 & 0.0014 \end{bmatrix}$$
Divide by $T-1=2$:
$$\Sigma = \begin{bmatrix} 0.0007 & 0.00035 \\ 0.00035 & 0.0007 \end{bmatrix}$$

**Solution 4.**
$$B\Omega B^T = 0.02\begin{bmatrix}1.5\\0.5\\-1.0\end{bmatrix}\begin{bmatrix}1.5&0.5&-1.0\end{bmatrix} = 0.02\begin{bmatrix} 2.25 & 0.75 & -1.5 \\ 0.75 & 0.25 & -0.5 \\ -1.5 & -0.5 & 1.0 \end{bmatrix}$$
$$= \begin{bmatrix} 0.045 & 0.015 & -0.03 \\ 0.015 & 0.005 & -0.01 \\ -0.03 & -0.01 & 0.02 \end{bmatrix}$$
Add $D = \text{diag}(0.005, 0.008, 0.006)$ to the diagonal only:
$$\Sigma = \begin{bmatrix} 0.050 & 0.015 & -0.03 \\ 0.015 & 0.013 & -0.01 \\ -0.03 & -0.01 & 0.026 \end{bmatrix}$$

**Solution 5.**
Covariance between Asset 1 and Asset 3 is entry $(1,3)$ (or $(3,1)$, same by symmetry) of $\Sigma$: $-0.03$.
It's negative because Asset 1 has factor exposure $+1.5$ and Asset 3 has factor exposure $-1.0$ — opposite signs. When the single common factor moves, Asset 1 tends to move up while Asset 3 tends to move down (and vice versa), so their factor-driven returns are negatively correlated. This is exactly the algebra behind "these two assets are natural hedges for each other with respect to this factor."

**Solution 6.**
$$AB = \begin{bmatrix} (1)(2)+(2)(0) & (1)(1)+(2)(1) \\ (3)(2)+(0)(0) & (3)(1)+(0)(1) \end{bmatrix} = \begin{bmatrix} 2 & 3 \\ 6 & 3 \end{bmatrix}$$
$$(AB)^T = \begin{bmatrix} 2 & 6 \\ 3 & 3 \end{bmatrix}$$
Now $B^T = \begin{bmatrix}2&0\\1&1\end{bmatrix}$, $A^T = \begin{bmatrix}1&3\\2&0\end{bmatrix}$:
$$B^TA^T = \begin{bmatrix} (2)(1)+(0)(2) & (2)(3)+(0)(0) \\ (1)(1)+(1)(2) & (1)(3)+(1)(0) \end{bmatrix} = \begin{bmatrix} 2 & 6 \\ 3 & 3 \end{bmatrix}$$
Matches $(AB)^T$ exactly, confirming $(AB)^T = B^TA^T$.

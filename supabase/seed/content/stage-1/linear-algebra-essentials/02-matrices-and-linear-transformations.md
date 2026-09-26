---
title: "Matrices and Linear Transformations"
order: 2
est_minutes: 28
---

## Theory

Once you're comfortable with vectors, the natural next question is: what *acts on* a vector to produce another vector? Let's build up to the answer instead of naming it right away.

**Step 1: a transformation is just a rule, before it's anything algebraic.** Feed it an input vector, it hands back an output vector. That idea doesn't need any machinery yet — "convert a set of positions into a set of factor exposures" is a transformation; "rotate a shape 90 degrees" is a transformation; so is "double every position size." This lesson is about which of these rules can be captured by the single most useful object in the whole course: a **matrix**, a rectangular grid of numbers, arranged in rows and columns.

**Step 2: linearity — the one property that qualifies a rule for matrix treatment.** Not every rule counts. The special ones are called **linear transformations**, and they have to respect the two operations you already know from lesson 1: addition and scaling. Formally, a transformation $T$ is linear if, for all vectors $u, v$ and every scalar $c$:

$$T(u + v) = T(u) + T(v), \qquad T(cu) = cT(u)$$

Read these in words before symbols. The first says: transforming a combined input gives the same result as transforming each piece separately and adding the outputs. The second says: scaling the input first and then transforming gives the same answer as transforming first and then scaling. Translate this into a trading example: if $T$ converts a book's positions into risk exposure, these two properties say that the risk of a merged book equals the sum of the risks of its pieces, and doubling every position doubles the resulting risk. That's a genuinely useful property to be able to rely on — and it's also why a rule that breaks it (say, one with a flat fee tacked on regardless of size) causes real problems if you mistakenly treat it as linear. You'll check exactly this kind of rule in Problem 6.

**Step 3: the payoff for being careful about linearity.** Here's the deep, useful fact that makes Step 2 worth the trouble: every linear transformation between finite-dimensional spaces can be written as multiplication by a matrix, $T(x) = Ax$. In other words, "linear transformation" and "matrix" turn out to be two names for the same underlying object. Once you know this, the rest of the lesson is really just one task: learn to compute and read $Ax$ fluently, because that computation *is* what a linear transformation does.

**Step 4: how matrix-vector multiplication actually works, one dot product at a time.** Say $A$ has $m$ rows and $n$ columns — written $m \times n$ — and $x$ is a vector with $n$ entries (it must match the number of columns, or the multiplication isn't even defined). The product $Ax$ is a new vector with $m$ entries. Here is the mechanical fact to lock in before anything else: **each entry of $Ax$ is nothing but a dot product** — specifically, the dot product of one row of $A$ with the entire vector $x$.

$$(Ax)_i = \sum_{j=1}^n A_{ij} x_j$$

Read this as an instruction: to get output entry $i$, take row $i$ of $A$, line it up against $x$ entry-for-entry, multiply matching pairs, and add — exactly the dot product from lesson 1. Do that once per row of $A$, and you've produced the entire vector $Ax$. Nothing new is happening here mathematically; a matrix-vector product is just $m$ dot products, computed once each and stacked into a column. That's why lesson 1 wasn't a detour — the dot product is the atomic operation, and a matrix is simply a way of organizing many of them so they run together in one step.

**Step 5: why quants care — reading a matrix as a "book of exposures."** Suppose you trade 3 assets, and each asset has a known sensitivity ("beta") to 2 risk factors — say, the market factor and an interest-rate factor. Before writing any matrix, notice what you're really doing: recording, for each asset, two numbers describing how it reacts to each factor. Stack those numbers into a $3 \times 2$ exposure matrix $B$ (3 assets as rows, 2 factors as columns):

$$B = \begin{bmatrix} 1.2 & -0.3 \\ 0.8 & 0.5 \\ 1.0 & 0.0 \end{bmatrix}$$

Row 1 says Asset 1 has market beta 1.2 and rate beta -0.3. Now suppose this month's factor returns are $f = \begin{bmatrix} f_{mkt} \\ f_{rate} \end{bmatrix}$. By Step 4, $Bf$ is computed one row at a time — row 1 of $B$ dotted with $f$ gives Asset 1's factor-driven return, row 2 gives Asset 2's, row 3 gives Asset 3's — producing a 3-entry output vector: the factor-driven return of every asset, all at once. That is the entire mathematical machinery behind a factor model. We'll go much deeper into this in lesson 3, but the intuition should already click: **a matrix transforms a small set of factor moves into asset-level effects**, and it does it via nothing more exotic than a row of dot products.

**Step 6: matrices as geometric transformations — building intuition on the plane.** It helps to also watch matrices act on simple 2D vectors, because the geometric picture transfers directly to portfolio construction. Consider:

$$R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$$

Applied to any vector in $\mathbb{R}^2$, $R$ rotates it 90° counterclockwise, and — unlike a general transformation — never changes its length. Example 3 below verifies this by hand for $v=(5,2)$:

![Vector v rotated 90 degrees to Rv, both lying on the same dashed circle of radius sqrt(29)](/diagrams/stage-1/linear-algebra-essentials/02-rotation-preserves-length.svg)

Now consider a different kind of matrix:

$$S = \begin{bmatrix} 2 & 0 \\ 0 & 0.5 \end{bmatrix}$$

Notice its off-diagonal entries are zero — a matrix with this shape is called **diagonal**. $S$ stretches the first coordinate by a factor of 2 and shrinks the second by half, with no mixing between the two coordinates at all:

![The unit square stretched by S=diag(2, 0.5) into a 2-by-0.5 rectangle, with no rotation or shearing](/diagrams/stage-1/linear-algebra-essentials/02-diagonal-stretch-transform.svg)

In portfolio terms, a diagonal matrix like $S$ is exactly what you get when you rescale each asset's position independently, without letting the assets interact. That's precisely the shape of a diagonal covariance matrix (no correlation between assets), which is why "diagonal" keeps reappearing throughout this course as the mathematically simple, intuition-building special case.

**Step 7: two special matrices worth memorizing now, because you'll lean on them soon.** The **identity matrix** $I$ has 1's running down its diagonal and 0's everywhere else, and it satisfies $Ix = x$ for any $x$ — feeding a vector through it changes nothing. It plays the same role for matrices that the number 1 plays for ordinary multiplication: a "do nothing" element. The **zero matrix**, by contrast, sends every vector to the zero vector. Keep the identity matrix in mind especially — once we reach matrix inverses in lesson 5, $A^{-1}A = I$ is the defining property that makes something an inverse in the first place.

**Step 8: the other way to read $Ax$ — as a linear combination of columns.** So far you've read $Ax$ row by row, as $m$ separate dot products. There's a second, equally valid way to read the exact same computation, column by column instead: $Ax$ is a *linear combination of the columns of $A$*, weighted by the entries of $x$. If $A$ has columns $a_1, a_2, \dots, a_n$, then:

$$Ax = x_1 a_1 + x_2 a_2 + \cdots + x_n a_n$$

In words: take the first column of $A$, scale it by $x_1$; take the second column, scale it by $x_2$; and so on; then add every scaled column together. This is the exact same arithmetic as Step 4, just grouped differently — you'll confirm both views give an identical answer in Example 1. Why bother with a second way of seeing the same thing? Because this reframing is enormously useful in trading. If each column of $A$ is a "basis strategy" (a momentum sleeve, a value sleeve, a carry sleeve), and $x$ is how much capital you allocate to each sleeve, then $Ax$ is your combined position vector across the underlying assets. Every multi-strategy book, every combination of trading signals, is a linear combination of columns — which is exactly matrix-vector multiplication, viewed from this angle instead of the row-by-row one.

**Why this all matters going forward.** In lesson 3 you'll extend this to matrix-*matrix* multiplication, the operation needed to build covariance matrices and multi-factor models properly. In lesson 6 you'll learn that certain special vectors, when multiplied by a matrix, don't rotate or mix at all — they just get scaled, nothing else. Those are eigenvectors, and they're the key to understanding what a matrix "really does" at a structural level, especially for covariance matrices in risk analysis. None of that works without the mechanical fluency you're building here: knowing exactly what $Ax$ means, computed two equivalent ways (dot products of rows, or a linear combination of columns), and knowing how to read a matrix as either a geometric transformation or a book of financial exposures.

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

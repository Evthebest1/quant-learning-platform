---
title: "Convex Optimization: Why Convexity Matters"
order: 7
est_minutes: 30
---

## Theory

In Stage 1 you learned that for a convex function of one variable, any local minimum is automatically the global minimum. Every method in this module so far has quietly relied on that fact. Gradient descent (Lesson 2) only follows local slope, so it can only promise a *local* minimum. The Lagrange and KKT conditions (Lessons 4 and 6) only identify points where no small move helps. Whether "locally best" means "actually best" depends on one property: **convexity**. This lesson extends the idea to many variables and to constraints, gives you practical tests for it, and explains why quants go to considerable effort to formulate problems as convex.

### Step 1: Convex sets, the shape of the feasible region

A set $C$ is **convex** if, for any two points in $C$, the entire straight segment between them is also in $C$. Visually: no dents, no holes, no separate pieces.

The segment between points $x$ and $y$ consists of the points $\theta x + (1 - \theta)y$ for $\theta$ between 0 and 1. At $\theta = 1$ you are at $x$, at $\theta = 0$ at $y$, at $\theta = 0.5$ at the midpoint.

Portfolio examples, with weights $w$:

- **Fully invested, long-only** ($\sum_i w_i = 1$, $w_i \ge 0$) is convex. Mix two such portfolios in any proportion and the weights still sum to 1 and stay nonnegative.
- **"Hold exactly one asset"** is not convex. The portfolios $(1, 0)$ and $(0, 1)$ each hold one asset, but their midpoint $(0.5, 0.5)$ holds two.
- **"Every position is either zero or at least 5%"** (a minimum trade size) is not convex. The weights $0$ and $0.05$ are allowed for one asset, but their midpoint $0.025$ is not.

Linear constraints, of the kind in Lessons 5 and 6, always produce convex sets. Trouble comes from "either/or" rules and counting rules ("at most 20 names").

### Step 2: Convex functions in many variables: the chord test

A function $f$ is **convex** if, for any two points $x$ and $y$ and any $\theta \in [0, 1]$,

$$
f\big(\theta x + (1 - \theta)y\big) \le \theta f(x) + (1 - \theta) f(y)
$$

In words: the function at a blend of two points is at most the same blend of the function values. Geometrically, the chord between two points on the graph lies on or above the graph. This is the Stage 1 chord picture, but it now applies in any number of dimensions.

A quick number check with $f(x) = x^2$, $x = 0$, $y = 2$, $\theta = 0.5$: the left side is $f(1) = 1$, the right side is $0.5 \times 0 + 0.5 \times 4 = 2$. Indeed $1 \le 2$.

Portfolio variance passes this test for a nice financial reason: blending two portfolios can only diversify. The variance of the blend is at most the blend of the variances.

### Step 3: The practical test: the Hessian

Checking the chord inequality for every pair of points is impractical. For twice-differentiable functions there is a test that generalizes "$f'' \ge 0$." The **Hessian** $H$ of $f$ is the matrix of second partial derivatives, $H_{ij} = \partial^2 f/\partial x_i \partial x_j$. Then:

$$
f \text{ is convex} \iff H \text{ has no negative eigenvalues everywhere}
$$

A symmetric matrix with no negative eigenvalues is called **positive semidefinite** (PSD). If all eigenvalues are strictly positive, the function is **strictly convex**, which also guarantees at most one minimizer.

Why eigenvalues? The eigenvalues of $H$ are the curvatures of $f$ along special perpendicular directions (you met eigenvalues in Stage 1's linear algebra module). A negative one means that along some direction the function curves downward, like a dome, and a dome is not convex. In two dimensions a shortcut exists: the symmetric matrix $\begin{pmatrix} a & b \\ b & c \end{pmatrix}$ is PSD exactly when $a \ge 0$, $c \ge 0$, and $ac - b^2 \ge 0$.

For portfolio variance $f(w) = w^\top \Sigma w$, the Hessian is $2\Sigma$ everywhere. Is $\Sigma$ PSD? Yes, for a reason that needs no computation: $w^\top \Sigma w$ is the variance of a portfolio, and variances are never negative. That single fact is why mean-variance optimization is well-behaved.

### Step 4: Convex problems and the big guarantee

A **convex optimization problem** is: minimize a convex function over a convex set. In the standard form from Lesson 1, that means a convex objective, convex inequality constraints $g_i(x) \le 0$, and linear equality constraints.

The guarantee: **in a convex problem, every local minimum is a global minimum.** The reasoning is short. Suppose $x$ is a local minimum but some feasible $y$ has $f(y) < f(x)$. The segment from $x$ to $y$ lies in the feasible set (convex set). Along it, the chord test says $f$ is at most the blend $\theta f(x) + (1 - \theta)f(y)$, which is strictly less than $f(x)$ for every point other than $x$ itself, including points arbitrarily close to $x$. So $x$ was not a local minimum after all. Contradiction.

Consequences that matter in practice:

- Any algorithm that finds a local minimum (gradient descent, Newton, a QP solver) has found *the* answer.
- KKT conditions are not just necessary but sufficient: any point satisfying them is globally optimal. That is why the checks in Lesson 6 were conclusive.
- Solvers can certify optimality and detect infeasibility reliably, and scale to huge problems.

LPs and QPs with a PSD matrix are both convex problems, which is why they were so well-behaved.

### Step 5: What non-convexity looks like

Take $f(x) = x^4 - 3x^2 + x$. It has two valleys: a deep one near $x = -1.30$ with $f \approx -3.51$ and a shallow one near $x = 1.13$ with $f \approx -1.07$, separated by a hump near $x = 0.17$. Its second derivative $f''(x) = 12x^2 - 6$ is negative for $|x| < 0.7071$, so it is not convex.

![A double-well curve with two valleys separated by a hump; four starting points marked with x's and their gradient-descent endpoints marked with dots, showing left-of-the-hump starts landing in the deep valley and right-of-the-hump starts landing in the shallow one](/diagrams/stage-3/optimization-methods/07-nonconvex-two-valleys.svg)

Gradient descent started on the right slides into the shallow valley and stops there, perfectly satisfied, never learning that a better valley exists. Example 2 shows this in code.

Non-convex problems common in quant finance:

- **Cardinality constraints**: "at most 30 stocks" (not a convex set, Step 1).
- **Minimum lot sizes and fixed transaction fees**: either you trade nothing or you trade at least a minimum, and pay a fixed fee.
- **Maximizing the Sharpe ratio** directly: a ratio of expected return to volatility is not concave in the weights. (A standard reformulation turns it into a convex QP, a nice example of why formulation matters.)
- **Calibrating stochastic volatility models** and **training neural networks**: bumpy objectives with many local minima.

### Step 6: How practitioners deal with it

1. **Reformulate** into an equivalent convex problem when possible (the max-Sharpe trick, or turning absolute deviations into linear constraints as in Lesson 5).
2. **Relax**: replace a hard constraint with a convex approximation, solve, then repair. For example, replace "at most 30 names" with a penalty that pushes small weights to zero (the lasso idea, next lesson).
3. **Multi-start**: run a local method from many starting points and keep the best (Lesson 9). No guarantee, but often good enough.
4. **Accept local optima knowingly**: in deep learning, a good local minimum is typically all anyone needs.

The habit to build: before solving anything, ask "is this convex?" If yes, trust the solver. If not, you need a strategy.

## Examples

**Example 1: Hessian tests for three functions.**

(a) $f(x, y) = x^2 + xy + y^2$. The Hessian is $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, eigenvalues 1 and 3. Both positive: strictly convex, one global minimum (at the origin).

(b) $f(x, y) = x^2 + 3xy + y^2$. Hessian $\begin{pmatrix} 2 & 3 \\ 3 & 2 \end{pmatrix}$, eigenvalues $-1$ and 5. Not convex. The origin has zero gradient but is a **saddle point**: along $x = y$ the function is $5x^2$ (a valley), along $x = -y$ it is $-x^2$ (a ridge). The 2x2 shortcut agrees: $ac - b^2 = 4 - 9 < 0$.

(c) $f(x, y) = (2x + y)^2 = 4x^2 + 4xy + y^2$. Hessian $\begin{pmatrix} 8 & 4 \\ 4 & 2 \end{pmatrix}$, eigenvalues 0 and 10. Convex but not strictly: every point on the line $2x + y = 0$ achieves the minimum value 0. Convexity guarantees all minima are equally good, but not that there is only one.

*Why this matters on a desk:* case (c) is exactly what happens when two assets are perfectly correlated. The covariance matrix has a zero eigenvalue, and the optimizer cannot distinguish between portfolios that swap one asset for the other. The weights it returns are then arbitrary and can jump wildly day to day. The next lesson's ridge penalty is the standard fix.

**Example 2: Where you start decides where you end.**

```python
import numpy as np

f = lambda x: x**4 - 3 * x**2 + x
df = lambda x: 4 * x**3 - 6 * x + 1

def descend(x, eta=0.01, steps=2000):
    for _ in range(steps):
        x -= eta * df(x)
    return x

for start in [-2.0, -0.5, 0.5, 2.0]:
    x = descend(start)
    print(f"start {start:+.1f} -> x = {x:+.4f}, f(x) = {f(x):+.4f}")
```

Output:

```
start -2.0 -> x = -1.3008, f(x) = -3.5139
start -0.5 -> x = -1.3008, f(x) = -3.5139
start +0.5 -> x = +1.1309, f(x) = -1.0702
start +2.0 -> x = +1.1309, f(x) = -1.0702
```

Every run converges, and each looks successful in isolation. But the two runs started on the right report a minimum of $-1.07$ when the true minimum is $-3.51$. The dividing line is the hump at $x \approx 0.17$ (the third root of $f'(x) = 0$, where $f'' < 0$, a local maximum): starts to its left end up in the left valley, starts to its right in the right valley.

*Why this matters on a desk:* two quants calibrating the same model from different initial guesses can get different parameters and both believe they are right. For a non-convex calibration, the starting point is part of the result and should be recorded and stress-tested.

**Example 3: Classifying portfolio constraints.**
Which of these rules keep the feasible set convex?

- "Portfolio volatility at most 20%": $w^\top \Sigma w \le 0.04$. The left side is a convex function, and the set where a convex function is below a level is convex (an ellipsoid). Convex.
- "Beta between 0.9 and 1.1": $0.9 \le \sum_i \beta_i w_i \le 1.1$. Two linear inequalities. Convex.
- "Portfolio volatility at least 10%": $w^\top \Sigma w \ge 0.01$. This is the *outside* of an ellipsoid, which has a hole in the middle. Not convex.
- "At most 30 names." Not convex (Step 1).

*Why this matters on a desk:* the first two can go straight into a QP solver. The last two turn the problem into something much harder, so it is worth asking whether the business really needs them in that exact form.

## Problems

**Problem 1.** Verify the chord inequality for $f(x) = x^2$ with $x = 1$, $y = 5$, $\theta = 0.25$.

**Problem 2.** Use the 2x2 test (or eigenvalues) to decide whether each function is convex: (a) $f(x, y) = 3x^2 + 2xy + y^2$; (b) $f(x, y) = x^2 - 4xy + y^2$.

**Problem 3.** Which of these sets are convex? (a) $\{w : \sum_i w_i = 1, \ w_i \ge 0\}$. (b) $\{w : \sum_i w_i = 1, \ \text{each } w_i = 0 \text{ or } 0.05 \le w_i \le 1\}$. (c) $\{w : \sum_i \beta_i w_i = 0\}$ (beta-neutral). (d) $\{x : x^2 \ge 1\}$.

**Problem 4.** For $f(x) = x^4 - 3x^2 + x$, find the interval(s) on which $f$ is convex. Use this to explain why gradient descent can end in different places depending on the start.

**Problem 5.** Two assets are perfectly correlated, each with volatility 0.20, so $\Sigma = \begin{pmatrix} 0.04 & 0.04 \\ 0.04 & 0.04 \end{pmatrix}$. (a) Show that every fully invested portfolio ($w_1 + w_2 = 1$) has the same variance, and give the Hessian's eigenvalues. (b) Add the penalty $0.01(w_1^2 + w_2^2)$ to the objective. Find the new minimizer and explain why it is now unique.

## Solutions

**Solution 1.** The blended point is $0.25 \times 1 + 0.75 \times 5 = 4$, so the left side is $f(4) = 16$. The right side is $0.25 \times 1 + 0.75 \times 25 = 0.25 + 18.75 = 19$. Since $16 \le 19$, the inequality holds: the chord lies above the curve at that point.

**Solution 2.** (a) Hessian $\begin{pmatrix} 6 & 2 \\ 2 & 2 \end{pmatrix}$: $a = 6 \ge 0$, $c = 2 \ge 0$, $ac - b^2 = 12 - 4 = 8 > 0$. Positive definite (eigenvalues $4 \pm 2\sqrt{2}$, about 1.17 and 6.83), so strictly convex.
(b) Hessian $\begin{pmatrix} 2 & -4 \\ -4 & 2 \end{pmatrix}$: $ac - b^2 = 4 - 16 = -12 < 0$. Not PSD (eigenvalues $-2$ and 6), so not convex. Along the direction $x = y$ the function is $x^2 - 4x^2 + x^2 = -2x^2$, a downward parabola.

**Solution 3.** (a) Convex: it is defined by linear constraints (the "probability simplex"). (b) Not convex: for a single asset, weights 0 and 0.05 are allowed but their midpoint 0.025 is not. More precisely, the portfolios $(1, 0, \dots)$ and $(0.95, 0.05, \dots)$ are feasible, while their midpoint $(0.975, 0.025, \dots)$ is not. (c) Convex: one linear equation (a hyperplane). (d) Not convex: it is $x \le -1$ together with $x \ge 1$; the points $-1$ and $1$ are in the set but their midpoint 0 is not.

**Solution 4.** $f''(x) = 12x^2 - 6 \ge 0$ exactly when $x^2 \ge 0.5$, i.e. $x \le -0.7071$ or $x \ge 0.7071$. So $f$ is convex on each of those two intervals separately, but not on $(-0.7071, 0.7071)$, where it curves downward. That concave stretch contains the hump (local maximum near $x = 0.17$) separating the two valleys. Gradient descent always moves downhill, so it can never climb over the hump: a start to its left rolls into the left valley ($x \approx -1.30$), a start to its right into the right one ($x \approx 1.13$). On a convex function there would be no hump and only one valley.

**Solution 5.** (a) $w^\top \Sigma w = 0.04w_1^2 + 0.08w_1w_2 + 0.04w_2^2 = 0.04(w_1 + w_2)^2 = 0.04$ whenever $w_1 + w_2 = 1$. Every split gives variance 0.04 (volatility 0.20): the two assets are interchangeable. The Hessian is $2\Sigma$ with eigenvalues 0 and 0.16 ($\Sigma$ itself has eigenvalues 0 and 0.08). The zero eigenvalue is the flat direction $(1, -1)$: swapping one asset for the other changes nothing.
(b) On the budget line the objective becomes $0.04 + 0.01(w_1^2 + w_2^2)$. With $w_2 = 1 - w_1$, minimize $w_1^2 + (1 - w_1)^2$: derivative $2w_1 - 2(1 - w_1) = 0$ gives $w_1 = 0.5$. The unique minimizer is $(0.5, 0.5)$. The new Hessian is $2\Sigma + 0.02I$, with eigenvalues $0.02$ and $0.18$, both strictly positive, so the objective is strictly convex and cannot have two minimizers. A small penalty on the size of the weights picks out one sensible answer from a flat valley. That is exactly the idea behind ridge regression in the next lesson.

---
title: "Formulating an Optimization Problem"
order: 1
est_minutes: 28
---

## Theory

In Stage 1 you learned how to find the best point of a function: take the derivative, set it to zero, check the second derivative or convexity. That toolkit assumed someone had already handed you the function. On a real desk, nobody does. A portfolio manager says "I want more return but I can't take more risk, and compliance says no single name above 5%." Before any math can happen, somebody has to turn that sentence into a precise problem. That translation step is called **formulation**, and it is where most real-world optimization goes right or wrong. This module is about solving optimization problems; this first lesson is about writing them down correctly.

### Step 1: The three ingredients, in plain language

Every optimization problem has exactly three parts.

1. **Decision variables**: the numbers you are allowed to choose. In a portfolio, these are the weights (or dollar amounts) in each asset. In a hedge, it is the number of futures contracts. If you cannot change it, it is not a decision variable; it is a given input (data).
2. **Objective function**: a single number that scores each possible choice, and that you want to make as large or as small as possible. Expected profit, portfolio variance, tracking error, transaction cost.
3. **Constraints**: rules the choice must obey. Weights sum to 1. No short positions. Total capital used is at most \$1,000,000.

A concrete example before any notation. You have \$100 to split between two strategies. Strategy A is expected to return 8\% a year, strategy B 5\%. Decision variables: $x$ = dollars in A, $y$ = dollars in B. Objective: expected profit $0.08x + 0.05y$, to be maximized. Constraints: $x + y \le 100$ (you only have 100), $x \ge 0$, $y \ge 0$ (no shorting). That is a complete formulation. Without further constraints the answer is obvious (everything in A), which already tells you something: an optimizer will push hard toward whatever the objective rewards, and only the constraints stop it.

### Step 2: The standard notation

Collect the decision variables into a vector $x = (x_1, \dots, x_n)$. The general problem is written

$$
\begin{aligned}
\min_{x} \quad & f(x) \\
\text{subject to} \quad & g_i(x) \le 0, \quad i = 1, \dots, m \\
& h_j(x) = 0, \quad j = 1, \dots, p
\end{aligned}
$$

Here $f$ is the objective, each $g_i(x) \le 0$ is an **inequality constraint**, and each $h_j(x) = 0$ is an **equality constraint**. Read "subject to" as "but only among choices that satisfy."

Why always "minimize" and always "$\le 0$"? Because any problem can be rewritten into this shape, and solvers are written to accept one shape:

- Maximizing $f$ is the same as minimizing $-f$. The best point is identical; only the sign of the objective value flips.
- A constraint $x_1 + x_2 \le 100$ becomes $x_1 + x_2 - 100 \le 0$.
- A constraint $x_1 \ge 0$ becomes $-x_1 \le 0$.

This matters practically: `scipy.optimize` only minimizes, so every time you want to maximize a return or a Sharpe ratio in code, you will hand it the negative.

### Step 3: The feasible set

A choice $x$ that satisfies every constraint is called **feasible**. The collection of all feasible choices is the **feasible set** (or feasible region). Optimization means: search only inside the feasible set, and within it find the point with the best objective value. That point is the **optimal solution** $x^*$, and $f(x^*)$ is the **optimal value**.

Picture the two-strategy example. The constraints $x \ge 0$, $y \ge 0$, $x + y \le 100$ carve out a triangle in the plane with corners $(0,0)$, $(100,0)$, $(0,100)$. Every point inside or on the edge of that triangle is a legitimate allocation.

![A shaded triangle bounded by the axes and the budget line, with a feasible point at (60, 30) marked inside and an infeasible point at (70, 40) marked outside it](/diagrams/stage-3/optimization-methods/01-feasible-set-triangle.svg)

The point $(60, 30)$ is feasible (uses 90 dollars). The point $(70, 40)$ is not (uses 110). The point $(-20, 120)$ is not (short 20 of strategy A).

A constraint is called **binding** (or active) at a point if it holds with equality there. At $(60, 40)$ the budget constraint $x + y \le 100$ is binding: you are using all your capital. At $(60, 30)$ it is not binding: there is slack. This distinction becomes central later in the module, because binding constraints are exactly the ones that shape the answer.

### Step 4: Three things that can go wrong

Once a problem is written down, exactly one of three situations holds.

- **It has an optimal solution.** The normal case.
- **It is infeasible.** The constraints contradict each other, so the feasible set is empty. Example: "weights sum to 1, at most 20% in any asset, and only 4 assets available." The most you can possibly invest is $4 \times 0.20 = 0.80$, never 1. No solver can fix this; you have to relax a constraint.
- **It is unbounded.** The objective can be improved forever. Example: maximize expected return with weights summing to 1 but no limit on shorting. Short the worst asset by a billion and put the proceeds in the best one; the "expected return" grows without limit. In reality this is leverage risk the formulation forgot to price in.

Both failure modes almost always mean the formulation is missing something real, not that the math is broken. A solver reporting "infeasible" or "unbounded" is a message about your model of the world.

### Step 5: Translating trading language into math

Here are common desk phrases and their standard translations, with weights $w_1, \dots, w_n$ as decision variables:

| Desk phrase | Constraint |
|---|---|
| "Fully invested" | $w_1 + \cdots + w_n = 1$ |
| "Long-only" | $w_i \ge 0$ for every $i$ |
| "No position above 10%" | $w_i \le 0.10$ for every $i$ |
| "Tech at most 30% of the book" | $\sum_{i \in \text{tech}} w_i \le 0.30$ |
| "Beta-neutral" | $\sum_i \beta_i w_i = 0$ |

Notice the pattern: each rule becomes one equation or inequality in the decision variables. The objective is usually one of: maximize expected return, minimize variance, or a combination such as maximize (expected return minus a penalty times variance). Choosing between these is a business decision, not a math one, which is why formulation cannot be delegated entirely to software.

### Step 6: What makes a formulation "good"

Two formulations can describe the same business goal but be very different to solve. Later lessons will make this precise, but here is the preview. Problems where the objective and constraints are **linear** (Lesson 5) or where the objective is a convex quadratic with linear constraints (Lesson 6) are solved reliably and fast, even with thousands of variables. Problems with **convex** structure in general (Lesson 7) have the property you met in Stage 1: any local minimum is the global minimum. Problems with "at most 20 stocks" style rules are combinatorial and much harder.

So a skilled quant does not just write down *a* correct formulation; they look for a correct formulation that is also in a solvable family. Sometimes that means replacing an awkward objective with an equivalent convex one, or approximating a hard constraint with a tractable one and checking the answer afterwards.

## Examples

**Example 1: Allocating capital across three strategies.**
A fund has \$1,000,000 (write it as 1000 in thousands) to allocate among strategies 1, 2, 3 with expected annual returns 10%, 7%, 4%. Rules: long-only; no strategy above 500; strategies 1 and 2 together at most 700 because they share a risk factor; the whole budget need not be used.

Decision variables: $x_1, x_2, x_3$, in thousands of dollars. Formulation:

$$
\begin{aligned}
\max_{x} \quad & 0.10x_1 + 0.07x_2 + 0.04x_3 \\
\text{s.t.} \quad & x_1 + x_2 + x_3 \le 1000 \\
& x_1 + x_2 \le 700 \\
& 0 \le x_i \le 500, \quad i = 1,2,3
\end{aligned}
$$

Now test some candidates. $(500, 200, 300)$: budget $1000 \le 1000$, shared risk $700 \le 700$, all caps fine: feasible, profit $50 + 14 + 12 = 76$ thousand. $(600, 100, 300)$: violates the cap on strategy 1, infeasible. $(400, 400, 200)$: shared risk $800 > 700$, infeasible. $(300, 300, 400)$: feasible, profit $30 + 21 + 16 = 67$ thousand. The first candidate is better and has three binding constraints (budget, shared risk, cap on strategy 1). Lesson 5 will show that the optimum of a problem like this sits at such a "corner," and that $(500, 200, 300)$ is in fact optimal.

*Why this matters on a desk:* the shared-risk constraint is exactly the kind of rule a risk manager adds after two strategies blew up together. Writing it as $x_1 + x_2 \le 700$ is what lets the optimizer respect it automatically.

**Example 2: The minimum-variance hedge ratio.**
You hold one unit of a stock portfolio with volatility $\sigma_S = 0.25$ and want to short $h$ units of an index future with volatility $\sigma_F = 0.20$; the correlation is $\rho = 0.9$. Decision variable: $h$. Objective: the variance of the hedged position $S - hF$:

$$
V(h) = \sigma_S^2 - 2h\rho\sigma_S\sigma_F + h^2\sigma_F^2
$$

No constraints (or just $h \ge 0$). This is a one-variable convex quadratic, so the Stage 1 recipe applies: $V'(h) = -2\rho\sigma_S\sigma_F + 2h\sigma_F^2 = 0$ gives

$$
h^* = \frac{\rho\,\sigma_S}{\sigma_F} = \frac{0.9 \times 0.25}{0.20} = 1.125
$$

The hedged variance is $V(h^*) = \sigma_S^2(1 - \rho^2) = 0.0625 \times 0.19 = 0.011875$, a volatility of about $0.109$, down from $0.25$. The constraint $h \ge 0$ is not binding.

*Why this matters on a desk:* formulating "hedge as well as possible" as "minimize variance of the hedged book" is a choice. Minimizing the worst-case loss instead would be a different objective with a different answer.

**Example 3: Seeing the feasible set shrink.**
Two assets, weights $w_1, w_2$. Constraints: $w_1 + w_2 = 1$ and $0 \le w_i \le 0.7$. Substitute $w_2 = 1 - w_1$: the cap on $w_2$ says $1 - w_1 \le 0.7$, i.e. $w_1 \ge 0.3$. Combined with $w_1 \le 0.7$, the feasible set is the segment $0.3 \le w_1 \le 0.7$. A problem that looked two-dimensional is really a choice of one number in an interval. Tighten the caps to $0.4$ and you need $w_1 \ge 0.6$ and $w_1 \le 0.4$ at once: infeasible.

*Why this matters on a desk:* before running any solver, a quick check like this catches contradictory constraints, which are common when rules from compliance, risk, and the PM are stacked together.

## Problems

**Problem 1.** A trader wants to choose how many contracts $n$ of a futures hedge to buy so as to minimize the expected cost of hedging plus a penalty for remaining risk, and the exchange limits her to at most 400 contracts. Identify the decision variable, the objective, and the constraints (including any implicit one).

**Problem 2.** The feasible set is defined by $x + y \le 10$, $x - y \ge 2$, $y \ge 0$. For each point, say whether it is feasible and, if so, which constraints are binding: (a) $(6, 2)$, (b) $(5, 4)$, (c) $(11, 0)$, (d) $(2, 0)$.

**Problem 3.** Rewrite the problem "maximize $0.06w_1 + 0.09w_2$ subject to $w_1 + w_2 = 1$, $w_1 \ge 0.2$, $w_2 \ge 0$" into the standard form: a minimization with all inequalities written as $g_i(w) \le 0$.

**Problem 4.** A PM asks for a fully invested, long-only portfolio of 6 stocks with no stock above 15%. Is this feasible? What is the smallest per-stock cap that would make it feasible?

**Problem 5.** Explain why the problem "maximize $0.05w_1 + 0.03w_2$ subject to $w_1 + w_2 = 1$" has no optimal solution. Add one realistic constraint that fixes it, and state the resulting optimal weights.

## Solutions

**Solution 1.** Decision variable: $n$, the number of contracts. Objective: minimize (expected hedging cost + risk penalty) as a function of $n$. Constraints: $n \le 400$ from the exchange limit, and the implicit $n \ge 0$ since she is buying (if she could also sell, that constraint would change). If contracts must be whole numbers, there is also the integrality constraint $n \in \{0, 1, 2, \dots\}$; in practice with hundreds of contracts, people usually solve the continuous version and round.

**Solution 2.**
(a) $(6,2)$: $6 + 2 = 8 \le 10$, $6 - 2 = 4 \ge 2$, $2 \ge 0$. Feasible, no constraint binding (all have slack).
(b) $(5,4)$: $5 - 4 = 1 < 2$. Infeasible.
(c) $(11,0)$: $11 + 0 = 11 > 10$. Infeasible.
(d) $(2,0)$: $2 \le 10$, $2 - 0 = 2 \ge 2$ holds with equality, $0 \ge 0$ holds with equality. Feasible; $x - y \ge 2$ and $y \ge 0$ are binding. This point is a corner of the feasible region.

**Solution 3.** Flip the objective sign and move everything to one side:

$$
\begin{aligned}
\min_{w} \quad & -0.06w_1 - 0.09w_2 \\
\text{s.t.} \quad & 0.2 - w_1 \le 0 \\
& -w_2 \le 0 \\
& w_1 + w_2 - 1 = 0
\end{aligned}
$$

The optimal point is the same as the original problem's; the optimal objective value is the negative of the original. (Here the optimum is $w_1 = 0.2$, $w_2 = 0.8$, giving expected return $0.012 + 0.072 = 0.084$; the minimization reports $-0.084$.)

**Solution 4.** With 6 stocks each capped at 0.15, the most you can invest is $6 \times 0.15 = 0.90 < 1$, so "fully invested" is impossible: infeasible. You need $6c \ge 1$, i.e. $c \ge 1/6 \approx 0.1667$. At exactly $c = 1/6$ the only feasible portfolio is equal weight, with every cap binding, so in practice you would want the cap comfortably above that (say 20%) to leave the optimizer room to choose.

**Solution 5.** Substitute $w_2 = 1 - w_1$: expected return $= 0.05w_1 + 0.03(1 - w_1) = 0.03 + 0.02w_1$. This grows without limit as $w_1$ grows, and $w_1$ can be as large as you like as long as $w_2 = 1 - w_1$ goes equally negative (shorting asset 2 to fund asset 1). The problem is unbounded. Adding the long-only constraint $w_1 \ge 0$, $w_2 \ge 0$ restricts $w_1$ to $[0, 1]$, and the objective $0.03 + 0.02w_1$ is maximized at $w_1 = 1$, $w_2 = 0$, with expected return $0.05$. (A gross-leverage limit such as $|w_1| + |w_2| \le 2$ would also fix it, giving $w_1 = 1.5$, $w_2 = -0.5$.)

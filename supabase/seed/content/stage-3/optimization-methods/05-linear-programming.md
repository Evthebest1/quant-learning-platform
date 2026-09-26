---
title: "Linear Programming"
order: 5
est_minutes: 30
---

## Theory

Lagrange multipliers handle equality constraints. But most real rules are inequalities: "at most 60 in this strategy," "no more than our risk budget," "cash flows must at least cover the liabilities." The simplest family of problems that handles inequalities is **linear programming** (LP): problems where the objective and every constraint are linear. LPs sound restrictive, yet they are everywhere in finance, from matching a pension fund's liabilities with bonds to detecting arbitrage in option prices, and they can be solved reliably with millions of variables. This lesson shows why the answer to an LP always sits at a corner, and how to read the shadow prices that come with it.

### Step 1: What "linear" means here

A function is **linear** if it is a sum of constants times variables, like $0.08x + 0.05y$. No squares, no products of variables, no $\max$ or absolute values. A **linear program** is

$$
\begin{aligned}
\max_{x} \quad & c^\top x \\
\text{s.t.} \quad & A x \le b, \quad x \ge 0
\end{aligned}
$$

where $c$ is a vector of objective coefficients, each row of the matrix $A$ together with the matching entry of $b$ describes one constraint, and "$\le$" is read row by row. (It could equally be a minimization, and it may include equality constraints.)

Running example, the same one we will use throughout. You have 100 (think millions) to allocate between strategy A, expected return 8%, and strategy B, expected return 5%. Rules: total at most 100; strategy A has capacity for at most 60; and a risk budget: A uses 2 units of risk per dollar, B uses 1, with at most 150 units in total. Writing $x$ and $y$ for the amounts:

$$
\begin{aligned}
\max \quad & 0.08x + 0.05y \\
\text{s.t.} \quad & x + y \le 100, \quad x \le 60, \quad 2x + y \le 150, \quad x, y \ge 0
\end{aligned}
$$

### Step 2: The feasible region is a polygon

Each linear inequality, like $x + y \le 100$, cuts the plane in half along a straight line and keeps one side. Intersecting several half-planes gives a **convex polygon** (in more dimensions, a polyhedron). For our example, the corners, called **vertices**, are where pairs of constraint lines meet:

- $(0, 0)$: both nonnegativity constraints bind.
- $(60, 0)$: capacity $x \le 60$ and $y \ge 0$ bind.
- $(60, 30)$: capacity and the risk budget bind ($2 \times 60 + 30 = 150$).
- $(50, 50)$: budget and risk budget bind ($50 + 50 = 100$, $100 + 50 = 150$).
- $(0, 100)$: budget and $x \ge 0$ bind.

### Step 3: Why the optimum is at a corner

The objective $0.08x + 0.05y$ is constant along parallel straight lines: $0.08x + 0.05y = 4$, $= 5$, $= 6$, and so on. Increasing the objective means sliding that line outward, always parallel to itself. Keep sliding until the line is about to leave the polygon. The last point it touches is the optimum.

A straight line sliding across a polygon always last touches it at a vertex (or, if the line happens to be parallel to an edge, along a whole edge, whose endpoints are vertices). It can never last touch it in the middle of the region, because there is always more region further out. This is the **fundamental theorem of linear programming**: if an LP has an optimal solution, at least one vertex is optimal.

![The feasible polygon from the running example, with faint parallel objective lines sliding outward until the last one touches the polygon exactly at the vertex (50, 50)](/diagrams/stage-3/optimization-methods/05-lp-vertex-optimum.svg)

So for small problems you can just evaluate every corner:

| Vertex | $0.08x + 0.05y$ |
|---|---|
| $(0, 0)$ | 0 |
| $(60, 0)$ | 4.8 |
| $(60, 30)$ | 6.3 |
| $(50, 50)$ | 6.5 |
| $(0, 100)$ | 5.0 |

The optimum is $(50, 50)$ with expected return 6.5. Notice it is *not* "as much as possible in the better strategy." The risk budget stops you at $x = 50$, before the capacity limit of 60 matters.

### Step 4: How solvers do it at scale

With 10,000 variables, the number of vertices is astronomically large, so enumeration is out. The **simplex method** (1947) starts at one vertex and walks along edges to a neighboring vertex with a better objective, stopping when no neighbor is better. Because the feasible region and the objective are both linear, "no better neighbor" guarantees a global optimum. **Interior-point methods** instead move through the inside of the region toward the optimal corner. Modern solvers (including HiGHS, which `scipy.optimize.linprog` uses) combine both and solve large LPs in seconds.

A solver reports one of: optimal, **infeasible** (no point satisfies all constraints), or **unbounded** (the objective can improve forever), exactly the three outcomes from Lesson 1.

### Step 5: Shadow prices again

Each inequality constraint has a multiplier, just as in Lesson 4, and it means the same thing: the improvement in the optimal objective per unit of loosening that constraint. At $(50, 50)$ the binding constraints are the budget and the risk budget. Their multipliers solve "the objective's gradient is a combination of the binding constraints' gradients":

$$
(0.08, 0.05) = a\,(1, 1) + b\,(2, 1)
$$

From the two components: $a + 2b = 0.08$ and $a + b = 0.05$, so $b = 0.03$ and $a = 0.02$. One more unit of capital is worth 0.02 of expected return; one more unit of risk budget is worth 0.03. The capacity constraint $x \le 60$ is not binding, so its shadow price is 0: relaxing it would change nothing.

Shadow prices of inequality constraints are always $\ge 0$ in a maximization (loosening a rule can never hurt), and they are zero for non-binding constraints. That pairing, "either the constraint binds or its price is zero," is called **complementary slackness**, and it reappears in Lesson 6.

### Step 6: Where LPs appear in finance

- **Cash-flow matching.** Choose quantities of bonds so that their coupons and principal cover a schedule of liabilities (pension payments, say) at minimum cost. Linear in the quantities.
- **Arbitrage detection and super-replication.** Find the cheapest portfolio of traded assets whose payoff is at least an option's payoff in every scenario. If the option trades above that cost, there is an arbitrage. This is Stage 2's no-arbitrage logic, turned into an algorithm.
- **Index tracking with absolute deviations.** Minimizing the sum of absolute tracking errors looks nonlinear, but a standard trick (introduce a variable $t_i \ge |e_i|$ via $t_i \ge e_i$ and $t_i \ge -e_i$) turns it into an LP.
- **Execution scheduling.** Split a large order across time slots subject to volume limits, minimizing a linear cost estimate.

## Examples

**Example 1: The strategy allocation in code.**

```python
from scipy.optimize import linprog

# maximize 0.08x + 0.05y  ->  minimize -(0.08x + 0.05y)
c = [-0.08, -0.05]
A_ub = [[1, 1],      # x + y   <= 100  (capital)
        [1, 0],      # x       <= 60   (capacity of strategy A)
        [2, 1]]      # 2x + y  <= 150  (risk budget)
b_ub = [100, 60, 150]
res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=[(0, None), (0, None)])

print(res.status, res.message)
print("allocation:", res.x)
print("expected return:", round(-res.fun, 6))
print("shadow prices:", -res.ineqlin.marginals)
```

Output:

```
0 Optimization terminated successfully. (HiGHS Status 7: Optimal)
allocation: [50. 50.]
expected return: 6.5
shadow prices: [0.02 0.   0.03]
```

The solver finds the vertex $(50, 50)$ and reports the shadow prices we derived by hand: 0.02 for capital, 0 for capacity, 0.03 for risk. Two sign details: `linprog` only minimizes, so we negate the objective; and its reported `marginals` are for the minimization, so we negate them too.

*Why this matters on a desk:* the shadow prices are often more useful than the allocation itself. They tell the head of the desk that an extra unit of risk budget is worth more (0.03) than an extra unit of capital (0.02), so lobbying the risk committee is the better use of their time.

**Example 2: Cash-flow matching.**
A fund owes 50 in one year and 110 in two years. Available: bond A, a 1-year zero-coupon bond paying 100 at year 1, price 95; bond B, a 2-year bond paying 10 at year 1 and 110 at year 2, price 99. Buy $a$ units of A and $b$ units of B to cover the liabilities at minimum cost:

$$
\begin{aligned}
\min \quad & 95a + 99b \\
\text{s.t.} \quad & 100a + 10b \ge 50 \quad \text{(year 1)} \\
& 110b \ge 110 \quad \text{(year 2)} \\
& a, b \ge 0
\end{aligned}
$$

Year 2 forces $b \ge 1$. Buying more B than needed is wasteful, so $b = 1$. Then year 1 needs $100a \ge 50 - 10 = 40$, so $a = 0.4$. Cost: $95 \times 0.4 + 99 = 137$. Both constraints bind, a vertex, and `linprog` returns exactly $(0.4, 1)$ with cost 137.

*Why this matters on a desk:* pension funds and insurers do this with hundreds of bonds and decades of liabilities. The LP picks the cheapest combination automatically, and the shadow price of each year's constraint tells you what it costs to fund one more unit of liability in that year.

**Example 3: Super-replication and an arbitrage.**
One period, two states. A bond costs 1 and pays 1.05 in both states. A stock costs 100 and pays 120 (up) or 90 (down). A call with strike 100 pays 20 or 0 and is quoted at 12. What is the cheapest portfolio of bond ($x_1$ units) and stock ($x_2$ shares, either sign allowed) whose payoff is at least the call's in both states?

$$
\min \; x_1 + 100x_2 \quad \text{s.t.} \quad 1.05x_1 + 120x_2 \ge 20, \quad 1.05x_1 + 90x_2 \ge 0
$$

The optimum makes both constraints bind (a vertex). Subtracting: $30x_2 = 20$, so $x_2 = 2/3$; then $1.05x_1 = -60$, so $x_1 = -57.1429$ (borrow). Cost: $-57.1429 + 66.6667 = 9.5238$. `linprog` agrees: `[-57.14285714, 0.66666667]` with cost `9.5238`.

The call trades at 12, above the 9.52 cost of a portfolio that pays at least as much in every state. Sell the call, buy the replicating portfolio, pocket $12 - 9.5238 = 2.4762$ today, and the positions cancel at expiry. This is the replication argument from Stage 2, but the LP version scales to many assets and many states, where "solve two equations" is no longer enough.

*Why this matters on a desk:* the same LP, run across a whole option chain, is a standard sanity check for stale or erroneous quotes before they feed into a volatility surface.

## Problems

**Problem 1.** Solve by enumerating vertices: maximize $2x + 3y$ subject to $x + y \le 4$, $x + 3y \le 6$, $x, y \ge 0$.

**Problem 2.** Same constraints as Problem 1, but now maximize $x + 3y$. What is special about the solution?

**Problem 3.** A fund owes 100 at year 1 and 100 at year 2. Bond A is a 1-year zero paying 100 at year 1, price 96. Bond B pays a coupon of 5 at year 1 and 105 at year 2, price 98. Formulate the minimum-cost cash-flow matching LP and solve it.

**Problem 4.** One period, two states. A bond costs 1 and pays 1.02 in both states. A stock costs 50 and pays 60 or 45. A put with strike 50 pays 0 or 5 and is quoted at 3. Find the cheapest super-replicating portfolio of bond and stock. Is there an arbitrage, and if so, what trade captures it?

**Problem 5.** In Example 1, the risk budget's shadow price is 0.03. (a) Predict the optimal expected return if the risk budget rises from 150 to 160, and verify by finding the new optimal vertex. (b) What happens if it rises to 170? Why does the shadow price stop being accurate?

## Solutions

**Solution 1.** Vertices: $(0,0)$; $(4,0)$ where $x + y = 4$ meets $y = 0$; $(0,2)$ where $x + 3y = 6$ meets $x = 0$; and the intersection of $x + y = 4$ with $x + 3y = 6$: subtracting gives $2y = 2$, so $y = 1$, $x = 3$. (Check $(6, 0)$ is not feasible since $6 > 4$, and $(0, 4)$ is not since $12 > 6$.) Objective values: $0$, $8$, $6$, $9$. The optimum is $(3, 1)$ with value 9.

**Solution 2.** Values of $x + 3y$ at the vertices: $(0,0) \to 0$, $(4,0) \to 4$, $(0,2) \to 6$, $(3,1) \to 6$. Two vertices tie. The objective's level lines $x + 3y = \text{const}$ are parallel to the constraint $x + 3y \le 6$, so the whole edge from $(0, 2)$ to $(3, 1)$ is optimal: infinitely many optimal solutions, all with value 6. A solver will return one of them (typically a vertex). In practice, ties like this mean the model does not care how you choose along that edge, which is a hint that some real-world preference (lower turnover, say) is missing from the objective.

**Solution 3.** Buy $a$ units of A and $b$ units of B:

$$
\min \; 96a + 98b \quad \text{s.t.} \quad 100a + 5b \ge 100, \quad 105b \ge 100, \quad a, b \ge 0
$$

Year 2 needs $b \ge 100/105 = 0.952381$; take equality. Year 1 then needs $100a \ge 100 - 5 \times 0.952381 = 95.2381$, so $a = 0.952381$. Cost: $96 \times 0.952381 + 98 \times 0.952381 = 194 \times 0.952381 = 184.76$. Both constraints bind.

**Solution 4.** Minimize $x_1 + 50x_2$ subject to $1.02x_1 + 60x_2 \ge 0$ (up state) and $1.02x_1 + 45x_2 \ge 5$ (down state). Making both bind and subtracting: $15x_2 = -5$, so $x_2 = -1/3$ (short a third of a share). Then $1.02x_1 = 20$, so $x_1 = 19.6078$ (lend). Cost: $19.6078 - 16.6667 = 2.9412$.
The put is quoted at 3, above 2.9412. Arbitrage: sell the put for 3, short 1/3 share, lend 19.6078. Today you net $3 - 2.9412 = 0.0588$. At expiry, the bond-and-stock portfolio pays exactly the put's payoff in both states (0 up, 5 down), which covers what you owe on the short put.

**Solution 5.** (a) Prediction: $6.5 + 0.03 \times 10 = 6.8$. New vertex: budget and risk binding gives $x + y = 100$, $2x + y = 160$, so $x = 60$, $y = 40$. Check capacity: $x = 60 \le 60$, just binding. Return: $0.08 \times 60 + 0.05 \times 40 = 4.8 + 2.0 = 6.8$. Exactly as predicted.
(b) With 170, the budget and risk lines would meet at $x = 70$, which violates capacity. The optimum stays at $(60, 40)$ with return 6.8: the extra 10 units of risk budget are worth nothing, because capacity now binds instead. The shadow price is a local rate, valid only while the same set of constraints stays binding. Once a different constraint takes over, the price changes (here, the risk budget's price drops to 0).

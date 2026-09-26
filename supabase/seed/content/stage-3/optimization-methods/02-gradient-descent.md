---
title: "Gradient Descent"
order: 2
est_minutes: 30
---

## Theory

In Stage 1 you minimized functions by solving $f'(x) = 0$ with algebra. That works when the equation is simple. It stops working the moment the function has thousands of variables, or when the derivative equation has no closed-form solution, which is the normal situation for calibrating a pricing model, fitting a machine learning model to market data, or training a neural network. **Gradient descent** is the method that replaces "solve the equation" with "take small downhill steps until you stop moving." It is the single most used optimization algorithm in quantitative finance and machine learning.

### Step 1: The intuition: walking downhill in fog

Imagine standing on a hillside in thick fog. You cannot see the valley floor, but you can feel the slope under your feet. A sensible strategy: feel which direction goes downhill most steeply, take a step that way, and repeat. When the ground is flat under your feet, stop. You have not needed a map of the whole landscape, only local slope information at each point you visit.

That is all gradient descent is. The "landscape" is the function you want to minimize (say, pricing error of a model as a function of its parameters), the "position" is your current guess for the parameters, and the "slope under your feet" is the derivative at that guess.

### Step 2: Which way is downhill? The gradient, revisited

For a function of one variable, the derivative $f'(x)$ tells you the slope. If $f'(x) > 0$ the function increases to the right, so downhill is to the left; if $f'(x) < 0$ downhill is to the right. In both cases, **moving in the direction of $-f'(x)$ goes downhill**.

For a function of several variables $f(x_1, \dots, x_n)$, the **gradient** $\nabla f(x)$ is the vector of partial derivatives $\left(\frac{\partial f}{\partial x_1}, \dots, \frac{\partial f}{\partial x_n}\right)$, which you met in Stage 1. It points in the direction of steepest *increase*. So $-\nabla f(x)$ points in the direction of steepest *decrease*. Same rule, more dimensions.

### Step 3: The update rule, with numbers first

Take $f(x) = (x - 3)^2$. You know the answer is $x = 3$, which makes it a good test. The derivative is $f'(x) = 2(x - 3)$. Start at $x_0 = 0$ and always step a distance equal to $0.1$ times the negative slope:

- At $x_0 = 0$: slope is $2(0 - 3) = -6$. Step: $x_1 = 0 - 0.1 \times (-6) = 0.6$.
- At $x_1 = 0.6$: slope is $2(0.6 - 3) = -4.8$. Step: $x_2 = 0.6 + 0.48 = 1.08$.
- At $x_2 = 1.08$: slope is $-3.84$. Step: $x_3 = 1.08 + 0.384 = 1.464$.

The iterates creep toward 3, and the steps shrink automatically because the slope shrinks as you approach the bottom. In general, the **gradient descent update** is

$$
x_{k+1} = x_k - \eta\, \nabla f(x_k)
$$

where $x_k$ is the guess after $k$ steps and $\eta$ (the Greek letter eta) is the **step size**, also called the **learning rate** in machine learning. It is a number you choose.

### Step 4: The step size can make or break it

What if we had been greedy and used $\eta = 1.1$ on the same function? From $x_0 = 0$: $x_1 = 0 - 1.1 \times (-6) = 6.6$. That overshot the minimum at 3 by more than we started away from it. Next: slope $2(6.6 - 3) = 7.2$, so $x_2 = 6.6 - 7.92 = -1.32$. Then $x_3 = 8.184$. The iterates bounce back and forth across the valley, getting *further* away each time. The algorithm diverges.

We can see exactly why. For $f(x) = (x-3)^2$, the update is $x_{k+1} = x_k - 2\eta(x_k - 3)$. Subtract 3 from both sides:

$$
x_{k+1} - 3 = (1 - 2\eta)(x_k - 3)
$$

So the distance to the answer gets multiplied by $(1 - 2\eta)$ every step. With $\eta = 0.1$ the factor is $0.8$: the error shrinks by 20% per step. With $\eta = 1.1$ the factor is $-1.2$: the error grows by 20% and flips sign each step.

![Two lines on a log-scale y-axis: the distance from the minimum for η=0.1 falling steadily, and for η=1.1 growing steadily, starting from the same point](/diagrams/stage-3/optimization-methods/02-step-size-convergence.svg)

The method converges exactly when $|1 - 2\eta| < 1$, i.e. $0 < \eta < 1$.

The number 2 here is the second derivative $f''(x) = 2$, the **curvature**. For any quadratic whose curvature (in the steepest direction) is $L$, the same argument gives the rule

$$
0 < \eta < \frac{2}{L}
$$

Sharper curvature means a narrower valley, so you must take smaller steps to avoid jumping over it. For non-quadratic functions, $L$ is taken to be the largest curvature the function has, and the same bound guarantees steady progress.

### Step 5: Two dimensions and the zigzag problem

Now take $f(x, y) = x^2 + 5y^2$, an elongated bowl: shallow in the $x$ direction (curvature 2), steep in the $y$ direction (curvature 10). The gradient is $(2x, 10y)$. The step-size rule must respect the *steepest* direction: $\eta < 2/10 = 0.2$.

Here is the catch. With $\eta = 0.15$, the $y$ coordinate is multiplied by $1 - 0.15 \times 10 = -0.5$ each step (it flips sign, bouncing across the narrow valley, but shrinks), while $x$ is multiplied by $1 - 0.15 \times 2 = 0.7$ (it shrinks slowly). A step size small enough to be safe in the steep direction is timid in the shallow direction.

![Contour lines of an elongated bowl, with a zigzag path bouncing back and forth across the narrow direction while slowly sliding down the shallow direction toward the center](/diagrams/stage-3/optimization-methods/02-gradient-descent-zigzag.svg)

The path zigzags down a long narrow valley. The ratio of largest to smallest curvature, here $10/2 = 5$, is called the **condition number**; the larger it is, the slower gradient descent becomes. Lesson 9 shows how rescaling variables fixes this, and it matters constantly in practice: a model with one parameter measured in basis points and another in dollars is badly conditioned by construction.

### Step 6: When to stop

Gradient descent never lands exactly on the minimum; it approaches it. Common stopping rules: stop when the gradient's size $\|\nabla f(x_k)\|$ falls below a tolerance such as $10^{-8}$; stop when the objective barely changes between steps; or stop after a maximum number of iterations. Real code uses all three, and a run that hits the iteration limit should be treated as a warning, not a result.

### Step 7: Why quants care

For the problems in Stage 1, gradient descent is overkill. But three situations make it indispensable:

- **No closed form.** Calibrating a stochastic volatility model to a surface of option prices means minimizing squared pricing error over several parameters, with no formula for the answer.
- **Huge scale.** A machine learning model predicting returns from thousands of features has thousands of parameters. Solving the derivative equations directly is expensive; gradient steps are cheap.
- **Streaming data.** Its cousin, stochastic gradient descent (Lesson 9), updates using a small batch of data at a time, which is how every modern neural network is trained.

One important limitation: gradient descent only knows local slope. On a bowl-shaped (convex) function it finds the global minimum. On a bumpy function it stops at whichever valley it happens to walk into. Lesson 7 is devoted to when you can trust it.

## Examples

**Example 1: Converging and diverging on a parabola.**
Minimize $f(x) = (x - 3)^2$ from $x_0 = 0$.

With $\eta = 0.1$ (factor $0.8$ on the error): $x_1 = 0.6$, $x_2 = 1.08$, $x_3 = 1.464$, $x_4 = 1.7712$, $x_5 = 2.01696$. Check with the formula $x_k = 3 - 3(0.8)^k$: $x_5 = 3 - 3 \times 0.32768 = 2.01696$. The error after $k$ steps is $3 \times 0.8^k$, so to get within $0.001$ of the answer takes about $\ln(0.001/3)/\ln(0.8) \approx 36$ steps.

With $\eta = 1.1$ (factor $-1.2$): $x_1 = 6.6$, $x_2 = -1.32$, $x_3 = 8.184$, $x_4 = -3.2208$. The distance from 3 is $3.6, 4.32, 5.184, 6.2208$, growing by 20% per step. Divergence.

*Why this matters on a desk:* a model calibration that "explodes" to absurd parameter values after a few iterations is very often just a step size that is too large for the problem's curvature, not a bug in the model.

**Example 2: The zigzag in two dimensions.**
Minimize $f(x, y) = x^2 + 5y^2$ from $(5, 1)$ with $\eta = 0.15$. Each step multiplies $x$ by $0.7$ and $y$ by $-0.5$:

| Step $k$ | $x_k$ | $y_k$ | $f(x_k, y_k)$ |
|---|---|---|---|
| 0 | 5 | 1 | 30 |
| 1 | 3.5 | -0.5 | 13.5 |
| 2 | 2.45 | 0.25 | 6.315 |
| 3 | 1.715 | -0.125 | 3.01935 |
| 4 | 1.2005 | 0.0625 | 1.46073 |

The $y$ coordinate flips sign every step (bouncing across the steep walls) while $x$ slowly slides down the shallow floor. The objective still falls every step, roughly halving, because the step size respects $\eta < 2/L = 0.2$.

*Why this matters on a desk:* this zigzag is what an optimizer does when one parameter is far more sensitive than another, for instance a mean-reversion speed and a long-run volatility level in the same model.

**Example 3: Testing step sizes in code.**

```python
import numpy as np

def grad(p):
    x, y = p
    return np.array([2 * x, 10 * y])   # gradient of f(x, y) = x^2 + 5y^2

def gradient_descent(start, eta, steps):
    p = np.array(start, dtype=float)
    for _ in range(steps):
        p = p - eta * grad(p)
    return p

for eta in [0.05, 0.15, 0.19, 0.21]:
    p = gradient_descent([5.0, 1.0], eta, 50)
    print(f"eta={eta:.2f}  after 50 steps: x={p[0]:.3g}, y={p[1]:.3g}")
```

Output:

```
eta=0.05  after 50 steps: x=0.0258, y=8.88e-16
eta=0.15  after 50 steps: x=8.99e-08, y=8.88e-16
eta=0.19  after 50 steps: x=2.08e-10, y=0.00515
eta=0.21  after 50 steps: x=7.42e-12, y=117
```

Read it carefully. At $\eta = 0.05$ the $y$ direction converges but $x$ is still far from 0: too timid for the shallow direction. At $\eta = 0.15$ both are essentially 0. At $\eta = 0.19$, just under the limit $0.2$, the $y$ factor is $1 - 1.9 = -0.9$, so $y$ oscillates and decays slowly. At $\eta = 0.21$, just over the limit, the $y$ factor is $-1.1$ and $y$ has blown up to 117, even though $x$ looks perfect. One bad direction is enough to ruin the whole run.

## Problems

**Problem 1.** Minimize $f(x) = 2(x - 1)^2$ by gradient descent from $x_0 = 5$ with $\eta = 0.2$. Compute $x_1$, $x_2$, $x_3$, and the factor by which the error $x_k - 1$ shrinks each step.

**Problem 2.** For the same $f(x) = 2(x - 1)^2$: (a) what is the largest step size for which gradient descent converges? (b) What happens with $\eta = 0.25$? (c) What happens with $\eta = 0.5$, starting from $x_0 = 5$?

**Problem 3.** For $f(x, y) = 4x^2 + y^2$, write the gradient descent update for each coordinate, find the range of step sizes that guarantees convergence, and say which coordinate limits the step size.

**Problem 4.** In the hedging problem from Lesson 1, the hedged variance is $V(h) = 0.0625 - 0.09h + 0.04h^2$. Run three steps of gradient descent from $h_0 = 0$ with $\eta = 10$. Compare with the exact answer $h^* = 1.125$. Is a step size of 10 "too big"?

**Problem 5.** A colleague says: "Gradient descent is pointless, you can always just set the gradient to zero and solve." Give two reasons this is wrong in practice.

## Solutions

**Solution 1.** $f'(x) = 4(x - 1)$, so $x_{k+1} = x_k - 0.2 \times 4(x_k - 1) = x_k - 0.8(x_k - 1)$, and the error obeys $x_{k+1} - 1 = 0.2(x_k - 1)$.
$x_1 = 5 - 0.8 \times 4 = 1.8$. $x_2 = 1.8 - 0.8 \times 0.8 = 1.16$. $x_3 = 1.16 - 0.8 \times 0.16 = 1.032$.
The error goes $4 \to 0.8 \to 0.16 \to 0.032$: it shrinks by a factor of $0.2$ each step.

**Solution 2.** (a) The curvature is $L = f''(x) = 4$, so convergence requires $0 < \eta < 2/4 = 0.5$.
(b) With $\eta = 0.25$ the error factor is $1 - 0.25 \times 4 = 0$: from any start, $x_1 = x_0 - 0.25 \times 4(x_0 - 1) = 1$ exactly. It lands on the minimum in one step. (This is the step size $1/L$, which for a one-dimensional quadratic is exactly Newton's method, next lesson.)
(c) With $\eta = 0.5$ the factor is $1 - 2 = -1$: $x_1 = 5 - 0.5 \times 16 = -3$, $x_2 = -3 - 0.5 \times (-16) = 5$, and it bounces between 5 and $-3$ forever, never converging and never diverging. That is the boundary case of the rule.

**Solution 3.** The gradient is $(8x, 2y)$. Updates: $x_{k+1} = x_k - 8\eta x_k = (1 - 8\eta)x_k$ and $y_{k+1} = (1 - 2\eta)y_k$. Convergence needs $|1 - 8\eta| < 1$ and $|1 - 2\eta| < 1$, i.e. $\eta < 0.25$ and $\eta < 1$. Both hold exactly when $0 < \eta < 0.25$. The $x$ coordinate, with curvature 8, is the steep direction and limits the step size, consistent with $\eta < 2/L$ where $L = 8$.

**Solution 4.** $V'(h) = -0.09 + 0.08h$, so $h_{k+1} = h_k - 10(-0.09 + 0.08h_k)$.
$h_1 = 0 + 0.9 = 0.9$.
$h_2 = 0.9 - 10(-0.09 + 0.072) = 0.9 + 0.18 = 1.08$.
$h_3 = 1.08 - 10(-0.09 + 0.0864) = 1.08 + 0.036 = 1.116$.
The error $h_k - 1.125$ goes $-1.125 \to -0.225 \to -0.045 \to -0.009$, shrinking by a factor of $1 - 10 \times 0.08 = 0.2$ each step. A step size of 10 is not too big: the curvature is only $L = 0.08$, so the limit is $2/0.08 = 25$. This is a useful warning in the other direction: whether a step size is "big" depends entirely on the scale of the function. Variances of returns are small numbers, so sensible step sizes for them can look huge.

**Solution 5.** First, for most real problems the equation $\nabla f(x) = 0$ has no closed-form solution: calibrating an option pricing model, fitting a logistic regression, or training a neural network all produce nonlinear equations you cannot solve by algebra, so you need an iterative method anyway. Second, even when a closed form exists, it can be too expensive at scale: solving the normal equations for a model with a million parameters means working with a million-by-million matrix, while a gradient step costs roughly one pass through the data. (A third reason: with constraints, the unconstrained "set the gradient to zero" solution may be infeasible, as you saw in Stage 1.)

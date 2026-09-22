---
title: "Systems of Linear Equations and Solving for Weights"
order: 4
est_minutes: 28
---

## Theory

Every calculation so far has gone in one direction: you had weights or exposures, and you multiplied to get a return or a risk number. Now we flip it around. Suppose you know what outcome you *want*, and you need to solve backward for the weights that produce it. That's a system of linear equations, and it's the mathematical operation behind hedging, replication, and portfolio construction under constraints.

**The setup.** A system of linear equations is just a collection of linear equations sharing the same variables. In matrix form, it's always written:

$$Ax = b$$

where $A$ is a known $n \times n$ matrix (or $m \times n$ in general), $b$ is a known vector, and $x$ is the unknown vector you're solving for. Compare this to matrix-vector multiplication from lesson 2: there, you knew $A$ and $x$ and computed $b$. Here, you know $A$ and $b$, and you need $x$. It's the same equation, read in the opposite direction — and that reversal is precisely why we needed the inverse matrix machinery you'll formalize in lesson 5.

**Why a trader cares.** Here's the canonical example. You hold a position and want to hedge it using two other instruments so that your combined book has *zero* net exposure to two specific risk factors (say, market beta and duration). If your hedge instruments have known exposures to those two factors, and your existing position has known exposures too, then "how many units of each hedge instrument do I need?" is a 2-equation, 2-unknown linear system. You're not guessing sizes — you're solving $Ax = b$ where $A$ encodes the hedges' exposures, $x$ is the unknown hedge sizes, and $b$ is the (negative of the) exposure you're trying to cancel out.

Another everyday version: replicating a payoff. If you want a combination of three bonds to produce a specific set of cash flows at specific dates, matching each cash flow date gives you one equation, and the unknown face-value amounts to buy of each bond are your $x$. This is literally how fixed-income desks construct portfolios that replicate a liability schedule.

**Solving small systems by hand: elimination.** For 2×2 and 3×3 systems, the standard method is Gaussian elimination: use one equation to eliminate a variable from the others, repeat until you're down to one equation in one unknown, then back-substitute. Concretely, for:

$$\begin{aligned} 2x_1 + x_2 &= 8 \\ x_1 - x_2 &= 1 \end{aligned}$$

Add the two equations to eliminate $x_2$: $3x_1 = 9 \Rightarrow x_1 = 3$. Substitute back: $3 - x_2 = 1 \Rightarrow x_2 = 2$. That's elimination in miniature — scale and combine equations until variables drop out. For larger systems the same idea is organized more systematically (row-reduce an augmented matrix $[A \mid b]$ to a triangular form and back-substitute), but the underlying logic never changes: use known relationships to strip away unknowns one at a time.

**Existence and uniqueness — the question that actually matters in practice.** A system $Ax=b$ can have exactly one solution, no solution, or infinitely many solutions. This isn't a technicality; it's the difference between "there's one correct hedge ratio" and "this hedge is impossible with these instruments" or "there are infinitely many ways to hedge this, pick based on some other criterion (cost, liquidity)." A square system ($n$ equations, $n$ unknowns) has a *unique* solution precisely when the matrix $A$ is **invertible** (equivalently, when its rows/columns are linearly independent — no row is a combination of the others). If two of your hedge instruments have *proportional* exposures (say, one is just 2x the other's exposures to both factors), the system becomes degenerate: you can't independently target two factors with only one effective degree of freedom, no matter how you scale. This is called a **singular** system, and it's the entire subject of lesson 5.

**Linear independence, informally.** A set of vectors is linearly independent if none of them can be written as a combination of the others — each one contributes genuinely new "direction." When the columns of $A$ are linearly independent, $Ax=b$ has at most one solution for any $b$; when they're not, either you have no solution (the target $b$ isn't reachable) or infinitely many (there's redundancy, so multiple $x$'s produce the same $b$). In portfolio terms: if your hedging instruments are linearly independent with respect to the factors you care about, you have exactly enough flexibility to hit any target exposure profile. If they're not, you either can't hit certain targets, or you have leftover freedom to optimize on a secondary objective (like minimizing transaction costs) among all the $x$'s that work.

**Overdetermined systems, briefly.** Sometimes you have more equations than unknowns ($m > n$) — more constraints than free variables — and typically no exact solution exists. This is the regression / least-squares setting (you'll meet it properly in later stages), where instead of solving $Ax=b$ exactly, you find the $x$ that gets $Ax$ as close to $b$ as possible. Keep this in your peripheral vision: the same matrix machinery underlies both "solve exactly" and "solve approximately, optimally."

The desk-level takeaway: whenever you hear "size the hedge," "replicate this payoff," or "back out the weights that achieve this target exposure," someone is solving $Ax=b$. Getting comfortable setting up the matrix $A$ and vector $b$ correctly — translating a financial constraint into the language of a linear system — is the actual hard part; once it's set up, solving it is mechanical.

## Examples

**Example 1 — Pure computation via elimination.**
Solve:
$$\begin{aligned} 3x_1 + 2x_2 &= 16 \\ x_1 - x_2 &= -2 \end{aligned}$$
From equation 2: $x_1 = x_2 - 2$. Substitute into equation 1:
$$3(x_2-2) + 2x_2 = 16 \Rightarrow 3x_2 - 6 + 2x_2 = 16 \Rightarrow 5x_2 = 22 \Rightarrow x_2 = 4.4$$
Then $x_1 = 4.4 - 2 = 2.4$.

*Why this matters on a desk:* substitution and elimination are the same skill you'll use to size any 2-instrument hedge by hand before you ever trust a solver's output — always sanity check a solver against a hand solution on a small case.

**Example 2 — Sizing a two-factor hedge.**
You hold a position with exposure $+120$ to the market factor and $+40$ to the rate factor (units: thousands of dollars of factor exposure). You have two hedge instruments: Hedge A has exposures $(1.0, 0.5)$ per unit, Hedge B has exposures $(0.5, 1.0)$ per unit (market, rate). You want to fully cancel your exposure, so you need $x_1$ units of Hedge A and $x_2$ units of Hedge B such that:

$$\begin{aligned} 1.0x_1 + 0.5x_2 &= -120 \\ 0.5x_1 + 1.0x_2 &= -40 \end{aligned}$$

(Negative because you're canceling, not matching.) Multiply equation 1 by 2: $2x_1 + x_2 = -240$. Multiply equation 2 by 2: $x_1 + 2x_2 = -80$. Multiply the second new equation by 2: $2x_1+4x_2=-160$. Subtract the first new equation: $(2x_1+4x_2) - (2x_1+x_2) = -160-(-240) \Rightarrow 3x_2 = 80 \Rightarrow x_2 = 26.\overline{6}$.
From $2x_1+x_2=-240$: $2x_1 = -240-26.\overline{6} = -266.\overline{6} \Rightarrow x_1 = -133.\overline{3}$.

So you need to short about 133.3 units of Hedge A and long about 26.7 units of Hedge B (or the signs work out however your convention defines "unit"). Check: $1.0(-133.33)+0.5(26.67) = -133.33+13.33=-120$. ✓. $0.5(-133.33)+1.0(26.67) = -66.67+26.67=-40$. ✓.

*Why this matters on a desk:* this is the exact calculation — scaled up to many factors and many instruments — that a hedging desk runs every time it needs to neutralize a book against a defined set of risks.

**Example 3 — A system with no unique solution (preview of lesson 5).**
$$\begin{aligned} x_1 + 2x_2 &= 4 \\ 2x_1 + 4x_2 &= 9 \end{aligned}$$
Multiply equation 1 by 2: $2x_1+4x_2=8$. But equation 2 says $2x_1+4x_2=9$. Contradiction — $8 \ne 9$. No solution exists.

*Why this matters on a desk:* this is what happens when you try to hit two *different* exposure targets using two hedge instruments whose exposures are proportional (here, row 2 is exactly $2\times$ row 1) — they only span one independent direction, so most targets are simply unreachable. Recognizing this pattern early avoids wasting time trying to "solve" an impossible hedge.

## Problems

**Problem 1.** Solve $\begin{aligned} x_1 + x_2 &= 10 \\ 2x_1 - x_2 &= 5 \end{aligned}$.

**Problem 2.** Solve $\begin{aligned} 4x_1 - 3x_2 &= 1 \\ 2x_1 + x_2 &= 8 \end{aligned}$.

**Problem 3 (finance-flavored).** You need to hedge a position with exposures $(+60, +90)$ to factors (market, rate). Hedge C has exposures $(1, 3)$ per unit and Hedge D has exposures $(2, 1)$ per unit. Solve for the units $x_1$ (Hedge C) and $x_2$ (Hedge D) needed so the combined hedge exposures are $(-60, -90)$ (fully offsetting the position).

**Problem 4.** Determine whether $\begin{aligned} 2x_1 + 6x_2 &= 10 \\ x_1 + 3x_2 &= 5 \end{aligned}$ has a unique solution, no solution, or infinitely many. Justify by comparing the two equations.

**Problem 5 (finance-flavored, harder).** A desk wants a 3-bond portfolio (face amounts $x_1, x_2, x_3$) to produce exactly $1{,}000$ of cash flow in Year 1 and $1{,}000$ in Year 2, using only Bond X (pays $0.10$ per unit face in Year 1, $1.10$ per unit face in Year 2 — a 2-year bond with 10% coupon) and Bond Y (pays $1.05$ per unit face in Year 1 only — a 1-year zero paying 5\% over par, i.e. it matures in Year 1). Set up the 2-equation system in $x_1$ (units of Bond X) and $x_2$ (units of Bond Y) and solve for the face amounts needed.

**Problem 6.** For the system $\begin{aligned} x_1 - 2x_2 &= 3 \\ -2x_1+4x_2&=-6 \end{aligned}$, show that it has infinitely many solutions, and give the general form of all solutions in terms of a free parameter.

## Solutions

**Solution 1.**
Add the equations after doubling equation 1 won't directly help; instead add equation 1 and equation 2 directly won't eliminate cleanly either — let's eliminate $x_2$: equation 1 gives $x_2 = 10-x_1$. Substitute into equation 2: $2x_1-(10-x_1)=5 \Rightarrow 3x_1-10=5 \Rightarrow 3x_1=15 \Rightarrow x_1=5$. Then $x_2=10-5=5$.
Check: $5+5=10$ ✓; $2(5)-5=5$ ✓.

**Solution 2.**
From equation 2: $x_2 = 8-2x_1$. Substitute into equation 1: $4x_1-3(8-2x_1)=1 \Rightarrow 4x_1-24+6x_1=1 \Rightarrow 10x_1=25 \Rightarrow x_1=2.5$.
Then $x_2 = 8-2(2.5)=8-5=3$.
Check: $4(2.5)-3(3)=10-9=1$ ✓; $2(2.5)+3=5+3=8$ ✓.

**Solution 3.**
$$\begin{aligned} x_1 + 2x_2 &= -60 \\ 3x_1 + x_2 &= -90 \end{aligned}$$
From equation 1: $x_1 = -60-2x_2$. Substitute into equation 2: $3(-60-2x_2)+x_2=-90 \Rightarrow -180-6x_2+x_2=-90 \Rightarrow -5x_2=90 \Rightarrow x_2=-18$.
Then $x_1=-60-2(-18)=-60+36=-24$.
Check: $-24+2(-18)=-24-36=-60$ ✓; $3(-24)+(-18)=-72-18=-90$ ✓.
So you need $-24$ units of Hedge C (i.e., short 24) and $-18$ units of Hedge D (short 18).

**Solution 4.**
Multiply equation 2 by 2: $2x_1+6x_2=10$, which is *identical* to equation 1. The two equations are the same line — every point satisfying one satisfies the other. This system has **infinitely many solutions** (any $(x_1,x_2)$ with $x_1+3x_2=5$ works).

**Solution 5.**
Cash flow matching gives:
$$\begin{aligned} 0.10x_1 + 1.05x_2 &= 1000 \quad \text{(Year 1)}\\ 1.10x_1 + 0x_2 &= 1000 \quad \text{(Year 2)} \end{aligned}$$
From equation 2: $x_1 = 1000/1.10 = 909.0\overline{90}$.
Substitute into equation 1: $0.10(909.09) + 1.05x_2 = 1000 \Rightarrow 90.909 + 1.05x_2 = 1000 \Rightarrow 1.05x_2 = 909.091 \Rightarrow x_2 = 865.80$ (approx).
So the desk needs roughly \$909.09 face units of Bond X and $865.80 face units of Bond Y. Check Year 2: $1.10(909.09) = 1000.0$ ✓. Check Year 1: $0.10(909.09)+1.05(865.80) = 90.91+909.09 \approx 1000.0$ ✓ (small rounding).

**Solution 6.**
Multiply equation 1 by $-2$: $-2x_1+4x_2=-6$, which is exactly equation 2. The system is really just one independent equation, $x_1-2x_2=3$, repeated. Let $x_2 = t$ (free parameter, any real number). Then $x_1 = 3+2t$. General solution:
$$\begin{bmatrix}x_1\\x_2\end{bmatrix} = \begin{bmatrix}3\\0\end{bmatrix} + t\begin{bmatrix}2\\1\end{bmatrix}, \quad t \in \mathbb{R}$$
Infinitely many solutions, one for every value of $t$.

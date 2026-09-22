---
title: "Random Variables and Expectation"
order: 3
est_minutes: 25
---

## Theory

Events and sample spaces are the right foundation, but they're clumsy tools for actually doing quantitative work — you can't easily average an "event." What you can average is a number. A **random variable** is the bridge: it's a function that assigns a real number to every outcome in the sample space, $X: \Omega \to \mathbb{R}$. "Tomorrow's return on SPY" is a random variable. "Number of trades that fill in the next minute" is a random variable. "P&L of the book at end of day" is a random variable. Once you've mapped outcomes to numbers, you can finally do arithmetic on uncertainty — add distributions, scale them, average them, and eventually (Lesson 4 onward) measure how they move together.

**Discrete vs. continuous.** A **discrete random variable** takes on a countable set of values — number of limit orders filled, number of defaults in a credit portfolio. It's described by a **probability mass function (PMF)**, $p(x) = P(X = x)$, satisfying $p(x) \geq 0$ and $\sum_x p(x) = 1$. A **continuous random variable** takes values on a continuum — an asset return, a time-to-fill — and is described by a **probability density function (PDF)**, $f(x)$, satisfying $f(x) \geq 0$ and $\int_{-\infty}^{\infty} f(x)\,dx = 1$. Crucially, for a continuous variable, $f(x)$ is *not* itself a probability — $P(X = x) = 0$ for any single point. Probabilities come from integrating $f$ over an interval: $P(a \le X \le b) = \int_a^b f(x)\,dx$. Both cases are unified by the **cumulative distribution function (CDF)**, $F(x) = P(X \le x)$, which always exists and always runs from 0 to 1, monotonically increasing.

**Expectation.** The single most important number attached to a random variable is its **expected value** (mean), the probability-weighted average of its possible outcomes:
$$E[X] = \sum_x x \, p(x) \quad \text{(discrete)}, \qquad E[X] = \int_{-\infty}^{\infty} x f(x)\, dx \quad \text{(continuous)}.$$
Read $E[X]$ as "the long-run average value of $X$ if you could rerun the underlying experiment infinitely many times" — a statement we'll make rigorous in Lesson 10 with the Law of Large Numbers. It is *not* the most likely single outcome, and it need not even be a value $X$ can actually take — the expected number of Heads in one coin flip's indicator (0 or 1) is 0.5, a number the variable literally never equals.

**Linearity of expectation** is the single most-used property in this entire course, and it holds unconditionally — no independence required:
$$E[aX + bY + c] = aE[X] + bE[Y] + c$$
for any constants $a, b, c$ and *any* random variables $X, Y$, correlated or not. This is a shockingly strong and convenient fact. It means the expected P&L of a portfolio of ten correlated, complicated instruments is just the sum of the ten individual expected P&Ls — no need to untangle their joint distribution at all, as long as all you want is the mean. This single property is why expected-value calculations in trading (expected edge per trade, expected portfolio return) are so much more tractable than variance calculations, which we'll see in Lesson 4 do *not* enjoy this same free ride.

**Functions of random variables.** If $Y = g(X)$ for some function $g$, you can compute $E[Y]$ two ways: derive the distribution of $Y$ directly, or use the **law of the unconscious statistician (LOTUS)**:
$$E[g(X)] = \sum_x g(x)\,p(x) \quad \text{or} \quad E[g(X)] = \int g(x) f(x)\,dx,$$
without ever finding $Y$'s own distribution. This is enormously practical: computing the expected payoff of an option (a nonlinear function of the underlying's terminal price) is a direct LOTUS calculation once you know the distribution of the underlying — you don't need to separately derive "the distribution of the option payoff."

A critical warning that trips up almost everyone the first time: **in general, $E[g(X)] \neq g(E[X])$** unless $g$ is linear (affine). This is **Jensen's inequality** territory: for a convex function $g$, $E[g(X)] \ge g(E[X])$; for concave $g$, the inequality flips. This matters enormously in trading because payoffs are almost never linear. A call option's payoff, $\max(S_T - K, 0)$, is convex in $S_T$ — which is exactly why option value depends on volatility, not just on the expected underlying price. If you naively computed "expected payoff" by plugging the expected terminal price into the payoff function, you'd systematically *underprice* the option relative to its true expected payoff under uncertainty. This is arguably the single most important intuition Jensen's inequality gives a trader: convexity is worth something, and that "something" scales with the amount of uncertainty (variance) in the underlying — a preview of why option premiums are, at their core, a market's collective bet on future volatility.

**Expectation as a pricing tool.** Under risk-neutral pricing (a framework you'll meet formally later in this curriculum), the fair value of a derivative is the discounted expected payoff under a specific probability measure. Even before that formalism, though, expectation already gives you the right way to think about "fair odds" for any bet: a bet is favorable in expectation if $E[\text{payoff}] > \text{cost}$, full stop, regardless of whether any single instance of the bet wins or loses. This is the rigorous version of "the house always wins" — a casino doesn't need to win any individual hand; it only needs positive expectation repeated enough times (again, foreshadowing Lesson 10). Systematic trading strategies live and die by this same logic: an edge that's small and noisy per trade but strictly positive in expectation compounds into real, dependable profit only once you have enough repetitions for the average to converge — which is precisely why position sizing, trade frequency, and sample size are inseparable from the statistics you're learning here.

## Examples

**Example 1 — Expected value of a discrete bet.**
A market maker offers you a coin-flip bet: win \$150 on heads, lose 100 on tails, fair coin. Compute $E[\text{payoff}]$.
$E[X] = 0.5(150) + 0.5(-100) = 75 - 50 = 25$.
*Why this matters on a desk*: positive expectation (+\$25 per flip) doesn't guarantee any single flip is profitable — it tells you that repeated many times, this bet is a strict long-run winner, which is the entire basis for taking it systematically rather than judging it flip-by-flip.

**Example 2 — LOTUS for an option-like payoff.**
A digital contract pays \$1,000 if a stock (currently 100) closes above 105 at expiry, and 0 otherwise. Suppose your model says $P(S_T > 105) = 0.30$. Find the expected payoff and the fair price assuming no discounting.
$X$ = payoff, a Bernoulli-scaled variable: $E[X] = 1000 \times 0.30 + 0 \times 0.70 = 300$.
*Why this matters on a desk*: this is the literal mechanics of pricing a binary option — expectation under your probability model, full stop, before any Black-Scholes machinery is layered on top.

**Example 3 — Jensen's inequality with a convex payoff.**
A stock currently at \$100 will move to either 80 or 130 with equal probability (0.5 each) — so $E[S_T] = 0.5(80)+0.5(130) = 105$. Compare $g(E[S_T])$ to $E[g(S_T)]$ for the convex call payoff $g(x) = \max(x - 100, 0)$.
$g(E[S_T]) = g(105) = \max(105-100,0) = 5$.
$E[g(S_T)] = 0.5 \times \max(80-100,0) + 0.5\times\max(130-100,0) = 0.5(0) + 0.5(30) = 15$.
$E[g(S_T)] = 15 > g(E[S_T]) = 5$, confirming Jensen's inequality for this convex payoff.
*Why this matters on a desk*: the option is worth \$15 in expectation, three times what you'd (wrongly) get by plugging the expected stock price into the payoff — the entire gap is the value of convexity under uncertainty, which is what option buyers are actually paying for.

## Problems

**Problem 1.** A discrete random variable $X$ (daily number of momentum signals firing) has PMF $P(X=0)=0.5$, $P(X=1)=0.3$, $P(X=2)=0.15$, $P(X=3)=0.05$. Compute $E[X]$.

**Problem 2.** A trade's P&L in dollars is $X$, with $E[X] = 40$. Transaction costs are a flat 5 per trade plus 10\% of gross P&L when positive... actually, simplify: net P&L is $Y = 0.9X - 5$. Use linearity to find $E[Y]$.

**Problem 3.** A continuous random variable $X$ (an execution slippage, in basis points) has PDF $f(x) = \frac{1}{10}$ for $0 \le x \le 10$ and 0 elsewhere (uniform). Compute $E[X]$ by direct integration.

**Problem 4.** A structured note pays $g(S_T) = (S_T - 100)^2 / 100$ dollars at expiry (a convex, "variance-like" payoff), where $S_T$ is the terminal stock price. Suppose $S_T$ is equally likely to be 90, 100, or 115. Compute $E[g(S_T)]$ using LOTUS, and separately compute $g(E[S_T])$. Which is larger, and why does that make sense given convexity?

**Problem 5 (brainteaser).** You play a game: repeatedly flip a fair coin until it comes up tails, and you're paid $2^n$ dollars where $n$ is the number of heads seen before the first tail (so 1 flip = tails immediately = 1... actually define payoff as $2^n$ with $n$ = flip number of the first tails, i.e., first flip tails pays 2, second flip pays 4, etc.). This is the classic "St. Petersburg paradox." Compute $E[\text{payoff}]$ and comment on why this creates a genuine paradox for expectation-based decision-making.

**Problem 6 (finance-flavored, harder).** A strategy has a 55% chance of a \$200 gain and a 45\% chance of a loss, on any given trade, and is designed to be a fair-ish bet skewed slightly favorable: the expected value per trade is exactly \$20. Back out the size of the loss on a losing trade.

## Solutions

**Solution 1.**
$E[X] = 0(0.5) + 1(0.3) + 2(0.15) + 3(0.05) = 0 + 0.3 + 0.3 + 0.15 = 0.75$.
On an average day, expect 0.75 signals to fire.

**Solution 2.**
By linearity, $E[Y] = E[0.9X - 5] = 0.9E[X] - 5 = 0.9(40) - 5 = 36 - 5 = 31$.
No need to know anything else about $X$'s distribution — linearity handles the scaling and shift directly.

**Solution 3.**
$E[X] = \int_0^{10} x \cdot \frac{1}{10}\,dx = \frac{1}{10}\left[\frac{x^2}{2}\right]_0^{10} = \frac{1}{10}\left(\frac{100}{2}\right) = \frac{1}{10}(50) = 5$.
Matches the general rule for a uniform distribution on $[a,b]$: mean $=(a+b)/2 = (0+10)/2 = 5$.

**Solution 4.**
LOTUS: $E[g(S_T)] = \frac{1}{3}g(90) + \frac{1}{3}g(100) + \frac{1}{3}g(115)$.
$g(90) = (90-100)^2/100 = 100/100 = 1$.
$g(100) = 0$.
$g(115) = (115-100)^2/100 = 225/100 = 2.25$.
$E[g(S_T)] = \frac{1}{3}(1) + \frac{1}{3}(0) + \frac{1}{3}(2.25) = \frac{3.25}{3} \approx 1.083$.
$E[S_T] = \frac{1}{3}(90+100+115) = \frac{305}{3} \approx 101.67$.
$g(E[S_T]) = (101.67-100)^2/100 = (1.67)^2/100 \approx 2.78/100 \approx 0.0278$.
$E[g(S_T)] \approx 1.083 \gg g(E[S_T]) \approx 0.028$. This is Jensen's inequality for a convex (in fact quadratic) payoff: spreading probability mass away from the mean while keeping the mean fixed always raises the expectation of a convex function, since convex functions curve upward faster than linearly away from any point — which is exactly why a "variance swap"-like payoff is priced up by uncertainty itself, not by the expected level of the underlying.

**Solution 5.**
$P(\text{first tails on flip } n) = (1/2)^n$, payoff for that outcome is $2^n$.
$E[\text{payoff}] = \sum_{n=1}^{\infty} 2^n \cdot \left(\frac{1}{2}\right)^n = \sum_{n=1}^\infty 1 = \infty$.
The expected payoff is infinite, yet no rational person would pay more than a modest finite amount to play this game. This is the St. Petersburg paradox: it shows that raw expected monetary value can be a poor guide to real decision-making when payoffs are unbounded and low-probability, motivating the entire field of utility theory (diminishing marginal value of money) as a correction — directly relevant to why traders think in risk-adjusted terms (Sharpe ratios, Kelly sizing) rather than raw expected dollar payoff alone.

**Solution 6.**
Let $L$ = magnitude of the loss (positive number). $E[\text{P\&L}] = 0.55(200) + 0.45(-L) = 20$.
$110 - 0.45L = 20 \Rightarrow 0.45L = 90 \Rightarrow L = 200$.
So the losing trade must lose \$200 as well — a 55/45 win rate with symmetric 200 win/loss sizes gives exactly the required +20 expectation: $0.55(200) - 0.45(200) = 200(0.10) = 20$. Confirms the answer.

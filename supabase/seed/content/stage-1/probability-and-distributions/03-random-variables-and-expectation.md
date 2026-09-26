---
title: "Random Variables and Expectation"
order: 3
est_minutes: 25
---

## Theory

Events and sample spaces are the right foundation, but they're clumsy tools for actually doing quantitative work — you can't easily average an "event." What you can average is a number. This lesson builds the bridge from "events" to "numbers you can compute with," one idea at a time.

**Step 1: Turning outcomes into numbers.** Take the coin flip from Lesson 1: $\Omega = \{H, T\}$. Suppose you're paid one dollar for heads and nothing for tails. What you've just done, without naming it, is attach a number to every outcome in the sample space. That attachment — a rule assigning exactly one real number to every possible outcome — is called a **random variable**, formally written $X: \Omega \to \mathbb{R}$. "Tomorrow's return on SPY" is a random variable. "Number of trades that fill in the next minute" is a random variable. "P&L of the book at end of day" is a random variable. The entire point of this translation is that, once outcomes are numbers, you can finally do arithmetic on uncertainty — add distributions, scale them, average them, and eventually (Lesson 4 onward) measure how they move together. You cannot add two "events"; you can absolutely add two numbers.

**Step 2: Discrete random variables and the PMF.** Some random variables can only take a countable list of values — number of limit orders filled today, number of defaults in a credit portfolio this year. Call this a **discrete random variable**. To describe one fully, you need to know, for every value $x$ it could possibly take, exactly how likely that value is. This function is the **probability mass function (PMF)**, written $p(x) = P(X = x)$. It has to satisfy two sanity conditions straight out of Lesson 1's axioms: $p(x) \geq 0$ (no negative probabilities) and $\sum_x p(x) = 1$ (the probabilities of every possible value add up to certainty).

**Step 3: Continuous random variables and the PDF.** Now consider a variable that can take *any* value on a continuum — an asset return, a time-to-fill measured to the microsecond. Here's the first genuinely new, slightly uncomfortable idea in this lesson: for a continuous variable, $P(X = x) = 0$ for every single exact value $x$. That is not a typo. There are infinitely many possible values packed into any interval, so the probability of landing on one exact point is mathematically zero. This means the PMF idea from Step 2 breaks down completely for continuous variables — there's no way to "list probabilities of individual values" when every individual value has probability zero.

The fix is to describe the *density* of probability instead, using a **probability density function (PDF)**, $f(x)$. On its own, $f(x)$ is *not* a probability — it only becomes one once you integrate it over an interval: $P(a \le X \le b) = \int_a^b f(x)\,dx$. Think of $f(x)$ as measuring how "crowded" probability is near a given point, the same way population density describes how crowded an area is without directly giving you the population of one square inch. The PDF still satisfies the analogous sanity conditions: $f(x) \geq 0$ everywhere, and $\int_{-\infty}^{\infty} f(x)\,dx = 1$ (total probability, integrated over the whole real line, equals exactly 1).

**Step 4: One tool that works for both — the CDF.** Rather than juggling two separate descriptions depending on type, there's a single function that always exists and always behaves the same way: the **cumulative distribution function (CDF)**, $F(x) = P(X \le x)$. It always runs from 0 (far to the left, nothing has happened yet) up to 1 (far to the right, everything possible has happened by then), and it's always monotonically increasing — sliding the threshold rightward can never lower the cumulative probability, only hold it steady or raise it. Whenever you're unsure whether a PMF or PDF applies, the CDF is the one description that's always valid.

**Step 5: Expectation — build the number before the formula.** Go back to the coin-flip payoff from Step 1: one dollar for heads, nothing for tails, fair coin. If you played this game many, many times, what would your average payout per play converge toward? Half the time you collect the dollar, half the time you collect nothing, so your long-run average lands at fifty cents — even though fifty cents is a value the payoff can *never* actually take on any single flip. That number, the probability-weighted average of every possible outcome, is the **expected value** (or mean), written $E[X]$. Formally:
$$E[X] = \sum_x x \, p(x) \quad \text{(discrete)}, \qquad E[X] = \int_{-\infty}^{\infty} x f(x)\, dx \quad \text{(continuous)}.$$
Read $E[X]$ as "the long-run average value of $X$ if you could rerun the underlying experiment infinitely many times" — a statement we'll make fully rigorous in Lesson 10 with the Law of Large Numbers. Two things worth flagging now, both visible in the coin example above: $E[X]$ is *not* the most likely single outcome (here, neither outcome is even more likely than the other), and it need not even be a value $X$ can actually take — exactly like that unreachable fifty cents.

**Step 6: Linearity of expectation — the single most useful fact in this course.** Here's a natural question: if you know $E[X]$ and $E[Y]$ separately, can you find $E[X+Y]$ without knowing anything about how $X$ and $Y$ relate to each other — correlated, independent, anything in between? Remarkably, yes, always:
$$E[aX + bY + c] = aE[X] + bE[Y] + c$$
for any constants $a, b, c$ and *any* random variables $X, Y$. No independence required, no assumption about their joint behavior at all. This is a shockingly strong and convenient fact: it means the expected P&L of a portfolio of ten correlated, complicated instruments is just the sum of the ten individual expected P&Ls — no need to untangle their joint distribution at all, as long as all you want is the mean. This single property is why expected-value calculations in trading (expected edge per trade, expected portfolio return) are so much more tractable than variance calculations, which we'll see in Lesson 4 do *not* enjoy this same free ride.

**Step 7: Functions of random variables — LOTUS.** Suppose you don't want $E[X]$ itself, but $E[g(X)]$ for some function $g$ — for instance, $g$ could be an option's payoff function applied to a stock price $X$. The brute-force approach would be to first work out the entire distribution of the new variable $Y = g(X)$, then apply Step 5's formula to $Y$. There's a shortcut that skips that intermediate step entirely, called the **law of the unconscious statistician (LOTUS)**:
$$E[g(X)] = \sum_x g(x)\,p(x) \quad \text{or} \quad E[g(X)] = \int g(x) f(x)\,dx,$$
using $X$'s *original* PMF or PDF directly, without ever finding $Y$'s own distribution. This is enormously practical: computing the expected payoff of an option (a nonlinear function of the underlying's terminal price) is a direct LOTUS calculation once you know the distribution of the underlying — you don't need to separately derive "the distribution of the option payoff" first.

**Step 8: The trap almost everyone falls into first — Jensen's inequality.** Given Step 6's linearity, it's tempting to assume something similar holds for *any* function $g$: that $E[g(X)]$ should just equal $g(E[X])$ — plug the average value in, get the average output out. This is **false** in general, and the gap between the two is not a minor rounding issue — it can be large, and it has a predictable direction. For a convex function $g$ (one that curves upward, like $x^2$), $E[g(X)] \ge g(E[X])$; for a concave $g$ (curves downward), the inequality flips. This is **Jensen's inequality**.

![Convex call payoff curve with a chord between two possible stock prices, showing the average payoff sits above the payoff at the average price](/diagrams/stage-1/probability-and-distributions/03-jensens-inequality-convex-payoff.svg)

Example 3 below plots exactly this: a stock at 100 that moves to either 80 or 130. The chord connecting those two payoff points sits *above* the curve at the midpoint — $E[g(S)]=15$ versus $g(E[S])=5$ — because $g$ curves upward. This matters enormously in trading because payoffs are almost never linear: a call option's payoff, $\max(S_T - K, 0)$, is convex in $S_T$, which is exactly why option value depends on volatility, not just on the expected underlying price. If you naively computed "expected payoff" by plugging the expected terminal price into the payoff function, you'd systematically *underprice* the option relative to its true expected payoff under uncertainty. This is arguably the single most important intuition Jensen's inequality gives a trader: convexity is worth something, and that "something" scales with the amount of uncertainty (variance) in the underlying — a preview of why option premiums are, at their core, a market's collective bet on future volatility.

**Step 9: Expectation as the foundation of "fair odds."** Everything above builds to one very practical idea: a bet is favorable in expectation if $E[\text{payoff}] > \text{cost}$, full stop, regardless of whether any single instance of the bet wins or loses. This is the rigorous version of "the house always wins" — a casino doesn't need to win any individual hand; it only needs positive expectation repeated enough times (foreshadowing Lesson 10 again). Systematic trading strategies live and die by this same logic: an edge that's small and noisy per trade but strictly positive in expectation compounds into real, dependable profit only once you have enough repetitions for the average to converge — which is precisely why position sizing, trade frequency, and sample size are inseparable from the statistics you're learning here. Under risk-neutral pricing (a framework you'll meet formally later in this curriculum), the fair value of a derivative is exactly the discounted expected payoff under a specific probability measure — the same expectation machinery built in this lesson, applied at scale.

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

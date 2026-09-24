---
title: "The Kelly Criterion Without the Hype"
topic_tag: "trading"
---

The Kelly criterion has a reputation as the "mathematically optimal" way to size bets, and it gets passed around as if it were a secret formula for getting rich. The maths is real and genuinely useful. The hype comes from forgetting the assumptions behind it. This article covers what Kelly actually says, why it works, and why most professionals who use it bet only a fraction of what it recommends.

## The question Kelly answers

Kelly answers one specific question: **if you have an edge and you'll bet repeatedly, reinvesting your winnings, what fraction of your wealth should you bet each time to make your wealth grow as fast as possible in the long run?**

"Grow as fast as possible in the long run" means maximising the expected *logarithm* of wealth, which is the same as maximising the compound growth rate. That's a different goal from maximising expected profit. If you maximised expected profit on a positive-edge bet, you'd bet everything every time, and you'd be broke after the first loss.

## The formula for a simple bet

Take a bet that wins with probability $p$, loses with probability $q = 1 - p$, pays $b$ times your stake on a win, and costs your stake on a loss. The Kelly fraction is:

$$
f^* = p - \frac{q}{b}
$$

Hypothetical example: a coin that lands in your favour 55% of the time, paying even money ($b = 1$). Then:

$$
f^* = 0.55 - \frac{0.45}{1} = 0.10
$$

Kelly says bet 10% of your current wealth on each flip.

The expected log-growth per bet at fraction $f$ is:

$$
g(f) = p \ln(1 + bf) + q \ln(1 - f)
$$

Plugging in numbers for the 55% coin:

| Fraction bet | Growth per bet |
|---|---|
| 5% (half Kelly) | about 0.0038 |
| 10% (full Kelly) | about 0.0050 |
| 20% (double Kelly) | about −0.0001 |
| 30% | about −0.0162 |

Look at the shape. Growth rises as you bet more, peaks at Kelly, and then *falls*. At twice Kelly, your long-run growth is roughly zero despite having a real edge. Beyond that, you lose money with certainty in the long run, even though every individual bet has positive expected value.

That's the most important lesson in this whole topic: **overbetting a winning strategy can turn it into a losing one.** The cause is volatility drag. Big losses hurt compound growth more than equal-sized gains help it.

## The continuous version

For a strategy with expected excess return $\mu$ and volatility $\sigma$ (both annual), the Kelly leverage is approximately:

$$
f^* = \frac{\mu}{\sigma^2}
$$

A hypothetical strategy with 8% expected excess return and 20% volatility gives $f^* = 0.08 / 0.04 = 2$: Kelly says lever up two to one. This is where Kelly starts to look alarming. For many ordinary-looking return assumptions, it recommends leverage that most sensible people would never use. That's a clue that something in the inputs deserves suspicion.

## Why traders bet half-Kelly

In practice, almost nobody serious bets full Kelly. The common choice is half-Kelly or less. There are three reasons.

**1. You don't know your edge.** Kelly assumes you know $p$ (or $\mu$) exactly. You don't; you estimate it from noisy data, usually overestimating it because backtests flatter strategies. Suppose you *think* the coin wins 55% of the time, but it really wins 53%. The true Kelly fraction is then 6%, not 10%.

- Betting 10% on a 53% coin: growth per bet about 0.0010.
- Betting 5% on a 53% coin: growth per bet about 0.0018, almost exactly the true optimum.

The overbetting penalty is harsh and the underbetting penalty is mild. The growth curve falls off much faster to the right of the peak than to the left. When you're unsure where the peak is, stand to the left of it.

**2. Half-Kelly gives most of the growth with much less pain.** In the continuous case, betting half of Kelly gives exactly three-quarters of the maximum growth rate, with half the volatility. For the 55% coin, half-Kelly's 0.0038 is about 75% of full Kelly's 0.0050. You give up a quarter of the growth and remove half the volatility. For most people that's an easy trade.

**3. Full Kelly has brutal drawdowns.** A classic result for the idealised continuous case: at full Kelly, the probability that your wealth *ever* falls to half its current level is about 50%. At half-Kelly, it's about 12.5%. The first number is fine for a mathematician's thought experiment; it's not fine for a fund with investors, or for a person who has to sleep.

## What Kelly gets right

Stripped of hype, Kelly teaches several things that are genuinely correct and useful:

- **Bet size should scale with edge.** Double the edge, roughly double the bet. No edge, no bet.
- **Bet size should shrink with variance.** The $\sigma^2$ in the denominator means noisier strategies deserve smaller positions, and the effect is quadratic.
- **Size should be proportional to current wealth.** After losses, bet less; after gains, bet more. That's what prevents total ruin in the idealised model.
- **There's a hard ceiling on sensible size.** Past a certain point, more risk destroys long-run growth. Many traders never learn this until it happens to them.

## What Kelly gets wrong (or leaves out)

- It ignores estimation error, which in real trading is the dominant problem.
- It assumes independent bets with known, stable probabilities. Markets have fat tails, changing regimes, and correlated positions.
- It optimises only long-run growth. It doesn't care about drawdowns, your time horizon, or whether you'll be allowed to keep trading after a 60% loss.
- With many simultaneous positions, it needs a covariance matrix, and small errors in that matrix produce large errors in the recommended sizes.

A good way to use Kelly: treat it as an **upper bound**, not a target. Compute it, then deliberately bet a fraction, commonly between a quarter and a half, and cross-check against the drawdown you can actually tolerate.

## Takeaways

- Kelly maximises long-run compound growth, not expected profit. For a simple bet, $f^* = p - q/b$; for continuous returns, roughly $\mu / \sigma^2$.
- Growth peaks at Kelly and falls after it. At about twice Kelly, a winning strategy stops growing; beyond that it shrinks.
- You never know your true edge, and overbetting hurts far more than underbetting. That's the main reason to bet fractional Kelly.
- Half-Kelly keeps about 75% of the growth with half the volatility and far smaller drawdowns.
- Treat Kelly as a ceiling and a way of thinking, not as a precise instruction.

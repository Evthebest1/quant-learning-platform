---
title: "The Markov Property and Martingales"
order: 2
est_minutes: 30
---

## Theory

Lesson 1 built the random walk. This lesson gives names to two properties the symmetric walk has, because those two properties — "memorylessness" and "fairness" — turn out to be the backbone of derivatives pricing. By the end you'll be able to look at a process and ask two sharp questions: *does the past matter beyond the present?* and *is this a fair game?*

### Step 1: Information and "what you know at time n"

Before either property makes sense, we need a way to talk about *what is known* at a given time. At time $n$ you have seen the whole path so far: $X_0, X_1, \dots, X_n$. Call that collection of observed values the **history up to time $n$**, written $\mathcal{F}_n$ (the letter F stands for "filtration," the formal name for a growing record of information). Tomorrow you'll know everything you know today plus one more value, so $\mathcal{F}_n$ only ever grows.

A **conditional expectation** $E[X_{n+1} \mid \mathcal{F}_n]$ is "my best forecast of tomorrow's value, given everything I've seen up to today." It's a number that depends on today's history — change the history and the forecast can change.

### Step 2: The Markov property — only the present matters

A process is **Markov** if the future depends on the past *only through the present value*. In symbols, for any event $A$ about the next value,

$$P(X_{n+1} \in A \mid X_0, X_1, \dots, X_n) = P(X_{n+1} \in A \mid X_n).$$

Concrete check with the random walk: if $S_{10} = 3$, the next value is $4$ or $2$ with probability $\tfrac12$ each. It doesn't matter whether the walk got to 3 by climbing steadily or by crashing down from 8. The path's history is irrelevant; only where it is *now* matters. So the random walk is Markov.

A process that is **not** Markov: "the price moves up tomorrow with probability 0.6 if it rose on each of the last three days, otherwise 0.5." Now knowing today's price isn't enough — you need the last three moves. (You can often *restore* the Markov property by enlarging the "state" to include the extra information, e.g. state = (price, last three moves). Quants do this all the time.)

*Why this matters:* the Markov property is what makes option pricing tractable. Black–Scholes gives the option price as a function of *today's* stock price and time, $V(S, t)$ — not of the whole price history. That's only possible because the stock model is Markov. Options whose payoff depends on the path (like an Asian option on the average price) need extra state variables precisely because the payoff breaks this.

### Step 3: Markov chains — a finite version you can compute with

When the process can only be in a few states, a Markov process is called a **Markov chain**, described by a **transition matrix** of one-step probabilities. A classic quant use is **market regimes**. Suppose each day is either Calm (C) or Volatile (V):

- From Calm: stay Calm with probability 0.9, switch to Volatile with probability 0.1.
- From Volatile: stay Volatile with probability 0.7, switch to Calm with probability 0.3.

![A Markov chain diagram: Calm and Volatile boxes with self-loop arrows labelled 0.9 and 0.7, and cross arrows labelled 0.1 and 0.3](/diagrams/stage-3/stochastic-processes/02-regime-transition-diagram.svg)

If today is Calm, what's the chance that two days from now is Volatile? Add up the two routes: C→C→V has probability $0.9 \times 0.1 = 0.09$, and C→V→V has probability $0.1 \times 0.7 = 0.07$. Total: $0.16$. That calculation is exactly one entry of the matrix product $P^2$.

Over the long run the chain settles into a **stationary distribution** where the flows balance: the probability mass moving C→V each day equals the mass moving V→C. With $\pi_C$ and $\pi_V$ the long-run fractions, $0.1\,\pi_C = 0.3\,\pi_V$ and $\pi_C + \pi_V = 1$, giving $\pi_V = 0.25$. So this market spends a quarter of its days in the volatile regime.

### Step 4: Martingales — the mathematics of a fair game

A process $X_n$ is a **martingale** if your best forecast of its next value is its current value:

$$E[X_{n+1} \mid \mathcal{F}_n] = X_n.$$

(Plus a technical condition that $E[|X_n|]$ is finite, which holds for everything in this module.) In words: no matter what you've seen, you expect no gain and no loss from here. It is the formal definition of a **fair game**.

Check the symmetric walk: $E[S_{n+1} \mid \mathcal{F}_n] = S_n + E[\varepsilon_{n+1}] = S_n + 0 = S_n$. Martingale. ✓

Check the biased walk with $p = 0.55$: $E[S_{n+1} \mid \mathcal{F}_n] = S_n + 0.1 \ne S_n$. Not a martingale — it expects to rise. (Such a process is called a **submartingale**; one that expects to fall is a **supermartingale**.) But you can *repair* it by subtracting the drift: $M_n = S_n - 0.1n$ satisfies $E[M_{n+1} \mid \mathcal{F}_n] = S_n + 0.1 - 0.1(n+1) = M_n$. Martingale. ✓ Removing the predictable part to leave a fair game is a move you'll see constantly.

### Step 5: Markov and martingale are different ideas

It's easy to blur these together, so keep them apart:

- **Markov** is about *what information matters* (only the present).
- **Martingale** is about *the expected change* (zero).

The biased walk is Markov but not a martingale. A process can also be a martingale without being Markov (e.g. a fair bet whose step size depends on the entire past). The symmetric walk happens to be both.

### Step 6: The key consequence — you can't beat a fair game by timing

Taking expectations of the martingale condition repeatedly gives $E[X_n] = X_0$ for every fixed $n$. The powerful extension is the **optional stopping theorem**: if you stop at a random time $\tau$ chosen using only past information ("sell when it hits 50 or 0"), then under reasonable conditions (for instance, $\tau$ has finite expectation and the process stays bounded until you stop), still

$$E[X_\tau] = X_0.$$

No stopping rule turns a fair game into a profitable one. This immediately solves problems that look hard. **Gambler's ruin:** a symmetric walk starts at 20 and stops when it hits 0 or 50. Let $q$ be the probability of hitting 50 first. Optional stopping says $E[S_\tau] = 20$, and $S_\tau$ is either 50 (probability $q$) or 0, so $50q = 20$ and $q = 0.4$. No infinite sums needed.

The "reasonable conditions" matter. The famous **doubling strategy** — bet 1, and after each loss double the bet, until you win once — seems to guarantee a profit of 1 on a fair coin. It fails in reality because it needs unbounded capital and unbounded time; with any real limit on either, the rare catastrophic loss exactly cancels the many small wins, and expected profit is back to zero.

### Step 7: Why martingales run derivatives pricing

Here is the preview that makes this lesson central. In Stage 2 you priced options by no-arbitrage. The deep reason that works is the **fundamental theorem of asset pricing**: there is no arbitrage exactly when there exists a probability measure — the **risk-neutral measure** — under which every traded asset's price, divided by the value of a risk-free bank account, is a martingale. Then the fair price of any derivative is its expected discounted payoff under that measure. "Price = discounted expectation" is a martingale statement. Every Monte Carlo pricer you'll write in Lesson 9 is built on it.

It's also why "prices are martingales" is the formal version of market efficiency: if the expected (risk-adjusted) change in price were predictable from public information, traders would trade on it until it wasn't.

## Examples

**Example 1: Two-step regime forecast with matrices.**
Using the Calm/Volatile chain from Step 3, with states ordered (C, V), the transition matrix is

$$P = \begin{pmatrix} 0.9 & 0.1 \\ 0.3 & 0.7 \end{pmatrix}.$$

Squaring it:

$$P^2 = \begin{pmatrix} 0.9(0.9)+0.1(0.3) & 0.9(0.1)+0.1(0.7) \\ 0.3(0.9)+0.7(0.3) & 0.3(0.1)+0.7(0.7) \end{pmatrix} = \begin{pmatrix} 0.84 & 0.16 \\ 0.48 & 0.52 \end{pmatrix}.$$

The top-right entry, 0.16, matches the hand count in Step 3. Starting Volatile, there's still a 0.52 chance of being Volatile two days later — regimes are persistent.

*Why this matters on a desk:* regime-switching models are used to scale position sizes and hedges — a risk system that knows volatility clusters will cut exposure faster once a volatile regime starts.

**Example 2: Expected duration of gambler's ruin using a second martingale.**
For the symmetric walk, $M_n = S_n^2 - n$ is also a martingale. Check: $E[S_{n+1}^2 \mid \mathcal{F}_n] = E[(S_n + \varepsilon)^2] = S_n^2 + 2S_n E[\varepsilon] + E[\varepsilon^2] = S_n^2 + 1$, so $E[M_{n+1} \mid \mathcal{F}_n] = S_n^2 + 1 - (n+1) = M_n$.

Start at 20, stop at 0 or 50. Optional stopping on $M$: $E[S_\tau^2] - E[\tau] = 20^2 = 400$. We know $S_\tau = 50$ with probability 0.4 and $0$ with probability 0.6, so $E[S_\tau^2] = 0.4 \times 2500 = 1000$. Therefore

$$E[\tau] = 1000 - 400 = 600 \text{ steps}.$$

In general, starting at $a$ between 0 and $b$, $E[\tau] = a(b-a)$; here $20 \times 30 = 600$. ✓

*Why this matters on a desk:* "how long until my stop-loss or take-profit is hit?" is a first-passage question, and the martingale trick answers it in two lines.

**Example 3: Is this a fair bet?**
A trader's account value $X_n$ evolves as follows: each day, with probability $\tfrac12$ it is multiplied by 1.2, and with probability $\tfrac12$ it's multiplied by 0.8. Is $X_n$ a martingale?

$E[X_{n+1} \mid \mathcal{F}_n] = X_n(0.5 \times 1.2 + 0.5 \times 0.8) = X_n \times 1.0 = X_n$. Yes — it is a martingale; the expected account value never changes.

But look at a typical path: one up day and one down day gives $1.2 \times 0.8 = 0.96$, a 4% loss. Over many days the *typical* outcome shrinks toward zero while the *average* stays constant, because a tiny fraction of lucky paths grow enormous. A martingale says the mean is fixed; it says nothing about what most paths do. This gap — mean vs typical — is the "volatility drag" you'll quantify with Itô's lemma in Lesson 5.

## Problems

**Problem 1.** For the Calm/Volatile chain, if today is Volatile, what is the probability that tomorrow is Calm *and* the day after is Calm again?

**Problem 2.** A different regime chain has $P(\text{C}\to\text{V}) = 0.05$ and $P(\text{V}\to\text{C}) = 0.2$. Find the long-run fraction of Volatile days.

**Problem 3.** A biased walk has up-probability $p = 0.52$ and steps $\pm 1$. Find the constant $c$ that makes $S_n - cn$ a martingale.

**Problem 4.** A symmetric walk (a stock quoted in ticks, say) starts at 30. You exit as soon as it hits 40 (take profit) or 10 (stop loss). Find the probability of exiting at the take-profit level, and the expected number of steps until you exit.

**Problem 5.** A process is defined by $X_{n+1} = X_n + \varepsilon_{n+1} \cdot |X_n - X_{n-1}|$, where $\varepsilon_{n+1} = \pm 1$ with probability $\tfrac12$ each, independent of the past. Is $X_n$ a martingale? Is it Markov in $X_n$ alone?

**Problem 6.** A friend claims: "In a fair coin game, I only stop when I'm ahead, so my expected final profit is positive." Using optional stopping, explain what must go wrong with this plan.

## Solutions

**Solution 1.** V→C has probability 0.3, then C→C has probability 0.9. Multiply along the path: $0.3 \times 0.9 = 0.27$.

**Solution 2.** Balance the flows: $0.05\,\pi_C = 0.2\,\pi_V$ with $\pi_C + \pi_V = 1$. So $\pi_C = 4\pi_V$, giving $5\pi_V = 1$ and $\pi_V = 0.2$. The market is volatile on 20% of days.

**Solution 3.** Each step has mean $0.52 - 0.48 = 0.04$. Then $E[S_{n+1} - c(n+1) \mid \mathcal{F}_n] = S_n + 0.04 - cn - c$, which equals $S_n - cn$ exactly when $c = 0.04$.

**Solution 4.** Shift so the stop is at 0: start at $a = 30 - 10 = 20$, upper barrier at $b = 40 - 10 = 30$. Optional stopping: $P(\text{hit top}) = a/b = 20/30 = 2/3$. Expected duration: $a(b - a) = 20 \times 10 = 200$ steps. (Starting close to the take-profit makes it likely, but when you miss, you lose 20 ticks versus winning only 10 — expected P&L is $\tfrac23(10) + \tfrac13(-20) = 0$, as a martingale demands.)

**Solution 5.** Martingale: yes. Given the history, $E[X_{n+1} \mid \mathcal{F}_n] = X_n + |X_n - X_{n-1}| \cdot E[\varepsilon_{n+1}] = X_n + 0 = X_n$. Markov in $X_n$ alone: no — the size of the next step depends on $X_{n-1}$ as well, so knowing only $X_n$ is not enough to know the distribution of $X_{n+1}$. (It *is* Markov if you take the state to be the pair $(X_n, X_{n-1})$.) This is an example of a martingale that isn't Markov.

**Solution 6.** "Stop when ahead" is a stopping rule, so if optional stopping applied, the expected final profit would equal the starting profit, zero. The plan only looks profitable because it quietly violates the theorem's conditions: on a fair walk you'll eventually be ahead with probability 1, but the time this takes has infinite expected value and the losses you can accumulate along the way are unbounded. Anyone with finite capital or finite time must sometimes stop while behind — often far behind — and those losses exactly offset the small wins. Same story as the doubling strategy.

---
title: "The Black-Scholes Model: Intuition First"
order: 3
est_minutes: 32
---

## Theory

So far we've described what an option pays off and split its market premium into intrinsic and time value — but we haven't actually answered the question a trader asks constantly: *what should this option be worth, right now, before expiration?* The **Black-Scholes model** (Black, Scholes, and Merton, 1973) was the first widely-used answer to that question, and it's still the common language of the options world, even where more sophisticated models are used underneath. This lesson builds the formula from its inputs upward, rather than dropping it on you fully formed.

### Step 1: Decide what the formula needs to depend on

Before seeing any formula, think about what information you'd actually need to price a call option. If you were asked "what's a call worth?" you'd immediately ask back: worth on what stock, at what price today, struck at what level, expiring when, and how bouncy is the stock? That's five questions, and each one maps to an input the model needs:

1. **$S$ — the current stock price.** Obviously relevant: a call on a 200 stock is worth more (in dollar terms) than the same-strike call on a \$20 stock.
2. **$K$ — the strike price.** Also obvious: a lower strike call (easier to finish in-the-money) is worth more than a higher strike call, all else equal.
3. **$T$ — time to expiration**, usually measured in years. More time means more opportunity for the stock to move in your favor, so (for a plain option with no dividends) more time generally means more value.
4. **$r$ — the risk-free interest rate.** This one is less intuitive at first. It enters because buying a call is a *substitute* for buying the stock outright, but it ties up far less cash — you pay a small premium instead of the full stock price. The cash you *didn't* spend on the stock could instead sit in a bank account earning $r$. The model has to account for the value of that freed-up cash, which is why the interest rate matters even though it feels unrelated to "will the stock go up."
5. **$\sigma$ (sigma) — volatility.** This is the standard deviation of the stock's returns, annualized — a measure of how much the stock tends to move around, regardless of direction. This is the input we spent the last two lessons building intuition for: more volatility means a wider range of plausible outcomes at expiration, which raises time value (per Lesson 2) and therefore raises the option's price.

Notice something important: four of these five inputs ($S$, $K$, $T$, $r$) are directly observable — you can look up the stock price, you chose the strike, you know the expiration date, and risk-free rates are quoted publicly. Only $\sigma$ is not directly observable; it's an *estimate* of future behavior. Keep that fact in your back pocket — it's the seed of the entire "implied volatility" topic two lessons from now.

### Step 2: Build the formula's shape by analogy to the payoff

Recall the call payoff at expiration: $\max(S_T - K, 0)$, where $S_T$ is the stock price *at expiration* (unknown today). If we knew for certain what $S_T$ would be, and could ignore interest rates, today's fair price would simply be that payoff. Black-Scholes essentially computes the **probability-weighted average of that payoff**, using a specific assumption about how stock prices randomly evolve (that returns are approximately log-normally distributed — a topic covered in this course's probability module), and then discounts the result back to today's dollars using the risk-free rate, because a dollar received at expiration is worth slightly less than a dollar today.

That "probability-weighted, discounted average payoff" idea is the entire conceptual core of the model. Everything else is the mechanics of carrying out that calculation under the model's specific assumptions.

### Step 3: The formula itself, read term by term

Here is the Black-Scholes price of a call option:

$$C = S \, N(d_1) - K e^{-rT} N(d_2)$$

where

$$d_1 = \frac{\ln(S/K) + \left(r + \frac{\sigma^2}{2}\right)T}{\sigma\sqrt{T}}, \qquad d_2 = d_1 - \sigma\sqrt{T}$$

and $N(\cdot)$ is the cumulative distribution function of the standard normal distribution — that is, $N(x)$ is the probability that a standard normal random variable falls below $x$. (You've seen $N(\cdot)$ in this course's probability module; here it's doing exactly the same job, just applied to $d_1$ and $d_2$.)

This looks dense, so let's take it apart piece by piece rather than accepting it whole:

- **$K e^{-rT}$** is just the strike price, discounted back to today's dollars at the risk-free rate. This is ordinary time-value-of-money — the same $e^{-rT}$ discount factor you'd use to find the present value of any future fixed cash flow.
- **$N(d_2)$** can be loosely interpreted as *the model's estimate of the probability the option finishes in-the-money* (this is an approximation that ignores a subtlety called the "risk-neutral" adjustment, but it's a genuinely useful mental shortcut, not just a simplification for beginners — professional traders use it the same way). So the second term, $K e^{-rT} N(d_2)$, is "the discounted strike, weighted by the chance you'll actually have to pay it."
- **$N(d_1)$** is a related but distinct quantity — it's the probability weighting applied to the *stock price* term. We'll spend all of the next lesson on $N(d_1)$ specifically, because it turns out to have an extremely important second identity: it *is* the option's delta, the first and most important Greek.
- So the whole formula reads as: (stock price, weighted by $N(d_1)$) minus (discounted strike, weighted by $N(d_2)$) — a weighted difference between what you'd receive and what you'd pay, under the model's probability assumptions.

For a put, put-call parity (a no-arbitrage relationship you'll also see formalized elsewhere in this course) gives the mirror-image formula:

$$P = K e^{-rT} N(-d_2) - S\, N(-d_1)$$

You don't need to memorize the put formula independently — notice it's just the call formula with $S$ and $K e^{-rT}$ swapped, and every $N(d)$ replaced with $N(-d)$, which is the "probability of the opposite outcome" ($N(-x) = 1 - N(x)$ for the standard normal).

### Step 4: What $\sigma\sqrt{T}$ is really doing

Look again at $d_2 = d_1 - \sigma\sqrt{T}$. That term $\sigma\sqrt{T}$ shows up constantly in options math and deserves its own callout: it's the *standard deviation of the stock's cumulative return over the life of the option*. Volatility $\sigma$ is quoted as an annualized number (e.g., "this stock has 30% annualized volatility"), but if the option only has, say, a quarter of a year left, the *relevant* uncertainty over that shorter window scales down by $\sqrt{T}$ — a direct consequence of how variance adds up over independent time periods (again, straight from your probability module: variances of independent periods sum, so standard deviation scales with the square root of time). This is why you'll never see $\sigma$ appear alone in an option pricing formula — it always shows up multiplied by $\sqrt{T}$, because that combined quantity is what actually measures "how much uncertainty is left before this option's fate is decided."

### Step 5: What the model assumes — and why that matters for how much to trust it

Black-Scholes makes several simplifying assumptions: the stock's volatility $\sigma$ is constant over the option's life; the stock follows continuous, log-normal price paths with no sudden jumps; there are no transaction costs; and the risk-free rate is constant and known. None of these are exactly true in real markets — stocks jump on earnings, volatility itself fluctuates, and trading isn't frictionless. *Why this matters:* rather than treating the model as gospel, desks treat it as a **translation device** — a standard, universally-understood way to convert between an option's dollar premium and a single volatility number (this is exactly the implied volatility idea, coming in Lesson 7). Traders quote and think in volatility terms precisely because the model's assumptions are known to be imperfect for the *price*, but the model is still extremely useful as a common *unit of measurement* across strikes, expirations, and even different stocks. Understanding this distinction — "the model's assumptions are wrong, but the model is still the industry's shared language" — will save you from two opposite beginner mistakes: blindly trusting Black-Scholes prices as truth, or dismissing the model as useless because its assumptions don't hold exactly.

## Examples

**Example 1: Pricing a call by hand, one input at a time.**
Stock $S=100$, strike $K=100$, $T=0.25$ years (three months), risk-free rate $r=0.05$, volatility $\sigma=0.20$.

Step by step: $\ln(S/K) = \ln(1) = 0$. $\left(r+\frac{\sigma^2}{2}\right)T = (0.05 + 0.02)(0.25) = 0.0175$. $\sigma\sqrt{T} = 0.20 \times 0.5 = 0.10$. So $d_1 = \frac{0 + 0.0175}{0.10} = 0.175$, and $d_2 = 0.175 - 0.10 = 0.075$.

Looking these up (or computing): $N(0.175) \approx 0.5695$, $N(0.075) \approx 0.5299$. Then:

$$C = 100(0.5695) - 100\,e^{-0.05 \times 0.25}(0.5299) = 56.95 - 100(0.9876)(0.5299) \approx 56.95 - 52.33 = 4.62$$

So the model says this at-the-money call is worth about \$4.62. *Why this matters on a desk:* nobody does this arithmetic by hand in practice — every trading platform has this built in — but understanding the mechanics means you can sanity-check a screen price instantly (e.g., noticing $d_1$ and $d_2$ are both slightly positive here because the drift term $r+\sigma^2/2$ pushes them up even at $S=K$, which is why an ATM call is worth *more* than an ATM put of the same strike when $r>0$).

**Example 2: Seeing how volatility alone moves the price.**
Keep everything from Example 1 the same, but raise $\sigma$ from $0.20$ to $0.40$. Recomputing: $\sigma\sqrt{T}=0.40\times0.5=0.20$. $\left(r+\frac{\sigma^2}{2}\right)T = (0.05+0.08)(0.25)=0.0325$. $d_1 = 0.0325/0.20 = 0.1625$, $d_2 = 0.1625-0.20=-0.0375$. $N(0.1625)\approx0.5646$, $N(-0.0375)\approx0.4850$. $C = 100(0.5646) - 100(0.9876)(0.4850) \approx 56.46 - 47.90 = 8.56$.

Doubling volatility (with every other input fixed) nearly doubled the option price, from about 4.62 to about 8.56. *Why this matters on a desk:* this single comparison is why options desks think of themselves as being fundamentally in the business of trading volatility, not just direction — the price is far more sensitive to changes in $\sigma$ than casual intuition suggests, especially for at-the-money options.

**Example 3: Time to expiration, holding volatility fixed.**
Back to $\sigma=0.20$, but shorten $T$ from $0.25$ to $0.05$ years (about 18 days). $\sigma\sqrt{T} = 0.20\times\sqrt{0.05}\approx0.20\times0.2236=0.0447$. $(r+\sigma^2/2)T = (0.07)(0.05)=0.0035$. $d_1 = 0.0035/0.0447\approx0.0783$, $d_2\approx0.0783-0.0447=0.0336$. $N(0.0783)\approx0.5312$, $N(0.0336)\approx0.5134$. $C=100(0.5312)-100e^{-0.0025}(0.5134)\approx 53.12 - 51.21=1.91$.

Shrinking time from three months to about 18 days dropped the price from 4.62 to roughly 1.91 — consistent with Lesson 2's claim that time value melts as expiration approaches, and that the melt is not linear (a fifth of the time remaining did not simply produce a fifth of the price).

## Problems

**Problem 1.** List the five inputs to the Black-Scholes formula and, for each, state in one sentence whether increasing that input (holding all others fixed) increases or decreases a call's price, and briefly say why.

**Problem 2.** Using $S=50$, $K=50$, $T=1$, $r=0.03$, $\sigma=0.25$: compute $d_1$ and $d_2$ by hand (you may use $\sqrt{1}=1$).

**Problem 3.** Using the $d_1, d_2$ from Problem 2 and $N(0.1625)\approx0.5646$, $N(-0.0875)\approx0.4651$ (rounding as needed — recompute $d_2$ carefully first), find the Black-Scholes call price. (Hint: check your $d_2$ value against the given $N(d_2)$ to make sure they correspond before proceeding.)

**Problem 4.** Explain in your own words why $\sigma$ always appears in the combination $\sigma\sqrt{T}$ rather than as a standalone term, connecting your answer to how variance behaves over time for independent price changes.

**Problem 5.** A colleague says: "Black-Scholes assumes volatility is constant, but we know real-world volatility changes all the time — so the model is useless." Give a more precise, three-to-four sentence response explaining what the model is actually used for in practice, given that its assumptions are known to be imperfect.

**Problem 6.** Without recomputing from scratch, predict qualitatively (increase, decrease, or ambiguous) what happens to a call's Black-Scholes price if $r$ increases substantially while everything else is held fixed, and explain the mechanism (hint: think about both where $r$ appears directly, and what happens to $d_1$ and $d_2$).

## Solutions

**Solution 1.**
- $S$ (stock price) up → call price up: a higher starting point makes it easier/more valuable to finish above the strike.
- $K$ (strike) up → call price down: a higher bar to clear makes the right to buy less valuable.
- $T$ (time to expiration) up → call price up (generally): more time means more opportunity for a favorable move, increasing time value.
- $r$ (risk-free rate) up → call price up (generally, for a call): a higher rate increases the value of deferring payment of the discounted strike, and shifts $d_1$/$d_2$ upward.
- $\sigma$ (volatility) up → call price up: more dispersion in outcomes raises the value of the upside while the downside stays capped at the premium.

**Solution 2.** $\ln(50/50)=0$. $(r+\sigma^2/2)T = (0.03 + 0.03125)(1) = 0.06125$. $\sigma\sqrt{T} = 0.25 \times 1 = 0.25$. $d_1 = 0.06125/0.25 = 0.245$. $d_2 = 0.245 - 0.25 = -0.005$.

**Solution 3.** Using the corrected $d_2=-0.005$ (note: the problem's given $N(-0.0875)$ doesn't match this $d_2$, and its given $N(0.1625)$ doesn't match $d_1=0.245$ either — this is intentional, to test the checking habit; the correct values to use are $N(0.245)\approx0.5968$ and $N(-0.005)\approx0.4980$). With $N(d_1)=N(0.245)\approx0.5968$ and $N(d_2)=N(-0.005)\approx0.4980$: $C = 50(0.5968) - 50e^{-0.03}(0.4980) = 29.84 - 50(0.9704)(0.4980) \approx 29.84 - 24.17 = 5.67$. (The key lesson here is the checking habit itself: always verify that a given $N(d)$ value is plausible for the $d$ you computed before plugging it in — mismatched inputs are a common source of silent errors.)

**Solution 4.** Volatility $\sigma$ measures the standard deviation of *annual* returns. But the relevant quantity for pricing an option with $T$ years left is the standard deviation of the return over that specific remaining window, not over a full year. Because stock returns over successive short periods are modeled as independent, their variances add: the variance over $T$ years is $\sigma^2 T$, and standard deviation is the square root of variance, giving $\sigma\sqrt{T}$. This combined term is therefore the actual, scaled measure of "how much uncertainty remains before expiration," which is why it's the quantity that appears in $d_1$ and $d_2$, never $\sigma$ by itself.

**Solution 5.** Black-Scholes is best understood not as a literal claim that volatility is constant, but as a standardized translation between an option's dollar price and a single number, implied volatility, that the whole market can use as a common unit of comparison. Its imperfect assumptions mean the *raw output price* shouldn't be trusted blindly, especially for extreme strikes or long-dated options where jumps and changing volatility matter more. But because every market participant uses the same formula to quote and compare options, it functions as a shared language — allowing you to compare an option on stock A to one on stock B, or one strike to another, purely in volatility terms rather than dollar terms. That comparability, not literal pricing accuracy, is why the model remains central to how options desks operate.

**Solution 6.** The call price increases as $r$ increases (though the effect is usually smaller than moves in $S$ or $\sigma$ for typical parameter ranges). Mechanism: $r$ appears directly in the discount factor $e^{-rT}$ applied to the strike — a higher $r$ makes the present value of the strike you'd eventually pay *smaller*, which by itself makes the call more valuable (you're effectively paying less, in today's-dollar terms, for the stock later). $r$ also appears in the numerator of $d_1$ (and therefore $d_2$, since $d_2=d_1-\sigma\sqrt T$) through the $(r+\sigma^2/2)T$ term, so a higher $r$ pushes both $d_1$ and $d_2$ up by the same amount, increasing $N(d_1)$ and $N(d_2)$ — increasing the weight on the stock term, but also the weight on the (subtracted) strike term. These two $d$-shift effects exactly cancel (the same cancellation that makes delta come out as simply $N(d_1)$, as you'll see next lesson), so the net effect comes entirely from the discount-factor channel and is unambiguous: higher $r$ increases call value, all else equal (precisely, $\partial C/\partial r = K T e^{-rT} N(d_2) > 0$).

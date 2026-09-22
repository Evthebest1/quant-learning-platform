---
title: "Conditional Probability and Bayes' Theorem"
order: 2
est_minutes: 30
---

## Theory

If Lesson 1 gave you the grammar of probability, conditional probability is the first genuinely useful sentence you get to build with it. Nearly every interesting question on a trading desk is conditional: what's the probability of a rally *given* the Fed just cut? What's the probability this signal is real *given* it fired? What's the probability of a drawdown *given* realized vol has already jumped? Unconditional probabilities are rare in practice — you almost always know *something* before you ask your question, and conditioning is how you fold that information in correctly.

**Definition.** For events $A$ and $B$ with $P(B) > 0$, the conditional probability of $A$ given $B$ is
$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}.$$
Read it as: restrict your entire universe to the world where $B$ happened, then ask what fraction of *that* restricted world also has $A$. You're not changing the underlying reality — you're changing what you're allowed to assume when you compute the fraction.

Rearranging gives the **multiplication rule**: $P(A \cap B) = P(A\mid B)P(B) = P(B \mid A)P(A)$. This is the workhorse for building up joint probabilities from a sequence of conditional steps — exactly how you'd compute the probability of a specific multi-leg options structure finishing in a particular configuration, one conditional step at a time.

**Independence**, which we'll use constantly going forward, is a special case: $A$ and $B$ are independent if and only if $P(A \mid B) = P(A)$ — knowing $B$ happened tells you nothing about $A$. Equivalently, $P(A \cap B) = P(A)P(B)$. Independence is a strong assumption and traders violate it constantly by assuming it where it doesn't hold — asset returns during a systemic event are the textbook counterexample, correlations that are near-zero in calm markets shoot toward 1 in a crisis.

**Bayes' theorem** is nothing more than the multiplication rule solved for the "reverse" conditional:
$$P(A \mid B) = \frac{P(B \mid A) P(A)}{P(B)}.$$
Its power is entirely about direction of inference. Often you know $P(B \mid A)$ — the probability of some observable evidence given a hypothesis — but what you actually want is $P(A \mid B)$: the probability of the hypothesis given the evidence you just observed. Bayes flips the conditional for you.

In practice you'll almost always expand the denominator using the **law of total probability**. If $A_1, \ldots, A_n$ partition the sample space (mutually exclusive, exhaustive), then for any event $B$:
$$P(B) = \sum_{i=1}^n P(B \mid A_i) P(A_i).$$
Combining this with Bayes' theorem gives the full working formula you'll use over and over:
$$P(A_i \mid B) = \frac{P(B \mid A_i)P(A_i)}{\sum_{j} P(B \mid A_j) P(A_j)}.$$

**The desk vocabulary.** In applied Bayesian reasoning, $P(A)$ — your belief before seeing evidence — is the **prior**. $P(B \mid A)$ is the **likelihood** of the evidence under each hypothesis. $P(A \mid B)$ — your updated belief — is the **posterior**. This is precisely the loop a discretionary or systematic trader runs constantly: you hold a prior view on a regime (say, "the market is in a low-vol, mean-reverting regime" vs. "we've shifted to a trending, high-vol regime"), new data arrives (a signal fires, a macro print surprises, realized vol jumps), and you update your regime belief using the likelihood of that data under each regime hypothesis. A systematic regime-detection model is, under the hood, running Bayes' theorem every bar.

**Why intuition fails here, and why that's expensive.** The single most common real-world Bayesian error is **base rate neglect**: ignoring $P(A)$, the prior, and overweighting $P(B \mid A)$, the likelihood. This is exactly the classic screening-test paradox, and it maps directly onto trading signal evaluation. Suppose a signal correctly fires 90% of the time when a genuine regime shift is underway ($P(B\mid A) = 0.9$, a great "hit rate"), but the base rate of a true regime shift on any given day is low, say 2% ($P(A) = 0.02$), and the signal also has a false-positive rate of 8% when nothing is actually happening ($P(B \mid A^c) = 0.08$). Naively, a 90% hit rate sounds like a strong signal. But run the numbers through Bayes and you'll find the posterior probability that a fired signal reflects a genuine regime shift is far lower than 90% — because false positives, applied to the much larger population of "nothing happening" days, generate a large absolute number of false alarms. This is *the* reason backtested signals with impressive-sounding hit rates disappoint in live trading: the base rate of the thing you're trying to detect matters as much as the signal's accuracy, and it's the term everyone forgets to multiply in.

**Bayesian updating over time** is also the conceptual backbone of how quants think about parameter estimation itself. Rather than treating a volatility estimate or a Sharpe ratio as a fixed unknown number to be estimated once, a Bayesian approach treats it as a distribution of belief that gets sharpened as more data arrives — new daily returns update your posterior on "true" volatility the same way new evidence updates a posterior on any hypothesis. This connects directly to why more trading history (more data) shrinks your uncertainty about a strategy's true edge, and why a strategy with 20 trades and a spectacular Sharpe ratio deserves a much wider, more skeptical posterior than the raw number suggests — a theme we'll return to explicitly in Lesson 10 on the Law of Large Numbers.

Master this lesson and you have the actual engine behind "updating your view" — not as a vague phrase, but as an exact arithmetic operation you can perform every time new information hits your screen.

## Examples

**Example 1 — Basic conditional probability with a deck of cards.**
A card is drawn from a standard 52-card deck. Given that the card is a face card (J, Q, K), what's the probability it's a King?
There are 12 face cards, 4 of which are Kings. $P(\text{King} \mid \text{face card}) = 4/12 = 1/3$.
*Why this matters on a desk*: this is the simplest possible illustration of restricting your sample space — the same move you make when you condition a return distribution on "only look at days after an FOMC announcement."

**Example 2 — Signal reliability with Bayes (the base-rate trap).**
A quant signal fires ahead of genuine "breakout" days 85% of the time ($P(\text{fire}\mid\text{breakout}) = 0.85$) and also fires on 10% of ordinary, non-breakout days ($P(\text{fire}\mid\text{no breakout}) = 0.10$). Historically, only 5% of days are true breakout days ($P(\text{breakout}) = 0.05$). Given the signal fired today, what's the probability it's really a breakout day?

Law of total probability: $P(\text{fire}) = 0.85(0.05) + 0.10(0.95) = 0.0425 + 0.095 = 0.1375$.
Bayes: $P(\text{breakout}\mid\text{fire}) = \dfrac{0.85 \times 0.05}{0.1375} = \dfrac{0.0425}{0.1375} \approx 0.309$.
*Why this matters on a desk*: despite an 85% hit rate, a fired signal is a genuine breakout only ~31% of the time — because breakouts are rare and false positives, though individually unlikely, apply to a much larger pool of ordinary days. This single calculation is why "the signal works most of the time" is not the same question as "should I trust it when it fires."

**Example 3 — Sequential updating across two pieces of evidence.**
Continuing Example 2: suppose after the signal fires, you also observe that volume is unusually elevated, which happens 70% of the time on true breakout days and 20% of the time on false-positive fire days (treat this as conditionally independent evidence given the fire). Update your posterior.

Using the fire-day posterior (0.309) as the new prior for breakout vs. not-breakout *among fired days*: prior odds $= 0.309 : 0.691$.
Likelihood ratio for elevated volume $= 0.70/0.20 = 3.5$.
Posterior odds $= 0.309 \times 3.5 : 0.691 \times 1 = 1.0815 : 0.691$.
Posterior probability $= \dfrac{1.0815}{1.0815+0.691} \approx 0.610$.
*Why this matters on a desk*: this is exactly how you combine multiple confirming signals — updating sequentially with odds and likelihood ratios rather than re-deriving the full formula each time is the practical technique quants actually use to stack evidence.

## Problems

**Problem 1.** In a basket of 200 trades, 120 were long and 80 were short. Of the long trades, 90 were profitable; of the short trades, 30 were profitable. Given a randomly selected trade was profitable, what's the probability it was a long trade?

**Problem 2.** Two events $A$ and $B$ satisfy $P(A) = 0.4$, $P(B) = 0.5$, and $P(A \mid B) = 0.4$. Are $A$ and $B$ independent? Justify using the definition.

**Problem 3.** A hedge fund's risk model flags "elevated crash risk" on 20% of days. Historically, true 5%+ single-day drawdowns occur on 2% of all days, and the model correctly flags 75% of the days that precede such a drawdown. What is the probability of a genuine 5%+ drawdown the next day, given the model has flagged elevated risk?

**Problem 4.** A quant runs three uncorrelated strategies, A, B, and C, which are profitable in a given month with probabilities 0.6, 0.5, and 0.55, respectively, independently of each other. What is the probability that at least one of the three is profitable in a given month?

**Problem 5 (brainteaser).** You're told a trader has two children (order-of-birth not specified), and at least one of them is a girl born on a Tuesday. Assuming independent 50/50 sex and uniform day-of-week of birth, what is the probability both children are girls? (This is a classic probability puzzle that regularly appears in quant interviews — set up the sample space carefully.)

**Problem 6 (finance-flavored, harder).** A prop desk has two possible internal "regimes" it can be in: Trending (30% of days) and Mean-Reverting (70% of days), and it cannot directly observe which regime is active. In the Trending regime, a simple momentum strategy is profitable on 65% of days; in the Mean-Reverting regime, it's profitable on 35% of days. On a day the strategy is profitable, what's the posterior probability the desk was in the Trending regime? If the strategy is *unprofitable* instead, what's the posterior probability of Trending?

## Solutions

**Solution 1.**
Total profitable trades: $90 + 30 = 120$. Of these, 90 were long.
$P(\text{long} \mid \text{profitable}) = 90/120 = 0.75$.
(Sanity check via Bayes: $P(\text{long}) = 120/200 = 0.6$, $P(\text{profitable}\mid\text{long}) = 90/120 = 0.75$, $P(\text{profitable}) = 120/200 = 0.6$. Bayes gives $P(\text{long}\mid\text{profitable}) = (0.75 \times 0.6)/0.6 = 0.75$. Matches.)

**Solution 2.**
Independence requires $P(A \mid B) = P(A)$. Here $P(A\mid B) = 0.4$ and $P(A) = 0.4$ — they're equal, so yes, $A$ and $B$ are independent under this definition. (Double-check via the product form: $P(A \cap B) = P(A\mid B)P(B) = 0.4 \times 0.5 = 0.2$, and $P(A)P(B) = 0.4 \times 0.5 = 0.2$ — matches, confirming independence.)

**Solution 3.**
Let $D$ = "drawdown next day," $F$ = "flagged." Given: $P(D) = 0.02$, $P(F \mid D) = 0.75$, $P(F) = 0.20$ (total flag rate across all days).
Bayes: $P(D \mid F) = \dfrac{P(F\mid D) P(D)}{P(F)} = \dfrac{0.75 \times 0.02}{0.20} = \dfrac{0.015}{0.20} = 0.075$.
So even conditional on a flag, the probability of a genuine crash the next day is only 7.5% — still low in absolute terms, but 3.75x higher than the unconditional 2% base rate. The value of the flag is in that multiplicative lift, not in making the event "likely."

**Solution 4.**
Independent strategies, so it's easiest via the complement: $P(\text{none profitable}) = (1-0.6)(1-0.5)(1-0.55) = 0.4 \times 0.5 \times 0.45 = 0.09$.
$P(\text{at least one profitable}) = 1 - 0.09 = 0.91$.

**Solution 5.**
Sample space of two children by (sex, day-of-week) has $2 \times 7 = 14$ equally likely values per child, so $14 \times 14 = 196$ equally likely ordered pairs for (child 1, child 2).
Count outcomes with **at least one** girl born on Tuesday: it's easier to count the complement within the "at least one girl-Tuesday" conditioning event directly. Let $G_T$ = "girl born on Tuesday" (1 specific combination out of 14 per child). Number of pairs where child 1 is $G_T$: $14$ (child 2 can be anything). Same for child 2 being $G_T$: $14$. Overlap (both are $G_T$): $1$. By inclusion-exclusion, pairs with at least one $G_T$: $14 + 14 - 1 = 27$.
Among these 27, count pairs where **both children are girls**: this requires each child to be a girl (any day), with at least one specifically a Tuesday-girl. Girl combinations per child: 7 (one per day). Pairs where both are girls: $7 \times 7 = 49$. Among those, pairs with at least one Tuesday-girl: $49 - (6\times 6) = 49 - 36 = 13$ (subtracting the case where neither girl is born on Tuesday, $6\times 6$ since each has 6 non-Tuesday days).
So $P(\text{both girls} \mid \text{at least one girl born Tuesday}) = 13/27 \approx 0.481$.
This counterintuitive result (much closer to 1/2 than the "no day info" version of this puzzle, which gives 1/3) is the classic lesson: seemingly irrelevant extra information (the day of the week) changes the conditioning set enough to shift the answer meaningfully. Precision in defining exactly what you're conditioning on is not pedantry — it changes the number.

**Solution 6.**
Let $T$ = Trending ($P(T)=0.3$), $R$ = Mean-Reverting ($P(R)=0.7$), $W$ = strategy profitable.
$P(W \mid T) = 0.65$, $P(W \mid R) = 0.35$.
$P(W) = 0.65(0.3) + 0.35(0.7) = 0.195 + 0.245 = 0.44$.
$P(T \mid W) = \dfrac{0.65 \times 0.3}{0.44} = \dfrac{0.195}{0.44} \approx 0.443$.

For unprofitable ($W^c$): $P(W^c\mid T) = 0.35$, $P(W^c \mid R) = 0.65$.
$P(W^c) = 1 - 0.44 = 0.56$.
$P(T \mid W^c) = \dfrac{0.35 \times 0.3}{0.56} = \dfrac{0.105}{0.56} \approx 0.188$.
So a profitable day shifts belief in Trending up from the 30% prior to ~44.3%, while an unprofitable day shifts it down to ~18.8% — exactly the Bayesian regime-updating loop described in the theory section, done with real numbers.

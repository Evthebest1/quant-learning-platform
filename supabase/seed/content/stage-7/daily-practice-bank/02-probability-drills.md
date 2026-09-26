---
title: "Probability Drills"
order: 2
est_minutes: 25
---

## Theory

Probability questions are the backbone of quant interviews, and most of them yield to five techniques. This drill set reviews each one briefly (the full treatment is in Probability & Distributions) and then gives you problems to solve quickly. Aim for an exact fraction, then a decimal.

### Step 1: Count equally likely outcomes

If every outcome in the **sample space** (the set of all possible outcomes) is equally likely, then

$$P(A) = \frac{\text{number of outcomes in } A}{\text{total number of outcomes}}.$$

Two dice have $6 \times 6 = 36$ equally likely ordered outcomes. The sum is 7 in 6 of them, so $P(\text{sum} = 7) = 6/36 = 1/6$. Always count *ordered* outcomes unless you're sure the unordered ones are equally likely — (1, 2) and (2, 1) are different outcomes.

For choosing groups, use **combinations**: $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ is the number of ways to choose $k$ items from $n$ without regard to order. $\binom{5}{2} = 10$.

### Step 2: Use the complement for "at least one"

"At least one" questions are usually easier from the other side:

$$P(\text{at least one}) = 1 - P(\text{none}).$$

The chance of at least one head in 5 coin flips is $1 - (1/2)^5 = 31/32$. Any time you see "at least", try this first.

### Step 3: Multiply along a sequence (conditional probability)

For draws without replacement, multiply the probability at each step, updating what's left:

$$P(A \text{ and } B) = P(A) \times P(B \mid A)$$

where $P(B \mid A)$ is the probability of $B$ **given** that $A$ happened. Drawing two aces from a deck: $\frac{4}{52} \times \frac{3}{51} = \frac{1}{221}$.

### Step 4: Bayes' rule for "given the evidence"

When a question gives you the probability of evidence given a cause, and asks for the probability of the cause given the evidence, use **Bayes' rule**:

$$P(A \mid E) = \frac{P(E \mid A) P(A)}{P(E \mid A) P(A) + P(E \mid \text{not } A) P(\text{not } A)}.$$

The fastest way in your head: imagine 1,000 cases, count how many land in each box, and divide.

### Step 5: Look for symmetry

Many problems have an answer that follows from symmetry with no calculation. If two outcomes are mirror images, they have equal probability. For example, the chance the second card of a shuffled deck is red is exactly $1/2$ — nothing about position two favours any colour. When a question looks messy, ask: "Is there a swap that maps the event I want onto an equally likely one?"

### Step 6: Don't confuse independent with mutually exclusive

Two events are **independent** if knowing one happened doesn't change the probability of the other: $P(A \text{ and } B) = P(A)P(B)$. Two events are **mutually exclusive** if they can't both happen: $P(A \text{ and } B) = 0$, and then $P(A \text{ or } B) = P(A) + P(B)$. These are almost opposites — mutually exclusive events with positive probabilities are always *dependent*, because learning one happened tells you the other didn't. For "or" with overlapping events, subtract the overlap: $P(A \text{ or } B) = P(A) + P(B) - P(A \text{ and } B)$. For one card: $P(\text{heart or king}) = 13/52 + 4/52 - 1/52 = 16/52 = 4/13$.

### Step 7: Check your answer

Quick checks catch most errors: is it between 0 and 1? Does it match an extreme case (what if there were only one card, or two dice)? Is it close to a rough estimate? In interviews, saying your check out loud also shows good habits.

## Examples

### Example 1: Complement with shared birth months

Five people; each birth month is equally likely and independent. What is the probability that at least two share a birth month?

Complement: all five months different. Ordered ways: $12 \times 11 \times 10 \times 9 \times 8 = 95040$ out of $12^5 = 248832$. So $P(\text{all different}) = 95040 / 248832 = 55/144 \approx 0.382$, and $P(\text{some shared}) = 89/144 \approx 0.618$. More likely than not, with only five people.

### Example 2: Sequence without replacement

An urn has 3 red and 2 blue balls. Draw two without replacement. $P(\text{both red}) = \frac{3}{5} \times \frac{2}{4} = \frac{3}{10}$. And $P(\text{second is red}) = \frac{3}{5}$ by symmetry (Step 5): the second ball is equally likely to be any of the five.

### Example 3: Symmetry with cards

Draw two cards. What is $P(\text{first card has higher rank than the second})$? The two cards have the same rank with probability $3/51 = 1/17$. Otherwise, by symmetry, "first higher" and "second higher" are equally likely. So the answer is $\frac{1}{2}\left(1 - \frac{1}{17}\right) = \frac{8}{17} \approx 0.471$.

## Problems

**Problem 1.** Roll two fair dice. What is the probability that their sum is a prime number?

**Problem 2.** Draw two cards from a standard 52-card deck. What is the probability they are the same suit?

**Problem 3.** Roll a fair die four times. What is the probability of at least one 6?

**Problem 4.** Of all trading ideas you test, 5% have a real edge. Your backtest procedure flags a real edge as "promising" 80% of the time, and flags a no-edge idea as "promising" 10% of the time. An idea is flagged. What is the probability it has a real edge?

**Problem 5.** Two cards are dealt from a standard deck. You're told at least one of them is an ace. What is the probability that both are aces?

**Problem 6.** A committee of 3 is chosen at random from 5 men and 4 women. What is the probability that it has exactly 2 women?

## Solutions

**Solution 1.** The possible prime sums are 2, 3, 5, 7 and 11. Their counts among the 36 ordered outcomes: 1, 2, 4, 6 and 2, total 15. Probability $15/36 = 5/12 \approx 0.417$.

![Six-by-six grid of dice sums with the 15 prime-sum cells highlighted, forming diagonal bands](/diagrams/stage-7/daily-practice-bank/02-dice-prime-sums.svg)

**Solution 2.** The first card can be anything. Of the 51 remaining cards, 12 match its suit. Probability $12/51 = 4/17 \approx 0.235$.

**Solution 3.** Complement: no 6 in four rolls has probability $(5/6)^4 = 625/1296$. So $P(\text{at least one 6}) = 1 - 625/1296 = 671/1296 \approx 0.518$.

**Solution 4.** Imagine 1,000 ideas and follow them through the tree.

![Tree splitting 1,000 ideas into 50 real and 950 no-edge, then into 40 flagged real and 95 flagged no-edge](/diagrams/stage-7/daily-practice-bank/02-bayes-flagged-ideas.svg)

Flagged real: $50 \times 0.8 = 40$. Flagged no-edge: $950 \times 0.1 = 95$. So $P(\text{real} \mid \text{flagged}) = 40 / (40 + 95) = 40/135 = 8/27 \approx 0.296$. Even after a "promising" backtest, most flagged ideas are false positives — which is why out-of-sample testing matters (see Backtesting & Strategy Evaluation).

**Solution 5.** Count unordered two-card hands. Total: $\binom{52}{2} = 1326$. Hands with no ace: $\binom{48}{2} = 1128$, so hands with at least one ace: $1326 - 1128 = 198$. Hands with two aces: $\binom{4}{2} = 6$. Probability $6/198 = 1/33 \approx 0.030$. Compare with the unconditional $6/1326 = 1/221$: the information raises the chance, but "at least one" still leaves many hands with exactly one ace.

**Solution 6.** Total committees: $\binom{9}{3} = 84$. Exactly 2 women and 1 man: $\binom{4}{2} \times \binom{5}{1} = 6 \times 5 = 30$. Probability $30/84 = 5/14 \approx 0.357$.

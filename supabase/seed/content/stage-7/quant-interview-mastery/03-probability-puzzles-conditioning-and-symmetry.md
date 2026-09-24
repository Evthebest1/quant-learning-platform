---
title: "Probability Puzzles: Conditioning and Symmetry"
order: 3
est_minutes: 35
---

## Theory

Probability puzzles are the backbone of quant interviews. Most of them are short to state and short to solve, but only if you choose the right tool. Two tools solve a surprising share: **conditioning** (working out exactly what information you have and updating on it) and **symmetry** (spotting that several outcomes must be equally likely without computing anything). This lesson turns both into a repeatable method. It builds directly on Conditional Probability and Bayes' Theorem from Stage 1.

### Step 1: Always write down the sample space first

The **sample space** is the list of all possible outcomes of the experiment. Most interview mistakes are sample-space mistakes: the candidate solves a slightly different problem from the one asked.

Simple number: roll two fair dice. The sample space has $6 \times 6 = 36$ equally likely ordered pairs $(a, b)$. Not 21 unordered pairs: those are not equally likely, because $(1, 2)$ can happen two ways and $(1, 1)$ only one way. When outcomes are equally likely, probability is just counting: favourable outcomes divided by total outcomes.

Habit: say out loud "the outcomes are ordered pairs, 36 equally likely" before computing anything.

### Step 2: Conditioning means shrinking the sample space

The **conditional probability** of $A$ given $B$ is

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}.$$

Intuition: once you learn $B$ happened, every outcome outside $B$ is gone. You keep only the outcomes in $B$, and ask what fraction of those are also in $A$.

Number first. Two dice; you're told the sum is 10. What's the probability both dice show 5? Outcomes with sum 10: $(4,6), (5,5), (6,4)$. Three equally likely outcomes, one favourable: $1/3$.

### Step 3: Be precise about what you were told

The most famous trap in interviews is that "at least one has property X" and "this specific one has property X" are different pieces of information, and they give different answers.

Two dice. "At least one die shows a 6." Outcomes in that event: $36 - 25 = 11$. Only $(6,6)$ has both sixes, so $P = 1/11$. Now "the first die shows a 6." Outcomes: 6, of which one is $(6,6)$, so $P = 1/6$. Same dice, different information, different answer.

Why? "At least one" is weaker information: it rules out fewer outcomes. The general rule: before conditioning, ask "how exactly would I have learned this?" If a friend looks at both dice and reports "there's at least one six", condition on the event "at least one six". If you see one specific die, condition on that die.

### Step 4: Bayes' rule in odds form, the fastest version

Many puzzles ask you to update a belief after seeing evidence. **Bayes' rule** says

$$P(H \mid E) = \frac{P(E \mid H)\,P(H)}{P(E)}.$$

In an interview the **odds form** is faster. The **odds** of $H$ are $P(H) / P(\text{not } H)$. The **likelihood ratio** of evidence $E$ is $P(E \mid H) / P(E \mid \text{not } H)$. Then:

$$\text{posterior odds} = \text{prior odds} \times \text{likelihood ratio}.$$

Number first. A coin is either fair or two-headed, 50/50. You flip it once and see heads. Prior odds: 1 to 1. Likelihood ratio: $P(\text{heads} \mid \text{two-headed}) / P(\text{heads} \mid \text{fair}) = 1 / 0.5 = 2$. Posterior odds: 2 to 1, so $P(\text{two-headed}) = 2/3$. Another heads doubles the odds again: 4 to 1, probability $4/5$. You can do this with no fractions at all.

### Step 5: Symmetry, the argument that skips the computation

**Symmetry** means relabelling the objects in a problem does not change its probability structure, so outcomes that differ only by labels must have equal probability.

Number first. A shuffled deck: what's the probability that the 30th card is the ace of spades? You could condition on the first 29 cards, but symmetry says the ace of spades is equally likely to be in any of the 52 positions. Answer: $1/52$.

The pattern: **before any information is revealed, every position is the same as every other position.** So:

- The probability that the last ball drawn from an urn is red equals the probability that the first ball is red.
- With $n$ people in a random order, each is equally likely to be first, so each has probability $1/n$.
- Among $k$ distinct continuous random values drawn independently from the same distribution, each is equally likely to be the largest: $1/k$.

### Step 6: Symmetry after partial information

Symmetry still works after you condition, as long as the remaining unknowns are still interchangeable.

Urn with 5 red and 5 blue balls, drawn without replacement. You've seen that the first two were red. What's the probability the 7th ball is blue? The 8 unseen balls (3 red, 5 blue) are in a random order, and position 7 is just one of those 8 slots. So $P = 5/8$. No need to track draws 3 to 6.

### Step 7: The complement, and "at least one"

For any "at least one" question, compute the complement: $P(\text{at least one}) = 1 - P(\text{none})$. "At least one six in four rolls": $1 - (5/6)^4 \approx 1 - 0.482 = 0.518$. Direct counting would require inclusion-exclusion; the complement takes one line.

### Step 8: Sanity checks you should say out loud

Before announcing an answer:

- **Range.** Is it between 0 and 1?
- **Extreme cases.** If a parameter goes to 0 or infinity, does your formula behave sensibly?
- **Symmetry.** If two players are in symmetric positions, do they get the same probability?
- **Quick simulation mindset.** Imagine running it 100 times. Does your answer feel right?

In this course every answer below was also checked by exact enumeration or Monte Carlo simulation (Stage 1's Simulation and Monte Carlo Basics). In an interview you can't run code, but you can say "if I had a laptop I'd verify by simulating", which signals good habits.

## Examples

### Example 1: Two cards and an ace

Question: "I draw two cards from a standard deck. (a) Given at least one is an ace, what's the probability both are aces? (b) Given one of them is the ace of spades, what's the probability both are aces?"

**Model thought process.** "Sample space: $\binom{52}{2} = 1326$ unordered pairs, all equally likely.

(a) Pairs with at least one ace: complement of no aces, $1326 - \binom{48}{2} = 1326 - 1128 = 198$. Pairs with two aces: $\binom{4}{2} = 6$. So $6/198 = 1/33$.

(b) Pairs containing the ace of spades: the other card is any of 51, so 51 pairs. Of those, 3 have another ace. So $3/51 = 1/17$."

Then the comment interviewers want: "(b) is almost double (a) because naming a specific ace is stronger information than 'at least one ace', exactly the Step 3 trap."

### Example 2: The last ball

Question: "An urn has 4 red and 6 blue balls. You draw all of them one at a time without replacement. What's the probability the last ball is red?"

**Model thought process.** "By symmetry, the last position is like any other position, including the first. The first ball is red with probability $4/10$. So the last ball is red with probability $0.4$." Offer the check: "With 1 red and 1 blue it would be 1/2, which the formula gives."

### Example 3: Backtests and base rates

Question: "1% of the strategies a researcher tries have real edge. A backtest correctly passes 90% of real strategies but also passes 5% of pure-noise strategies. A strategy passed. What's the probability it has real edge?"

**Model thought process.** "Odds form. Prior odds of real edge: 1 to 99. Likelihood ratio of passing: $0.90 / 0.05 = 18$. Posterior odds: 18 to 99, so the probability is $18 / 117 \approx 0.154$." So only about 15% of passing strategies are real. This is the base-rate problem behind Stage 4's Overfitting and Multiple Testing, and interviewers for research roles love it because it tests whether you understand why most backtests lie.

## Problems

**Problem 1.** Two fair dice are rolled. You are told at least one shows an even number. What's the probability both are even?

**Problem 2.** A bag has 3 fair coins and 1 two-headed coin. You pick a coin at random and flip it 3 times: all heads. (a) What's the probability you picked the two-headed coin? (b) What's the probability the next flip is heads?

**Problem 3.** Ten cards (6 red, 4 black) are shuffled and dealt face down in a row. (a) What's the probability the 7th card is black? (b) You turn over the first two cards and both are red. Now what's the probability the 7th card is black?

**Problem 4.** Five people, including Alice and Bob, stand in a random line. What's the probability that Alice is somewhere ahead of Bob **and** they are not next to each other?

**Problem 5.** A signal fires on 70% of days when a stock subsequently rises and on 40% of days when it subsequently falls. The stock rises on 50% of days (ignore flat days). Given the signal fired today, what's the probability the stock rises?

**Problem 6.** You roll three fair dice. What's the probability the three results are strictly increasing in the order rolled (first < second < third)? Use a symmetry argument.

## Solutions

**Solution 1.** Sample space: 36 ordered pairs. "At least one even" is the complement of "both odd": $36 - 9 = 27$ outcomes. "Both even": $3 \times 3 = 9$ outcomes. So $P = 9/27 = 1/3$. (Checked by exact enumeration.)

**Solution 2.** (a) Odds form. Prior odds two-headed vs fair: 1 to 3. Likelihood ratio of three heads: $1 / (1/8) = 8$. Posterior odds 8 to 3, so $P = 8/11 \approx 0.727$. (b) Condition on which coin you hold: $P(\text{heads}) = \frac{8}{11}(1) + \frac{3}{11}\left(\frac{1}{2}\right) = \frac{16}{22} + \frac{3}{22} = \frac{19}{22} \approx 0.864$.

**Solution 3.** (a) By symmetry every position is equally likely to hold any given card, so $P = 4/10 = 0.4$. (b) The 8 unseen cards are 4 red and 4 black, in random order; position 7 is one of those 8 slots. $P = 4/8 = 0.5$. Seeing red cards made black more likely later on, as it should.

**Solution 4.** Count pairs of positions for Alice and Bob: $5 \times 4 = 20$ ordered placements, all equally likely. Adjacent placements: 4 adjacent slot pairs, times 2 orders, is 8. So $P(\text{adjacent}) = 8/20 = 2/5$ and $P(\text{not adjacent}) = 3/5$. By symmetry Alice is ahead in half of the non-adjacent placements: $P = \frac{3}{5} \times \frac{1}{2} = \frac{3}{10}$. (Checked by enumerating all 120 orderings.)

**Solution 5.** Bayes: $P(\text{rise} \mid \text{fire}) = \frac{0.7 \times 0.5}{0.7 \times 0.5 + 0.4 \times 0.5} = \frac{0.35}{0.55} = \frac{7}{11} \approx 0.636$. In odds form: prior odds 1 to 1, likelihood ratio $0.7 / 0.4 = 1.75$, posterior odds 7 to 4. The signal moves you from 50% to about 64%, which is a strong signal by trading standards.

**Solution 6.** First, the three results must all be different: $P(\text{distinct}) = \frac{6 \times 5 \times 4}{216} = \frac{120}{216}$. Given three distinct values, all $3! = 6$ orderings are equally likely by symmetry, and exactly one is increasing. So $P = \frac{120}{216} \times \frac{1}{6} = \frac{20}{216} = \frac{5}{54} \approx 0.093$. Equivalently: choose which 3 values appear, $\binom{6}{3} = 20$ ways, each giving exactly one increasing sequence. (Checked by enumerating all 216 outcomes.)

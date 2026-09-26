---
title: "Expected Value and Games"
order: 4
est_minutes: 35
---

## Theory

"What would you pay to play this game?" is probably the most common single question in trading interviews. It tests the most important idea in trading: price something uncertain by its expected value, then decide how much risk you are willing to carry for it. This lesson gives you three tools that crack almost every expected-value (EV) question: direct weighting, linearity of expectation with indicator variables, and backward induction for games where you make choices. It builds on Random Variables and Expectation from Stage 1.

### Step 1: Expected value as a fair price

The **expected value** of a random payoff $X$ is the probability-weighted average of its outcomes:

$$E[X] = \sum_x x \, P(X = x).$$

Number first. A game pays the face of one fair die in dollars. $E[X] = (1 + 2 + 3 + 4 + 5 + 6)/6 = 21/6 = 3.5$. If you paid 3.5 to play many times, you'd break even on average. That is what interviewers mean by the **fair price**: the price at which neither side has an edge.

When asked "what would you pay?", give the fair value first, then comment on risk: "Fair value is 3.5. I'd pay a bit less than that, because I want an edge for the risk I'm taking, and how much less depends on the stakes relative to my bankroll." Stage 4's Position Sizing and Kelly lesson covers how that sizing works properly.

### Step 2: Linearity of expectation, the most powerful shortcut

**Linearity of expectation** says that for any random variables $X$ and $Y$ and constants $a$ and $b$,

$$E[aX + bY] = aE[X] + bE[Y],$$

with **no independence required**. This matters because many interview questions ask for the expected count of something, and counts can be broken into pieces even when the pieces are dependent.

Number first. Roll two dice. Expected sum: $3.5 + 3.5 = 7$. That's linearity. You didn't need the distribution of the sum.

### Step 3: Indicator variables turn counting into adding

An **indicator variable** $I_A$ equals 1 if event $A$ happens and 0 otherwise. Its expectation is just the probability: $E[I_A] = P(A)$.

The recipe for "expected number of X":

1. Write the count as a sum of indicators, one per thing that could happen.
2. Find the probability of each indicator.
3. Add them up. Dependence between indicators doesn't matter.

Number first. Shuffle 5 cards labelled 1 to 5. Expected number of cards in their own position? Let $I_k = 1$ if card $k$ lands in position $k$. $P(I_k = 1) = 1/5$. There are 5 indicators, so the expected count is $5 \times 1/5 = 1$. The indicators are dependent (if four cards are in place, so is the fifth), yet linearity doesn't care. And the answer is 1 for any deck size, a result that surprises people.

### Step 4: Games with choices, and backward induction

Many games let you make decisions: stop or continue, keep or reroll. The value of such a game is not a single expectation; it's the expectation **under the best strategy**. The way to find it is **backward induction**: start from the last decision and work backwards.

At each decision point, compare:

- the value of stopping now (what you'd get), and
- the value of continuing (the expected value of the rest of the game, played optimally).

Take whichever is larger.

Number first. You roll a die and can either take the face in dollars or reroll once and take whatever comes up. Work backwards. If you reroll, you get a fresh die worth 3.5 on average. So keep any face above 3.5 (that is, 4, 5 or 6) and reroll 1, 2 or 3. Value:

$$\frac{3}{6}(3.5) + \frac{1}{6}(4 + 5 + 6) = 1.75 + 2.5 = 4.25.$$

The option to reroll is worth $4.25 - 3.5 = 0.75$. That is the same idea as an option's value in Stage 2's Options module: the right, not the obligation, to do something is worth money.

### Step 5: Expectations of functions are not functions of expectations

A common trap: $E[g(X)] \neq g(E[X])$ in general. For example, $E[X^2] \neq (E[X])^2$ unless $X$ is constant. The difference is exactly the variance:

$$E[X^2] = \text{Var}(X) + (E[X])^2.$$

Number first. One die: $E[X^2] = (1 + 4 + 9 + 16 + 25 + 36)/6 = 91/6 \approx 15.17$, while $(E[X])^2 = 12.25$. A game paying the square of a die roll is worth more than a game paying the square of the average. For a convex payoff like $x^2$, extra randomness adds value. That is Jensen's inequality, the same reason options gain value when volatility rises (Lesson 11).

### Step 6: Expected time to an event (geometric waiting)

If each trial succeeds independently with probability $p$, the number of trials until the first success is **geometric** with mean $1/p$.

Number first. Expected rolls until a six: $1/(1/6) = 6$. Expected flips until heads: 2.

For "wait until several different things have all happened", split the wait into stages. Each stage is geometric with its own success probability, and linearity adds the stage means. Lesson 5 extends this to patterns like "two heads in a row", where the stages are no longer independent and you need a recursion.

### Step 7: A method you can say out loud

For any EV question in an interview:

1. **Define the payoff** as a random variable and state its possible values.
2. **Choose the tool**: direct sum (few outcomes), linearity with indicators (counts), backward induction (choices), or a recursion (waiting times, Lesson 5).
3. **Compute**, saying intermediate numbers.
4. **Sanity check**: is the answer between the minimum and maximum payoff? Does a choice ever make the game worth less? (It shouldn't; an option can always be ignored.)
5. **Answer the actual question**: if asked what you'd pay, say fair value and then say you'd pay somewhat less.

## Examples

### Example 1: How many distinct faces?

Question: "Roll a die 6 times. What's the expected number of distinct faces you see?"

**Model thought process.** "Indicators. Let $I_k = 1$ if face $k$ appears at least once. $P(\text{face } k \text{ never appears}) = (5/6)^6$, so $E[I_k] = 1 - (5/6)^6$. Six faces: $E = 6\left(1 - (5/6)^6\right)$. Now $(5/6)^6 \approx 0.335$, so $E \approx 6 \times 0.665 \approx 3.99$." Check: it's between 1 and 6, and well below 6, which makes sense because repeats are common in 6 rolls. (Monte Carlo agrees: about 3.99.)

### Example 2: Pricing the maximum of two dice

Question: "I roll two dice and pay you the larger number. What would you pay?"

**Model thought process.** "I need $E[\max]$. $P(\max \le k) = (k/6)^2$, so $P(\max = k) = \frac{k^2 - (k-1)^2}{36} = \frac{2k - 1}{36}$. Then $E[\max] = \frac{1(1) + 2(3) + 3(5) + 4(7) + 5(9) + 6(11)}{36} = \frac{1 + 6 + 15 + 28 + 45 + 66}{36} = \frac{161}{36} \approx 4.47$." Answer: "Fair value about 4.47; I'd pay around 4.25 to keep an edge." Check: it's above 3.5, as a maximum should be.

![Bar chart of the larger of two dice: probabilities 1/36 up to 11/36, with the expected value 161/36 ≈ 4.47 marked](/diagrams/stage-7/quant-interview-mastery/04-max-of-two-dice.svg)

### Example 3: When to stop drawing

Question: "A bag has one 10-dollar chip and two 0-dollar chips. You draw chips one at a time without replacement and may stop whenever you like, keeping the last chip drawn. What's the game worth?"

**Model thought process.** "Backward induction. If my first chip is the 10, I stop: worth 10. If it's a 0 (probability 2/3), the bag holds one 10 and one 0. Drawing again gives 10 with probability 1/2, and if I get 0 I draw the last chip, which must be the 10. So after a first 0, I end with 10 for sure." So the game is worth 10. The check: "keep the last chip drawn" plus unlimited drawing means you can always reach the 10. The interviewer is testing whether you read the rules carefully before computing. If the rule were "you may draw at most twice", the value becomes $\frac{1}{3}(10) + \frac{2}{3} \times \frac{1}{2}(10) = 6.67$.

## Problems

**Problem 1.** You roll a die and may take the face in dollars, or pay 1 dollar to reroll once and take the new face. What's the optimal strategy and what's the game worth?

**Problem 2.** Same as the Step 4 game, but you may reroll up to **two** times for free (you take the last face rolled). What's the game worth, and what's the optimal strategy?

**Problem 3.** Ten balls are thrown independently and uniformly into 10 boxes. What's the expected number of empty boxes?

**Problem 4.** You flip a fair coin until the first tail. Let $N$ be the number of heads before that tail. The game pays $N^2$ dollars. What is the fair price? (Hint: $N$ has mean 1 and variance 2.)

**Problem 5.** You're offered a choice: Game A pays the **product** of two independent dice; Game B pays the **square** of a single die. Which do you prefer, by how much in expectation, and why is the answer not surprising?

**Problem 6.** You roll a die repeatedly until you have seen both a 1 and a 6 (at any point, in any order). What's the expected number of rolls?

## Solutions

**Solution 1.** Rerolling gives $3.5 - 1 = 2.5$ in expectation. Keep any face above 2.5, so keep 3, 4, 5, 6 and reroll 1 or 2. Value: $\frac{2}{6}(2.5) + \frac{1}{6}(3 + 4 + 5 + 6) = \frac{5 + 18}{6} = \frac{23}{6} \approx 3.83$. The reroll option is still worth something ($3.83 - 3.5 = 0.33$), but the fee makes you use it less often.

**Solution 2.** Work backwards. With one reroll left, the game is worth 4.25 (Step 4). With two rerolls left, keep your first face only if it beats 4.25, i.e. keep 5 or 6, otherwise move on to the one-reroll game. Value: $\frac{4}{6}(4.25) + \frac{1}{6}(5 + 6) = \frac{17 + 11}{6} = \frac{28}{6} = \frac{14}{3} \approx 4.67$. Strategy: on the first roll keep only 5 or 6; on the second roll keep 4, 5 or 6; the third roll is final. (Checked by exact computation.)

**Solution 3.** Indicator $I_k = 1$ if box $k$ is empty. $P(\text{box } k \text{ empty}) = (9/10)^{10} \approx 0.3487$. Expected number of empty boxes: $10 \times 0.3487 \approx 3.49$. So roughly a third of the boxes stay empty, even though there are as many balls as boxes. (Monte Carlo: about 3.49.)

**Solution 4.** Use $E[N^2] = \text{Var}(N) + (E[N])^2 = 2 + 1^2 = 3$. Fair price: 3. Directly: $P(N = n) = (1/2)^{n+1}$ and $\sum_n n^2 (1/2)^{n+1} = 3$. Note that paying $E[N]^2 = 1$ would badly underprice the game, because the square rewards the rare long runs of heads.

**Solution 5.** Game A: by independence, $E[XY] = E[X]E[Y] = 3.5^2 = 12.25$. Game B: $E[X^2] = 91/6 \approx 15.17$. Prefer B by about $2.92$. The difference is exactly $\text{Var}(X) = 91/6 - 12.25 = 35/12 \approx 2.92$. Squaring a single die makes both factors move together, so big outcomes are amplified; the product of two independent dice averages out. Positive correlation between factors increases the expected product.

**Solution 6.** Split into two stages. Stage 1: wait until you see either a 1 or a 6. Success probability $2/6$ per roll, so expected $3$ rolls. Stage 2: you've seen one of them; now wait for the other, success probability $1/6$, expected $6$ rolls. Total by linearity: $3 + 6 = 9$ rolls. (Monte Carlo: about 8.99.)

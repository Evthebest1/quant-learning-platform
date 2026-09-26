---
title: "Expected Value and Betting Drills"
order: 3
est_minutes: 25
---

## Theory

Trading is a sequence of bets. Every trading interview therefore asks some version of: "What's this game worth? Would you pay X to play? How much would you bet?" This drill set covers the four tools you need: expected value, linearity, fair prices and edges, and bet sizing with the Kelly criterion.

### Step 1: Expected value

The **expected value** (EV) of a random payoff $X$ is the probability-weighted average of its possible values:

$$E[X] = \sum_i p_i x_i.$$

A fair die pays its face value in euros: $E[X] = (1 + 2 + \cdots + 6)/6 = 21/6 = 3.5$. EV is the long-run average payoff per play, not a value you'll necessarily see on any single play.

### Step 2: Linearity — the shortcut for sums

**Linearity of expectation** says $E[X + Y] = E[X] + E[Y]$, *always*, even if $X$ and $Y$ are dependent. The expected sum of two dice is $3.5 + 3.5 = 7$ without listing 36 outcomes.

The powerful trick: write a count as a sum of **indicator variables** — variables equal to 1 if something happens and 0 otherwise. The expected value of an indicator is just the probability of its event. For example, the expected number of sixes in 10 rolls is $10 \times \frac{1}{6}$, because it's the sum of 10 indicators, each with expectation $1/6$.

### Step 3: Fair price and edge

The **fair price** of a game is its EV: paying exactly that, you break even on average. If someone quotes a price, your **edge** per play is

- when you **buy** at price $a$: $E[X] - a$,
- when you **sell** at price $b$: $b - E[X]$.

A market maker quoting a **bid** (price they'll buy at) and an **ask** (price they'll sell at) around the fair value earns the difference from both sides. As a taker, you want to buy below fair value or sell above it.

### Step 4: Betting odds

Bets are often quoted as odds. "3-to-1" means you win 3 for every 1 staked if you win, and lose your 1 stake if you lose. With win probability $p$ and odds $b$-to-1, the EV per unit staked is

$$\text{EV} = p \times b - (1 - p) \times 1.$$

At 3-to-1 with $p = 0.3$: $0.9 - 0.7 = 0.2$ per unit — a good bet. The bet is fair when $p \times b = 1 - p$, i.e. the **breakeven probability** is $1 / (b + 1)$: 25% at 3-to-1.

### Step 5: Bet sizing — the Kelly criterion

A positive-EV bet can still ruin you if you bet too much. The **Kelly criterion** gives the fraction $f^*$ of your bankroll to bet so that your money grows fastest in the long run:

$$f^* = p - \frac{1 - p}{b}.$$

For an even-money bet ($b = 1$) with $p = 0.55$: $f^* = 0.55 - 0.45 = 0.10$, so bet 10% of your bankroll each time. The expected **log growth** per bet at that size is

$$g = p \ln(1 + f^*) + (1 - p) \ln(1 - f^*),$$

which here is about 0.005 — roughly 0.5% compound growth per bet. Betting more than about twice Kelly gives *negative* long-run growth even though every bet has positive EV. In practice, traders bet a fraction of Kelly (often half) because their estimate of $p$ is uncertain.

### Step 6: EV isn't everything

EV ignores risk. A guaranteed 50 and a coin flip for 0 or 120 have EVs of 50 and 60, but many people would sensibly take the 50 if losing hurts a lot. In interviews, compute the EV first, then mention variance, bankroll and how many times you get to play. That's what the interviewer wants to hear.

## Examples

### Example 1: Pricing a simple game

You roll one die and are paid 10 if it shows 6, 2 if it shows 4 or 5, and nothing otherwise. $E[X] = \frac{1}{6}(10) + \frac{2}{6}(2) = \frac{10 + 4}{6} = \frac{7}{3} \approx 2.33$. You'd pay up to about 2.33 to play.

### Example 2: Linearity with indicators

Deal 13 cards from a shuffled deck. The expected number of aces: each of the 4 aces is among the 13 dealt with probability $13/52 = 1/4$. By linearity, $E[\text{aces}] = 4 \times \frac{1}{4} = 1$.

### Example 3: Checking a bet with Kelly

You think a team wins with probability 0.4 and are offered 2-to-1. EV per unit: $0.4 \times 2 - 0.6 = 0.2$. Kelly fraction: $0.4 - 0.6/2 = 0.1$. Bet about 10% of your bankroll (or 5% at half-Kelly).

## Problems

**Problem 1.** Roll two fair dice and receive the absolute difference between them (for example, 2 for a roll of 5 and 3). What is the fair price of this game?

**Problem 2.** Shuffle a standard 52-card deck and lay it out in a row. What is the expected number of adjacent pairs in which both cards are red? (Hint: use one indicator per adjacent pair.)

**Problem 3.** You have an even-money bet that you win with probability 0.55. What Kelly fraction should you bet? What is the expected log growth per bet at that fraction? What is the expected log growth if you bet 25% of your bankroll instead?

**Problem 4.** A bookmaker offers 3-to-1 on an event you estimate has a 30% probability. Compute your EV per unit staked, the breakeven probability, and the Kelly fraction.

**Problem 5.** A market maker quotes 2.6 bid / 2.9 ask on the *minimum* of two fair dice, settled after rolling. Should you buy, sell, or do nothing? What is your expected profit per contract? (Hint: the minimum plus the maximum equals the sum.)

**Problem 6.** A game: flip a fair coin up to three times, stopping at the first head. If the first head is on flip 1 you win 2; on flip 2 you win 4; on flip 3 you win 8. If there's no head in three flips you win nothing. What's the fair price? Would you pay 3 to play once with only 3 in your pocket?

## Solutions

**Solution 1.** Count the 36 ordered outcomes by difference: 0 occurs 6 times, 1 occurs 10 times, 2 occurs 8, 3 occurs 6, 4 occurs 4 and 5 occurs 2. $E = (0 \times 6 + 1 \times 10 + 2 \times 8 + 3 \times 6 + 4 \times 4 + 5 \times 2)/36 = 70/36 = 35/18 \approx 1.94$. Check: the counts sum to 36.

**Solution 2.** There are 51 adjacent pairs. For any one pair, $P(\text{both red}) = \frac{26}{52} \times \frac{25}{51} = \frac{25}{102}$. By linearity, $E = 51 \times \frac{25}{102} = 12.5$. The pairs are far from independent, but linearity doesn't care. (A simulation of many shuffles lands very close to 12.5.)

**Solution 3.** $f^* = 0.55 - 0.45/1 = 0.10$. Growth: $g = 0.55 \ln 1.1 + 0.45 \ln 0.9 \approx 0.55(0.09531) + 0.45(-0.10536) \approx 0.05242 - 0.04741 = 0.00501$ per bet. At $f = 0.25$: $g = 0.55 \ln 1.25 + 0.45 \ln 0.75 \approx 0.55(0.22314) + 0.45(-0.28768) \approx 0.12273 - 0.12946 = -0.00673$. Betting 2.5 times Kelly makes your bankroll shrink over time despite the positive EV of each bet.

![Expected log growth versus bet size: a hump peaking at 10% (Kelly), crossing zero near 20%, and negative at 25%](/diagrams/stage-7/daily-practice-bank/03-kelly-growth-curve.svg)

Notice the curve crosses zero at about twice Kelly.

**Solution 4.** EV per unit: $0.3 \times 3 - 0.7 \times 1 = 0.2$. Breakeven probability: $1/(3 + 1) = 0.25$. Kelly: $f^* = 0.3 - 0.7/3 \approx 0.3 - 0.2333 = 0.0667$, about 6.7% of bankroll.

**Solution 5.** For any roll, the minimum plus the maximum equals the sum, so $E[\min] = 7 - E[\max]$. $P(\max \le k) = (k/6)^2$ gives $P(\max = k) = (2k - 1)/36$ and $E[\max] = (1 + 6 + 15 + 28 + 45 + 66)/36 = 161/36$. So $E[\min] = 7 - 161/36 = 91/36 \approx 2.528$. The bid of 2.6 is above fair value, so sell at 2.6. Expected profit per contract: $2.6 - 2.528 \approx 0.072$ — a thin edge, so size modestly.

**Solution 6.** $E = \frac{1}{2}(2) + \frac{1}{4}(4) + \frac{1}{8}(8) + \frac{1}{8}(0) = 1 + 1 + 1 = 3$. The fair price is 3, so paying 3 gives zero edge. Net results after paying 3: $-1$ with probability $1/2$, $+1$ with probability $1/4$, $+5$ with probability $1/8$, and $-3$ (your whole bankroll) with probability $1/8$. Those average to zero, as they must. With only 3 in your pocket you'd accept a 1-in-8 chance of losing everything for no expected gain, so a risk-averse player shouldn't pay the full EV — you'd want a price below 3.

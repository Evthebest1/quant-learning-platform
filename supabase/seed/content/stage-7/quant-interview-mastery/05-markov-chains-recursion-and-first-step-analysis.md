---
title: "Markov Chains, Recursion and First-Step Analysis"
order: 5
est_minutes: 40
---

## Theory

A whole family of interview questions asks "how long until...?" or "what's the probability that ... happens before ...?". How many flips until two heads in a row? What's the chance a gambler reaches a target before going broke? These questions look like they need infinite sums, but one technique solves nearly all of them in a few lines: **first-step analysis**. You describe the problem as a set of states, write one equation per state by conditioning on what happens next, and solve the resulting small linear system. This lesson builds it step by step. It connects to Random Walks and Markov Chains in Stage 3's Stochastic Processes module.

### Step 1: States, the memory the problem needs

A **state** is a summary of the past that contains everything you need to predict the future. The art is choosing the smallest set of states that captures all relevant memory.

Number first. You flip a coin until you see two heads in a row (HH). What do you need to remember? Only whether the last flip was a head. So there are three states:

- $S_0$: "no progress" (start, or the last flip was tails),
- $S_1$: "the last flip was H",
- $S_2$: "HH seen", the finish.

The full history of flips doesn't matter; the state does. This is the **Markov property**: the future depends on the past only through the current state.

![State diagram for flipping until HH: heads moves from no progress to last-was-H and then to done; tails sends either state back to the start](/diagrams/stage-7/quant-interview-mastery/05-hh-states.svg)

### Step 2: The first-step equation

Let $E_i$ be the expected number of further flips to finish, starting from state $S_i$. From any state, you spend **one** flip and then move to a new state, from which the remaining expected time is known symbolically. So

$$E_i = 1 + \sum_j P(i \to j)\, E_j,$$

where $P(i \to j)$ is the probability of moving from state $i$ to state $j$ in one step, and the finish state has $E = 0$.

For HH with a fair coin:

- From $S_0$: heads (1/2) moves to $S_1$; tails (1/2) stays at $S_0$. So $E_0 = 1 + \frac{1}{2}E_1 + \frac{1}{2}E_0$.
- From $S_1$: heads finishes; tails goes back to $S_0$. So $E_1 = 1 + \frac{1}{2}(0) + \frac{1}{2}E_0$.

Two equations, two unknowns. That's all first-step analysis is.

### Step 3: Solving the system

From the first equation: $\frac{1}{2}E_0 = 1 + \frac{1}{2}E_1$, so $E_0 = 2 + E_1$. Substitute into the second: $E_1 = 1 + \frac{1}{2}(2 + E_1) = 2 + \frac{1}{2}E_1$, so $E_1 = 4$ and $E_0 = 6$.

Expected flips until HH: 6. Compare with HT, whose answer is 4: after an H, a T finishes and another H keeps you at "last flip was H" rather than resetting. Patterns that can overlap with themselves (HH does; HT doesn't) take longer to appear. Interviewers love this because it's counterintuitive.

### Step 4: Probabilities of "A before B"

The same method gives probabilities. Let $p_i$ be the probability of ending in the "win" state, starting from state $i$. Condition on the first step:

$$p_i = \sum_j P(i \to j)\, p_j,$$

with $p = 1$ at the win state and $p = 0$ at the lose state. There's no "+1" because we are not counting steps.

Number first. A fair game: you have 3 dollars, and each round you win or lose 1 with probability 1/2. You stop at 0 (ruin) or 5 (target). Let $p_k$ be the probability of reaching 5 starting from $k$. Each $p_k = \frac{1}{2}p_{k+1} + \frac{1}{2}p_{k-1}$, with $p_0 = 0$ and $p_5 = 1$. This says $p_k$ is the average of its neighbours, so it's a straight line: $p_k = k/5$. From 3: $p_3 = 3/5$.

### Step 5: Gambler's ruin, the general formula

The problem in Step 4 is called **gambler's ruin**. With win probability $p$ per round, loss probability $q = 1 - p$, starting wealth $k$ and target $N$:

$$P(\text{reach } N \text{ before } 0) = \begin{cases} \dfrac{k}{N} & p = \tfrac{1}{2}, \\[2mm] \dfrac{1 - (q/p)^k}{1 - (q/p)^N} & p \neq \tfrac{1}{2}. \end{cases}$$

And in the fair case the **expected duration** is $k(N - k)$: from 3 with target 5, that's $3 \times 2 = 6$ rounds.

Why it matters beyond puzzles: a trader with a small edge per bet and a finite bankroll faces exactly this problem. Even with a positive edge, a small bankroll relative to bet size gives a real chance of ruin, which is why position sizing (Stage 4's Position Sizing and Kelly) matters.

### Step 6: Random walks on graphs, and using symmetry to cut states

A **random walk on a graph** moves from a vertex to a uniformly random neighbour each step. Interviewers ask "expected steps from one corner to the opposite corner".

Number first. A square with vertices A, B, C, D in order; start at A, target C (opposite). By symmetry, B and D are equivalent: call their expected time $E_1$, and A's time $E_0$.

- From A, you always step to B or D: $E_0 = 1 + E_1$.
- From B, you step to A or C with equal probability: $E_1 = 1 + \frac{1}{2}E_0 + \frac{1}{2}(0)$.

Substituting: $E_1 = 1 + \frac{1}{2}(1 + E_1)$, so $E_1 = 3$ and $E_0 = 4$. Symmetry reduced four states to two. On larger symmetric graphs (a cube, a cycle) group vertices by distance to the target.

### Step 7: Long-run behaviour, the stationary distribution

Some questions are not about hitting a target but about the long run: "what fraction of days is the market volatile?". A **Markov chain** is a system that moves between states with fixed transition probabilities. Its **stationary distribution** $\pi$ is the set of long-run fractions of time in each state; it satisfies $\pi = \pi P$, meaning one more step leaves the distribution unchanged.

For a two-state chain with $P(\text{A} \to \text{B}) = a$ and $P(\text{B} \to \text{A}) = b$, the balance condition "flow A to B equals flow B to A", $\pi_A a = \pi_B b$, gives

$$\pi_B = \frac{a}{a + b}, \qquad \pi_A = \frac{b}{a + b}.$$

And the expected time spent in state B per visit is $1/b$ (a geometric waiting time from Lesson 4).

### Step 8: The interview script

1. **Define states** out loud: "I only need to remember...".
2. **Write one equation per state** by conditioning on the next step.
3. **Use symmetry** to merge equivalent states.
4. **Solve** by substitution.
5. **Check**: does a limiting case make sense? (With $p = 1$ for HH the answer should be 2 flips.)

## Examples

### Example 1: Two sixes in a row

Question: "Expected die rolls until two sixes in a row?"

**Model thought process.** "States: no progress ($E_0$), last roll a six ($E_1$). $E_0 = 1 + \frac{1}{6}E_1 + \frac{5}{6}E_0$ gives $E_0 = 6 + E_1$. $E_1 = 1 + \frac{5}{6}E_0$. Substituting: $E_1 = 1 + \frac{5}{6}(6 + E_1) = 6 + \frac{5}{6}E_1$, so $E_1 = 36$ and $E_0 = 42$." Check: the general formula for two in a row with success probability $p$ is $(1 + p)/p^2$; with $p = 1/2$ that's 6 (matches Step 3), with $p = 1/6$ it's $\frac{7/6}{1/36} = 42$.

### Example 2: Ruin with the odds in your favour

Question: "You start with 2 and bet 1 each round, winning with probability 2/3. You stop at 0 or 4. Probability you reach 4?"

**Model thought process.** "Gambler's ruin with $q/p = (1/3)/(2/3) = 1/2$. $P = \frac{1 - (1/2)^2}{1 - (1/2)^4} = \frac{3/4}{15/16} = \frac{4}{5}$." Check via symmetry sense: with a 2/3 edge from the middle, 80% feels right, and it beats the fair-game answer of 1/2.

![Probability of reaching 4 before 0 vs starting bankroll: i/4 for a fair coin, higher with a 2/3 win probability, 4/5 from a start of 2](/diagrams/stage-7/quant-interview-mastery/05-gamblers-ruin.svg)

### Example 3: Regime switching

Question: "A market is either calm or stressed each day. Calm stays calm with probability 0.95; stressed stays stressed with probability 0.8. What fraction of days are stressed in the long run?"

**Model thought process.** "$a = P(\text{calm} \to \text{stressed}) = 0.05$, $b = P(\text{stressed} \to \text{calm}) = 0.2$. $\pi_{\text{stressed}} = 0.05 / 0.25 = 0.2$. So 20% of days are stressed, and a stressed spell lasts $1 / 0.2 = 5$ days on average." That's the skeleton of the regime models in Stage 3's Time Series Analysis module.

## Problems

**Problem 1.** A biased coin lands heads with probability $2/3$. What's the expected number of flips until two heads in a row?

**Problem 2.** Two players watch a fair coin being flipped. Player 1 wins if HHT appears first; Player 2 wins if HTH appears first. What's the probability Player 1 wins? (Set up states by the longest useful suffix.)

**Problem 3.** A particle does a random walk on the vertices of a regular hexagon, moving to either neighbour with probability 1/2 each step. Starting at one vertex, what's the expected number of steps to reach the opposite vertex?

**Problem 4.** You roll a die repeatedly until the first 6 appears, and add up every roll including that 6. What's the expected total?

**Problem 5.** You start with 3 and bet 1 per round, winning each round with probability 0.6. You stop at 0 or 5. What's the probability of reaching 5?

**Problem 6.** A strategy's daily state is "calm" or "volatile". Calm to volatile: 0.1. Volatile to calm: 0.3. (a) Long-run fraction of volatile days? (b) Expected length of a volatile spell? (c) If the strategy earns 2 per calm day and loses 3 per volatile day, what's its long-run average daily P&L?

## Solutions

**Solution 1.** With $p = 2/3$, $q = 1/3$: $E_0 = 1 + pE_1 + qE_0$ and $E_1 = 1 + qE_0$. From the first, $pE_0 = 1 + pE_1$. Substituting $E_1$: $pE_0 = 1 + p + pqE_0$, so $E_0 = \frac{1 + p}{p(1 - q)} = \frac{1 + p}{p^2}$. Here $\frac{5/3}{4/9} = \frac{15}{4} = 3.75$ flips. (Monte Carlo: about 3.75.)

**Solution 2.** States: empty/T (no useful progress), H, HH, HT. Let $x$ be Player 1's win probability from each state. Once at HH, the pattern HH followed by any number of H's stays at HH until a T completes HHT, so $x_{HH} = 1$. From HT: H completes HTH (lose), T resets. So $x_{HT} = \frac{1}{2}(0) + \frac{1}{2}x_0$. From H: $x_H = \frac{1}{2}x_{HH} + \frac{1}{2}x_{HT} = \frac{1}{2} + \frac{1}{2}x_{HT}$. From start: $x_0 = \frac{1}{2}x_H + \frac{1}{2}x_0$, so $x_0 = x_H$. Then $x_H = \frac{1}{2} + \frac{1}{4}x_H$, giving $x_H = 2/3$. Player 1 wins with probability $2/3$. (Monte Carlo: about 0.665.) Note that the expected waiting times are 8 flips for HHT and 10 for HTH on their own, but "who comes first" is a different question from "how long each takes".

**Solution 3.** Group vertices by distance to the target: distance 3 (start), 2, 1, 0. By symmetry the two vertices at each distance behave the same. $E_3 = 1 + E_2$; $E_2 = 1 + \frac{1}{2}E_3 + \frac{1}{2}E_1$; $E_1 = 1 + \frac{1}{2}E_2 + \frac{1}{2}(0)$. Substituting $E_3$ into $E_2$: $E_2 = 1 + \frac{1}{2}(1 + E_2) + \frac{1}{2}E_1$, so $\frac{1}{2}E_2 = \frac{3}{2} + \frac{1}{2}E_1$, i.e. $E_2 = 3 + E_1$. Then $E_1 = 1 + \frac{1}{2}(3 + E_1)$, so $E_1 = 5$, $E_2 = 8$, $E_3 = 9$. This matches the gambler's ruin duration $k(N - k)$ with $k = 3$, $N = 6$: unrolling the cycle, reaching the opposite vertex from either side is like reaching 0 or 6 from 3. (Monte Carlo: about 8.99.)

**Solution 4.** First-step: let $T$ be the expected total. Roll once: with probability $1/6$ it's a 6 and you stop with 6; otherwise you get one of 1 to 5 (average 3) and start over. $T = \frac{1}{6}(6) + \frac{5}{6}(3 + T)$, so $\frac{1}{6}T = 1 + 2.5$, $T = 21$. Check with linearity: expected number of rolls is 6, the last is a 6, the other 5 average 3: $5 \times 3 + 6 = 21$. (Monte Carlo: about 21.0.)

**Solution 5.** $q/p = 0.4/0.6 = 2/3$. $P = \frac{1 - (2/3)^3}{1 - (2/3)^5} = \frac{1 - 8/27}{1 - 32/243} = \frac{19/27}{211/243} = \frac{19 \times 9}{211} = \frac{171}{211} \approx 0.810$. (Monte Carlo: about 0.81.) Compare the fair-game answer $3/5 = 0.6$: a 60/40 edge per round lifts the success chance by about 21 percentage points.

**Solution 6.** (a) $\pi_{\text{vol}} = \frac{0.1}{0.1 + 0.3} = 0.25$. (b) $1/0.3 \approx 3.33$ days. (c) $0.75 \times 2 + 0.25 \times (-3) = 1.5 - 0.75 = 0.75$ per day.

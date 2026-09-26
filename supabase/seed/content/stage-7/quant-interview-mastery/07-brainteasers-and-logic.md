---
title: "Brainteasers and Logic"
order: 7
est_minutes: 30
---

## Theory

Brainteasers are the part of quant interviews people fear most, because they seem to need a flash of insight. In practice, most of them yield to a small number of general strategies: find the information-theoretic limit, work backwards, look for an invariant, solve a smaller version, and estimate with structure. Firms use them less than they used to, and when they do, they care much more about how you attack an unfamiliar problem than whether you already know the answer. If you have seen a puzzle before, say so; interviewers respect it and will usually switch to another. This lesson teaches the strategies, one at a time.

### Step 1: Restate, then solve a smaller version

The first move on any unfamiliar puzzle is to shrink it. If the question has 100 lockers, try 10. If it has 1000 bottles, try 8. Small cases let you see a pattern, and they give you something concrete to say while you think.

Number first. "100 lockers, all closed. Person $k$ toggles every $k$-th locker, for $k = 1$ to 100. Which are open at the end?" Try 10 lockers by hand: lockers 1, 4 and 9 end up open. That looks like perfect squares, and now you have a conjecture to explain rather than a blank page.

### Step 2: Find the reason behind the pattern (invariants and parity)

An **invariant** is a quantity that doesn't change, or changes in a predictable way, as the puzzle proceeds. **Parity** (odd or even) is the most common invariant.

In the locker puzzle, locker $n$ is toggled once for each divisor of $n$. It ends open if toggled an odd number of times. Divisors come in pairs $(d, n/d)$, except when $d = n/d$, which happens only when $n$ is a perfect square. So only perfect squares have an odd number of divisors, and only they end open. The pattern from Step 1 is now proved.

Invariants also prove impossibility. If a puzzle asks whether you can reach some configuration, check whether a parity or a sum stays fixed under every allowed move. If the target has a different value, it's impossible, and you're done.

### Step 3: Information-theoretic bounds

Many puzzles ask for the **minimum number of tests**. Each test has a fixed number of possible outcomes; $k$ tests can distinguish at most $(\text{outcomes per test})^k$ different situations. That gives a lower bound, and a clever design usually achieves it.

- A **balance scale** has 3 outcomes (left heavy, right heavy, balanced). So $k$ weighings distinguish at most $3^k$ cases.
- A **yes/no test** has 2 outcomes, so $k$ tests distinguish at most $2^k$ cases. That's binary search, and binary encoding.

Number first. One poisoned bottle among 8, and 3 testers who each drink once and show a result later. $2^3 = 8$, so 3 testers is the minimum. Label bottles 0 to 7 in binary; tester $j$ drinks from every bottle whose $j$-th bit is 1. The pattern of sick testers spells the poisoned bottle's number.

### Step 4: Work backwards

When a puzzle has a sequence of moves ending in a goal, start from the goal. In games (who wins if both play perfectly?), classify end positions as winning or losing for the player to move, then work back: a position is **winning** if some move leads to a losing position for the opponent, and **losing** if every move leads to a winning position for the opponent. This is backward induction again (Lesson 4).

Number first. A pile of 10 coins; players alternate taking 1, 2 or 3; whoever takes the last coin wins. Positions with 0 coins are losing for the player to move. Then 1, 2, 3 are winning (take them all), 4 is losing (every move leaves 1 to 3), 5 to 7 winning, 8 losing. Pattern: multiples of 4 are losing. From 10, take 2 to leave 8 and you win.

### Step 5: Balance the worst case

For puzzles like "minimum drops to find the breaking floor", the optimal plan makes every branch take the same worst-case number of steps. If one branch is cheaper, you're wasting capacity there.

Number first. Two eggs, and you want to find the highest safe floor in a building with the fewest worst-case drops. With a budget of $d$ drops, drop the first egg from floor $d$. If it breaks, test floors $1$ to $d - 1$ one at a time with the second egg: $d$ drops total. If it survives, you have $d - 1$ drops left, so jump $d - 1$ floors higher, and so on. The floors covered are $d + (d - 1) + \cdots + 1 = \frac{d(d+1)}{2}$.

### Step 6: Rates and relative motion

Clock puzzles and "two things moving" puzzles become easy when you measure one thing relative to the other.

The minute hand moves $360 / 60 = 6$ degrees per minute; the hour hand moves $360 / 720 = 0.5$ degrees per minute. Relative to the hour hand, the minute hand moves $5.5$ degrees per minute. At $h$ hours and $m$ minutes the angle between them is $|30h - 5.5m|$ (take $360$ minus that if it exceeds 180).

### Step 7: Fermi estimation

A **Fermi question** asks you to estimate something you can't know exactly ("how many...?"). The method:

1. Break the quantity into a product of factors you can estimate.
2. Estimate each factor with a round number, saying your assumption out loud.
3. Multiply, keeping one or two significant figures.
4. Sanity-check against something you know.

Interviewers score the structure, not the final number. Being within a factor of 2 or 3 is usually fine. A trader uses exactly this skill to put an initial price on something unfamiliar before any data arrives, which is why Fermi questions also appear as market making prompts (Lesson 8).

### Step 8: Communicating while you're stuck

If you're stuck: restate the problem, try a smaller case, say which strategy you're trying and why. Silence is the worst outcome. A hint from the interviewer is not a failure; how quickly you use it is part of the evaluation.

## Examples

### Example 1: Finding the heavy coin

Question: "Nine coins look identical; one is slightly heavier. With a balance scale, find it in the fewest weighings."

**Model thought process.** "Each weighing has 3 outcomes, so 2 weighings distinguish up to $3^2 = 9$ cases. That's exactly 9 coins, so 2 might work, and 1 can't (only 3 cases). Split into three groups of 3. Weigh group A against group B. If one side is heavier, the coin is in that group; if balanced, it's in group C. Now take the 3 suspect coins, weigh one against another: heavier side is the coin, or if balanced it's the third. Two weighings." The information bound told you the target before you designed the method.

### Example 2: A clock angle

Question: "What's the angle between the hands at 3:40?"

**Model thought process.** "Hour hand: $3 \times 30 + 40 \times 0.5 = 90 + 20 = 110$ degrees from 12. Minute hand: $40 \times 6 = 240$ degrees. Difference: 130 degrees." Check with the formula: $|30(3) - 5.5(40)| = |90 - 220| = 130$. Less than 180, so that's the answer.

![Clock at 3:40: hour hand at 110 degrees, minute hand at 240 degrees, 130 degrees apart](/diagrams/stage-7/quant-interview-mastery/07-clock-340.svg)

### Example 3: A Fermi estimate

Question: "Roughly how much water is used for showers in Paris each day?"

**Model thought process.** "Paris proper has about 2 million people. Say 70% shower on a given day: about 1.4 million showers. A shower lasts about 8 minutes at about 8 litres per minute: 64 litres, call it 60. So $1.4 \text{ million} \times 60 \approx 84$ million litres, roughly 100 million litres per day, or about $10^5$ cubic metres." The interviewer might push back on any factor, and that's fine. You adjust the factor and the answer follows. The structure is what's being tested.

## Problems

**Problem 1.** You have two identical eggs and a 36-floor building. An egg that survives a drop can be reused; a broken egg can't. What is the minimum number of drops that guarantees you find the highest safe floor, and what floors do you drop the first egg from?

**Problem 2.** One of 200 bottles is poisoned. Testers can each taste any number of bottles, and all results appear together 24 hours later (so you get one round only). What's the minimum number of testers needed, and how do you assign bottles?

**Problem 3.** There are 50 closed lockers. Person $k$, for $k = 1$ to 50, toggles every locker whose number is a multiple of $k$. How many lockers are open at the end, and which?

**Problem 4.** You have two ropes. Each takes exactly 60 minutes to burn completely, but burns unevenly (half the rope does not necessarily take 30 minutes). How can you measure exactly 15 minutes?

**Problem 5.** How many times in a 24-hour day do the hour and minute hands of a clock form a right angle?

**Problem 6.** (a) What's the smallest set of weights that lets you weigh every whole number of kilograms from 1 to 100, if weights may go on **one pan only**? (b) What if weights may go on **either pan** (alongside the object)?

## Solutions

**Solution 1.** With $d$ drops you can cover $\frac{d(d+1)}{2}$ floors (Step 5). We need $\frac{d(d+1)}{2} \ge 36$. $d = 8$ gives exactly 36, and $d = 7$ gives only 28. So 8 drops. Drop the first egg from floors 8, 15, 21, 26, 30, 33, 35, 36 (jumps of 8, 7, 6, 5, 4, 3, 2, 1). If it breaks at, say, floor 21, test 16 to 20 one at a time with the second egg: 3 drops so far plus at most 5 more, for 8 total.

**Solution 2.** One round of tests with yes/no outcomes: $k$ testers distinguish at most $2^k$ bottles. $2^7 = 128 < 200 \le 256 = 2^8$, so 8 testers. Number the bottles 0 to 199 in 8-bit binary. Tester $j$ tastes every bottle whose $j$-th bit is 1. After 24 hours, write a 1 for each sick tester and a 0 for each healthy one; the resulting binary number is the poisoned bottle.

**Solution 3.** Locker $n$ is toggled once per divisor of $n$, so it ends open exactly when it has an odd number of divisors, i.e. when $n$ is a perfect square (Step 2). Squares up to 50: 1, 4, 9, 16, 25, 36, 49. Seven lockers.

**Solution 4.** At time 0, light rope A at **both** ends and rope B at **one** end. Rope A burns out after exactly 30 minutes (the two flames together consume 60 minutes' worth of rope, whatever the unevenness). At that moment rope B has exactly 30 minutes of burning left; light its other end too. It now burns out in exactly 15 minutes. The interval from A burning out to B burning out is 15 minutes.

**Solution 5.** Relative to the hour hand, the minute hand gains $5.5$ degrees per minute, so it gains a full $360$ degrees every $360 / 5.5 = 65.45$ minutes. In 12 hours (720 minutes) it laps the hour hand $720 \times 5.5 / 360 = 11$ times. Each lap passes through a right angle twice (at 90 and at 270 degrees of separation). So $22$ right angles per 12 hours and $44$ per day. (The tempting answer 48, from "twice an hour", is wrong because the hour hand is moving too.)

**Solution 6.** (a) One pan: each weight is either used or not, so $k$ weights give at most $2^k - 1$ positive totals. $2^6 - 1 = 63 < 100 \le 127 = 2^7 - 1$, so 7 weights: $1, 2, 4, 8, 16, 32, 64$ (binary). (b) Either pan: each weight is on the object's pan, the opposite pan, or unused, three states, so $k$ weights give at most $\frac{3^k - 1}{2}$ positive totals. $\frac{3^4 - 1}{2} = 40 < 100 \le 121 = \frac{3^5 - 1}{2}$, so 5 weights: $1, 3, 9, 27, 81$ (balanced ternary). For example, 2 kg: object plus 1 on one pan, 3 on the other.

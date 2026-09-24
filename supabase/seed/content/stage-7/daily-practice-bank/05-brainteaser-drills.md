---
title: "Brainteaser Drills"
order: 5
est_minutes: 25
---

## Theory

Brainteasers test whether you can find structure in an unfamiliar problem under mild pressure. The good news: most of them are solved by a handful of recurring techniques. Once you recognize which technique a puzzle wants, it usually falls apart quickly. This drill set covers six techniques, each shown in one line, then gives practice.

### Step 1: Look for an invariant

An **invariant** is a quantity that never changes, whatever moves are made. If a process repeatedly changes a system, ask what stays the same — a sum, a parity (whether a number is odd or even), a remainder. The invariant then tells you what the end state must be. Parity is the most common: if every move changes a total by an even amount, the total's parity never changes.

### Step 2: Work backwards

If the question describes a final state and asks about an earlier one, start from the end. A process that doubles something every day and is complete on day 30 was half-complete on day 29 — no algebra needed.

### Step 3: Try small cases, then spot the pattern

When a problem has a size (100 people, an $n \times n$ board), solve it for 1, 2, 3 and 4 and look for a pattern. Then check why the pattern holds. Small cases also catch misreadings of the question.

### Step 4: The pigeonhole principle

The **pigeonhole principle**: if you put more than $n$ items into $n$ boxes, some box holds at least two. The trick is choosing the "boxes" — remainders, colours, categories — so that two items in the same box give the result you want.

### Step 5: Encode information cleverly

Puzzles about finding one odd item with few measurements usually want you to make each measurement carry more information — for example, taking *different numbers* of items from each group so that the result identifies which group is unusual.

### Step 6: Count the thing that's easy to count

For "how many" questions, count from the angle that's simplest: count the complement, count pairs instead of objects, or count by position. Trailing zeros in $n!$ (the product $1 \times 2 \times \cdots \times n$) are an example: each trailing zero needs a factor of 10, which is a 2 and a 5 — and 5s are scarcer, so just count factors of 5.

### Step 7: Pair things up

Many sums and counting puzzles collapse when you pair items that complement each other. To add $1 + 2 + \cdots + 100$, pair 1 with 100, 2 with 99, and so on: 50 pairs each summing to 101, so the total is $50 \times 101 = 5050$. The same idea proves that a number has an odd number of divisors only if it is a perfect square (divisors pair up as $d$ and $n/d$), and shows up in probability as symmetry: pair each outcome with its mirror image.

### Step 8: Recognize the technique quickly

When a new puzzle arrives, run through a short checklist in your head: Is there a process with repeated moves (invariant)? A final state given (work backwards)? A size parameter (small cases)? More objects than categories (pigeonhole)? A "find the odd one with few tests" setup (encoding)? A "how many" (count the easy way, or pair)? Naming the category out loud buys you thinking time and shows the interviewer a method.

Finally, **talk through your approach**. In interviews, a clear, structured attempt that gets stuck is worth more than a silent guess.

## Examples

### Example 1: An invariant in a bag of balls

A bag has 10 red and 11 blue balls. Repeatedly draw two balls: if they're the same colour, put back one blue ball; if different, put back one red ball. One ball remains. What colour is it?

Track the number of red balls. Two reds drawn: red count falls by 2. Two blues: red count unchanged. One of each: you remove one red and put one red back, so unchanged. The red count only ever changes by 2, so its parity is invariant. It starts even (10), so it can never be 1. The last ball is blue.

### Example 2: Working backwards

Algae on a pond doubles in area every day and covers the whole pond on day 30. On which day did it cover a quarter of the pond? Working backwards: half on day 29, a quarter on day 28.

### Example 3: Small cases

How many squares of all sizes are on an $8 \times 8$ chessboard? Small cases: a $1 \times 1$ board has 1; a $2 \times 2$ board has 4 small plus 1 large = 5. In general, a $k \times k$ square fits in $(9 - k)^2$ positions on an $8 \times 8$ board, so the total is $8^2 + 7^2 + \cdots + 1^2 = 204$.

## Problems

**Problem 1.** How many trailing zeros does $100!$ have?

**Problem 2.** The numbers 1, 2, …, 10 are written on a board. Repeatedly erase any two numbers $a$ and $b$ and write $|a - b|$ in their place, until one number remains. Can the final number be 0? Explain.

**Problem 3.** At a conference, some pairs of people shake hands. Prove that the number of people who shook an odd number of hands is even.

**Problem 4.** You have 10 stacks of 10 coins. Genuine coins weigh 10 g; one entire stack is counterfeit, with each coin weighing 11 g. With a single reading of a digital scale, how do you identify the counterfeit stack?

**Problem 5.** A $3 \times 3 \times 3$ cube is painted on the outside and then cut into 27 small cubes. How many small cubes have exactly two painted faces?

**Problem 6.** Prove that among any 6 integers, there are two whose difference is divisible by 5.

## Solutions

**Solution 1.** Count factors of 5 in $1 \times 2 \times \cdots \times 100$. Multiples of 5: $100/5 = 20$. Multiples of 25 contribute an extra 5 each: $100/25 = 4$. Multiples of 125: none. Total $20 + 4 = 24$ factors of 5, and there are more than enough 2s, so $100!$ ends in 24 zeros.

**Solution 2.** No. Replacing $a$ and $b$ by $|a - b|$ changes the sum by $a + b - |a - b|$, which equals twice the smaller of the two numbers — always even. So the parity of the sum is invariant. The starting sum is $1 + 2 + \cdots + 10 = 55$, which is odd, so the final number is odd and can't be 0.

**Solution 3.** Add up everyone's handshake counts. Each handshake is counted twice (once for each person), so the total is even. The people with an even count contribute an even amount. So the people with an odd count must also contribute an even amount in total — and a sum of odd numbers is even only if there's an even number of them.

**Solution 4.** Take 1 coin from stack 1, 2 from stack 2, …, 10 from stack 10: 55 coins in total. If all were genuine they'd weigh 550 g. Each counterfeit coin adds 1 g, so the excess weight equals the number of coins taken from the counterfeit stack — which is its stack number. A reading of 557 g means stack 7.

**Solution 5.** A small cube has exactly two painted faces when it sits on an edge of the big cube but not at a corner. A $3 \times 3 \times 3$ cube has 12 edges, each with $3 - 2 = 1$ non-corner cube, so the answer is 12. (For completeness: 8 corner cubes have three painted faces, $6 \times 1 = 6$ face-centre cubes have one, and 1 hidden centre cube has none; $8 + 12 + 6 + 1 = 27$ checks out.) For an $n \times n \times n$ cube the same argument gives $12(n - 2)$.

**Solution 6.** Use the remainders on division by 5 as boxes: there are 5 possible remainders (0, 1, 2, 3, 4). Six integers go into five boxes, so by the pigeonhole principle two share a remainder. Their difference then has remainder 0, i.e. it's divisible by 5.

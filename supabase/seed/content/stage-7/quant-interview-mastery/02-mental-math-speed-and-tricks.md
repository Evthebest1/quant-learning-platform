---
title: "Mental Math Speed and Tricks"
order: 2
est_minutes: 30
---

## Theory

Many trading firms open with a timed arithmetic test: dozens of multiplications, divisions, fractions and percentages in a few minutes, no calculator. Later rounds keep testing it implicitly: a market making game is impossible if computing an expected value takes you a minute. The good news is that fast mental math is mostly a small set of tricks plus daily practice. This lesson gives you the tricks, one at a time, each with a number first.

### Step 1: Break numbers into friendly pieces (distributivity)

Most mental multiplication is just the distributive law, $a(b + c) = ab + ac$, applied to split a hard number into easy ones.

Try $47 \times 12$. Split 12 into $10 + 2$: $47 \times 10 = 470$, $47 \times 2 = 94$, total $564$. Or split 47 into $50 - 3$: $50 \times 12 = 600$, $3 \times 12 = 36$, total $600 - 36 = 564$. Subtracting from a round number is often faster than adding pieces.

The habit to build: before computing, glance at both numbers and ask "which one is close to something round?"

### Step 2: Difference of squares for numbers around a midpoint

If two numbers sit symmetrically around a round number, use

$$(m - d)(m + d) = m^2 - d^2.$$

Example: $43 \times 47$. The midpoint is $m = 45$ and each is $d = 2$ away: $45^2 - 2^2 = 2025 - 4 = 2021$. For this to be fast you need squares up to about 30 memorised, and squares of multiples of 5 (below). Even when the numbers are not symmetric, you can often nudge them: $38 \times 43 = 38 \times 42 + 38 = (40^2 - 2^2) + 38 = 1596 + 38 = 1634$.

### Step 3: Squares, especially those ending in 5

For a number ending in 5, write it as $10a + 5$. Then

$$(10a + 5)^2 = 100a(a + 1) + 25.$$

In words: multiply the leading part by the next integer, then append 25. So $65^2$: $6 \times 7 = 42$, append 25, giving $4225$. And $7.5^2$ is the same digits scaled: $75^2 = 5625$, so $7.5^2 = 56.25$.

For squares near a round number use $(m + d)^2 = m^2 + 2md + d^2$. For example $52^2 = 2500 + 200 + 4 = 2704$.

### Step 4: Multiplying numbers near 100

For two numbers just below 100, write them as $100 - a$ and $100 - b$. Then

$$(100 - a)(100 - b) = 100(100 - a - b) + ab.$$

Example: $97 \times 94$. Here $a = 3$, $b = 6$. First part: $100 - 3 - 6 = 91$, so $9100$. Second part: $3 \times 6 = 18$. Total $9118$. The same idea works above 100: $104 \times 107 = 100(100 + 4 + 7) + 4 \times 7 = 11100 + 28 = 11128$.

### Step 5: Multiplying and dividing by 5, 25 and 125

Division by a power of two is easy; multiplication by 5, 25 or 125 is disguised division:

- $\times 5 = \times 10 \div 2$. So $86 \times 5 = 860 / 2 = 430$.
- $\times 25 = \times 100 \div 4$. So $48 \times 25 = 4800 / 4 = 1200$.
- $\times 125 = \times 1000 \div 8$. So $36 \times 125 = 36000 / 8 = 4500$.

Reverse it for division: dividing by 25 is multiplying by 4 and dividing by 100.

### Step 6: Percentages and the swap trick

Percentages are multiplications in disguise, and multiplication commutes, so

$$x\% \text{ of } y = y\% \text{ of } x.$$

That means $16\%$ of 25 equals $25\%$ of 16, which is 4. Also split percentages into easy pieces: $18\%$ of 350 is $10\%$ (35) plus $5\%$ (17.5) plus $3\%$ (10.5), total 63.

For small changes, use **basis points**: one basis point (bp) is 0.01%. A 25 bp move on a 2,000,000 position is $2{,}000{,}000 \times 0.0025 = 5{,}000$. You will hear bps constantly on any desk.

### Step 7: Memorise the fraction-to-decimal table

Interviewers love fractions because probabilities come out as fractions and you are then asked "roughly what's that as a percentage?". Memorise these:

| Fraction | Decimal | Fraction | Decimal |
|---|---|---|---|
| 1/6 | 0.1667 | 1/9 | 0.1111 |
| 1/7 | 0.142857 | 1/11 | 0.0909 |
| 1/8 | 0.125 | 1/12 | 0.0833 |

Two patterns extend the table for free. Sevenths cycle through the same six digits: $1/7 = 0.142857\ldots$, $2/7 = 0.285714\ldots$, $3/7 = 0.428571\ldots$. Ninths repeat their numerator: $5/9 = 0.5555\ldots$. Sixteenths are eighths halved: $1/16 = 0.0625$.

### Step 8: Estimation, square roots and compounding

Some questions only need two significant figures. Three tools cover most of them.

**Square roots by linear approximation.** Near a perfect square $n^2$, $\sqrt{n^2 + e} \approx n + \frac{e}{2n}$. For $\sqrt{50}$: $n = 7$, $e = 1$, so $\sqrt{50} \approx 7 + 1/14 \approx 7.07$ (true value 7.071). This is the first-order Taylor expansion from Stage 1's Taylor Series and Local Approximation.

**The rule of 72.** Money growing at $r\%$ per period doubles in roughly $72 / r$ periods. At 9% a year: about 8 years (true: $1.09^8 \approx 1.99$). It works because $\ln 2 \approx 0.693$ and 72 has many divisors.

**Small-rate compounding.** For small $r$, $(1 + r)^n \approx e^{nr}$. So $1.01^{70} \approx e^{0.7} \approx 2.01$, which is the rule of 72 again from the other side.

### Step 9: Accuracy habits

Speed without accuracy is worthless in a test with negative marking (see Lesson 1). Three habits:

- **Estimate first.** $47 \times 53$ must be near $50 \times 50 = 2500$. If you get 2941, you slipped a digit.
- **Check the last digit.** $7 \times 3$ ends in 1, so $47 \times 53$ must end in 1.
- **Check the magnitude of decimals.** $0.035 \times 2400$: $3.5\%$ of 2400 is $24 \times 3.5 = 84$.

Practise daily with a timer for 10 minutes. Improvement is fast for the first few weeks and then steady; consistency matters more than session length.

## Examples

### Example 1: A multiplication under time pressure

Question: "What's 64 times 56?"

**Model thought process.** "Both are 4 away from 60, so difference of squares: $60^2 - 4^2 = 3600 - 16 = 3584$. Last digit check: $4 \times 6 = 24$ ends in 4, matches. Answer 3584." Total time: a few seconds.

### Example 2: A trading-flavoured percentage

Question: "You hold 4,250 shares of a stock at 20 each, and it drops 1.8%. How much did you lose?"

**Model thought process.** "Position value is $4250 \times 20 = 85{,}000$. Then $1.8\%$ of 85,000: $1\%$ is 850, $0.8\%$ is 680, total 1,530." Say it as "about \$1,530". Sanity check: 2% would be 1,700, and 1.8% should be a bit less. Correct.

### Example 3: Chaining estimates

Question: "An investment grows 6% a year. Roughly what is it worth after 12 years per 1 invested? And what's the square root of that?"

**Model thought process.** "Rule of 72: $72 / 6 = 12$ years to double, so about 2.0. The square root of 2 is about 1.414." The exact value $1.06^{12} \approx 2.012$ confirms the estimate. Notice the second step used a memorised constant rather than a calculation; memorising $\sqrt{2} \approx 1.414$, $\sqrt{3} \approx 1.732$, $\ln 2 \approx 0.693$ and $e \approx 2.718$ pays off constantly.

## Problems

**Problem 1.** Compute $47 \times 53$ and $96 \times 93$ mentally, naming the trick you use for each.

**Problem 2.** Compute $85^2$ and $7.5^2$ using the trick for squares ending in 5.

**Problem 3.** Compute $18\%$ of 350 and $36\%$ of 25. For the second, use the swap trick.

**Problem 4.** Convert $3/16$ and $5/7$ to decimals to four decimal places, without long division.

**Problem 5.** Estimate $\sqrt{70}$ to two decimal places using the linear approximation, and say whether your estimate is above or below the true value and why.

**Problem 6.** A position of 2,400,000 moves 35 basis points against you. (a) What is the loss? (b) If this happened every day for 10 trading days in a row (compounding losses on the shrinking position), roughly what fraction of the position would remain? Estimate without a calculator.

## Solutions

**Solution 1.** $47 \times 53$: symmetric around 50, so $50^2 - 3^2 = 2500 - 9 = 2491$. $96 \times 93$: near 100 with $a = 4$, $b = 7$: $100(100 - 4 - 7) + 4 \times 7 = 8900 + 28 = 8928$.

**Solution 2.** $85^2$: $8 \times 9 = 72$, append 25: $7225$. $7.5^2$: for $75^2$, $7 \times 8 = 56$, append 25, so $75^2 = 5625$; move the decimal two places: $56.25$.

**Solution 3.** $18\%$ of 350: $10\%$ is 35, $8\%$ is 28, total 63. $36\%$ of 25 equals $25\%$ of 36, which is $36 / 4 = 9$.

**Solution 4.** $3/16 = 3 \times 0.0625 = 0.1875$. For sevenths, $5/7$ uses the cyclic digits 142857 starting at the digit that makes it just above 0.7: $5/7 = 0.714285\ldots$, so $0.7143$ to four places.

**Solution 5.** $64 = 8^2$ and $e = 6$: $\sqrt{70} \approx 8 + \frac{6}{16} = 8.375$, so about $8.38$. The true value is about $8.367$. The estimate is slightly **above** the truth because $\sqrt{x}$ is concave: its tangent line lies above the curve, so a linear (tangent) approximation always overestimates a square root.

**Solution 6.** (a) 35 bps is $0.35\% = 0.0035$. Loss: $2{,}400{,}000 \times 0.0035 = 8{,}400$ (in prose, \$8,400). (b) Remaining fraction is $(1 - 0.0035)^{10} \approx e^{-0.035} \approx 1 - 0.035 = 0.965$, so about 96.5\% remains. For small total moves, compounding barely matters: ten 0.35\% losses lose about 3.5\% in total (the exact value is $0.9965^{10} \approx 0.9655$).

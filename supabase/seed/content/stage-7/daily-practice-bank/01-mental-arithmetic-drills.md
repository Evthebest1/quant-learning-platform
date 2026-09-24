---
title: "Mental Arithmetic Drills"
order: 1
est_minutes: 20
---

## Theory

Trading interviews and online tests often include timed mental arithmetic: dozens of questions in a few minutes, no calculator. On a desk, the same skill lets you sanity-check a price or a P&L number in seconds. Speed comes from a small set of tricks practised until they're automatic. This drill set covers the core ones. Do the problems with a timer and no paper, then check.

### Step 1: Split numbers into easy pieces

Multiplication **distributes** over addition: $a \times (b + c) = a \times b + a \times c$. So break the awkward number into round parts.

- $7 \times 46 = 7 \times 40 + 7 \times 6 = 280 + 42 = 322$.
- $23 \times 19 = 23 \times 20 - 23 = 460 - 23 = 437$. Rounding *up* and subtracting (**compensation**) is often faster than adding.

### Step 2: Use squares and the difference of squares

Memorize squares up to at least $25^2$. Then use

$$(a - b)(a + b) = a^2 - b^2$$

for two numbers equally spaced around a round number. $38 \times 42$: the midpoint is 40 and the gap is 2, so $40^2 - 2^2 = 1600 - 4 = 1596$.

For squares near a round number, use $(a + b)^2 = a^2 + 2ab + b^2$: $52^2 = 2500 + 200 + 4 = 2704$. Numbers ending in 5 have a shortcut: $n5^2$ is $n(n+1)$ followed by 25, so $65^2$ is $6 \times 7 = 42$, then 25: 4225.

### Step 3: Replace ×5, ×25, ×125 with division

Since $5 = 10/2$, $25 = 100/4$ and $125 = 1000/8$:

- $5 \times 68 = 680 / 2 = 340$.
- $25 \times 36 = 3600 / 4 = 900$.
- $125 \times 56 = 56000 / 8 = 7000$.

### Step 4: Percentages can be swapped

$x\%$ of $y$ equals $y\%$ of $x$, because both are $xy/100$. So 18% of 50 is 50% of 18, which is 9. Look for the order that makes one side a friendly number.

For percentage changes, remember they don't simply add: up 10% then down 10% leaves you at $1.1 \times 0.9 = 0.99$, a 1% loss.

### Step 5: Know your fractions as decimals

Fast conversions save enormous time:

- Eighths: $1/8 = 0.125$, $3/8 = 0.375$, $5/8 = 0.625$, $7/8 = 0.875$.
- Sevenths: $1/7 = 0.142857\ldots$ and every other seventh uses the same six repeating digits, starting at a different point: $2/7 = 0.285714\ldots$, $3/7 = 0.428571\ldots$.
- Sixths and twelfths: $1/6 \approx 0.1667$, $1/12 \approx 0.0833$.
- Sixteenths: $1/16 = 0.0625$.

To divide by a decimal, scale both numbers until the divisor is whole: $4.8 / 0.06 = 480 / 6 = 80$.

### Step 6: Growth and roots — the finance shortcuts

- **Small compound growth**: $(1 + r)^n \approx 1 + nr$ for small $nr$, and a better estimate is $e^{nr}$. So $1.01^{10} \approx e^{0.1} \approx 1.105$ (true value 1.1046).
- **Rule of 72**: money growing at $r\%$ per year doubles in about $72 / r$ years.
- **Square roots for volatility**: $\sqrt{252} \approx 15.87$ (for annualizing daily numbers) and $\sqrt{12} \approx 3.46$ (monthly). For other roots, bracket between known squares: $\sqrt{40}$ is between 6 and 7, closer to 6 since $6.3^2 = 39.69$.

### Step 7: Always sanity-check the magnitude

Before saying an answer, check its size: $38 \times 212$ must be near $40 \times 200 = 8000$. The real answer, 8056, passes. An answer of 80,560 fails immediately. In timed tests, a quick magnitude check catches most slips.

## Examples

### Example 1: A mixed product

$68 \times 72$: the midpoint is 70, the gap is 2, so $70^2 - 2^2 = 4900 - 4 = 4896$. Magnitude check: about $70 \times 70 = 4900$. Correct.

### Example 2: A percentage chain

A stock rises 20% then falls 25%. Net: $1.2 \times 0.75 = 0.9$, a 10% loss. And 12% of 250 is 250% of 12 is 30 — or just $0.12 \times 250 = 30$.

### Example 3: A quick annualization

Daily volatility is 1.2%. Annual volatility is about $1.2\% \times 15.87 \approx 19\%$. Estimate: $1.2 \times 16 = 19.2$, then a little less because 15.87 is slightly under 16.

## Problems

**Problem 1.** Compute without writing anything down: (a) $46 \times 54$; (b) $98 \times 97$; (c) $35^2$; (d) $125 \times 48$.

**Problem 2.** Compute: (a) 16% of 75; (b) 1.5% of 840; (c) $0.35 \times 0.6$; (d) a price that rises 25% and then falls 20% — what is the net change?

**Problem 3.** Convert to decimals (to at least 4 decimal places): (a) $5/8$; (b) $3/7$; (c) $7/12$; (d) $1/40$.

**Problem 4.** Compute: (a) $3456 / 12$; (b) $7.2 / 0.009$; (c) $1000 / 7$ (to 3 decimal places); (d) $2.5 \times 0.004$.

**Problem 5.** (a) Compute $1.05^3$ exactly. (b) Estimate $1.02^{10}$. (c) Using the rule of 72, roughly how many years does it take money to double at 9% per year?

**Problem 6.** Estimate to 2 decimal places: (a) $\sqrt{50}$; (b) $\sqrt{252}$; (c) $\sqrt{0.0004}$; (d) the annual volatility of a strategy with monthly volatility 2.5%.

## Solutions

**Solution 1.** (a) Midpoint 50, gap 4: $2500 - 16 = 2484$. (b) $98 \times 97 = 98 \times 100 - 98 \times 3 = 9800 - 294 = 9506$. (c) $3 \times 4 = 12$, then 25: 1225. (d) $48000 / 8 = 6000$.

**Solution 2.** (a) Swap: 75% of 16 = 12. (b) 1% of 840 is 8.4, half of that is 4.2, total 12.6. (c) $35 \times 6 = 210$, and there are three decimal places in total, so 0.21. (d) $1.25 \times 0.8 = 1.0$ — no net change.

**Solution 3.** (a) 0.625. (b) 0.428571… ≈ 0.4286. (c) $7/12 = 0.5 + 1/12 \approx 0.5 + 0.0833 = 0.5833$. (d) $1/40 = 0.25/10 = 0.025$.

**Solution 4.** (a) $3456 / 12 = 288$ (since $12 \times 288 = 3456$; check: $12 \times 300 = 3600$, minus $12 \times 12 = 144$). (b) $7200 / 9 = 800$. (c) $1000/7 = 142.857$ (repeating 142857). (d) $2.5 \times 4 = 10$, and there are four decimal places in total, so 0.01.

**Solution 5.** (a) $1.05^2 = 1.1025$; $1.1025 \times 1.05 = 1.1025 + 0.055125 = 1.157625$. (b) $e^{0.2} \approx 1.221$; the true value is about 1.219 (the $e^{nr}$ estimate is slightly high because $\ln 1.02 \approx 0.0198$, not 0.02). (c) $72 / 9 = 8$ years (the exact answer is about 8.04).

**Solution 6.** (a) $7^2 = 49$, so a bit above 7; $7.07^2 \approx 49.98$, so about 7.07. (b) $16^2 = 256$, so a bit under 16; about 15.87. (c) $0.02^2 = 0.0004$, so exactly 0.02. (d) $2.5\% \times \sqrt{12} \approx 2.5 \times 3.46 \approx 8.66\%$.

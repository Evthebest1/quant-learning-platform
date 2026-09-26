---
title: "Estimation and Fermi Drills"
order: 4
est_minutes: 25
---

## Theory

A **Fermi problem** asks for a rough numerical estimate of something you can't look up in the moment: "How many coffees are sold in Paris each day?" or "How much disk space does a year of tick data take?" Interviewers use them to see how you structure an unknown, and desks use the same skill to sanity-check sizes, capacities and costs. The goal is the right **order of magnitude** (the right power of ten), reached through transparent reasoning.

### Step 1: Decompose into factors you can estimate

Break the unknown into a product of quantities you have a feel for. "Coffees per day in Paris" becomes

(people in Paris on a typical day) × (fraction who buy a coffee) × (coffees each).

Each factor is easier to guess than the total, and errors in different factors partly cancel.

### Step 2: Anchor on a few numbers you know

Memorize a handful of reference values and build from them:

- World population: about 8 billion. France: about 68 million. Paris (city proper): about 2 million.
- Seconds in a day: 86,400. Seconds in a year: about $3.15 \times 10^7$ (a handy memory aid: roughly $\pi \times 10^7$).
- Trading days in a year: about 252. Hours in a regular US stock trading day: 6.5.
- A byte stores one character; a double-precision number takes 8 bytes.

### Step 3: Use round numbers and powers of ten

Keep arithmetic trivial: 68 million becomes 70 million, 252 becomes 250. Write numbers in scientific notation so multiplication becomes adding exponents: $3 \times 10^6 \times 2 \times 10^2 = 6 \times 10^8$.

### Step 4: Bound it, then take the geometric mean

When you truly don't know a factor, give a lower and upper bound you're confident about, then use their **geometric mean** $\sqrt{L \times U}$ rather than the ordinary average. For bounds of 10 and 1,000, the geometric mean is 100 (the ordinary average, 505, is dominated by the upper bound). The geometric mean is the natural middle when you're uncertain by *factors*, not by fixed amounts.

### Step 5: State assumptions and sanity-check

Say every assumption out loud, so the interviewer can follow and correct you. Then check the answer against something you know from a different angle: does the implied number per person, per shop or per second make sense? If an estimate implies every Parisian drinks 20 coffees a day, a factor is off.

### Step 6: Give a range and say what would change it

End with a point estimate and a range ("about 2 million, likely between 1 and 4 million"), plus the assumption your answer is most sensitive to. That last part shows you understand where the uncertainty lives.

### Step 7: Know how errors combine

If your estimate is a product of several factors, each off by some *factor* (say, too high or too low by up to 2 times), the errors don't simply add up to disaster. Some factors will be too high and others too low, and they partly cancel. That is why a chain of four or five rough guesses often lands within a factor of 2 or 3 of the truth — good enough for most decisions. The exception is a single factor you're wildly unsure about (off by 10 times or more): that one dominates, so spend your thinking time there, or find a second route to it.

### Step 8: Why this matters on a desk

Traders use Fermi reasoning constantly: "How big could this order be relative to daily volume? Roughly what capacity does this strategy have before our trading moves the price? Is this P&L number plausible given our position size?" An estimate within a factor of 2 in thirty seconds often beats an exact answer in an hour. In market-making interview games (see Quant Interview Mastery), your first quote on an unknown quantity is exactly a Fermi estimate with a range around it.

## Examples

### Example 1: Haircuts per day in France

Population about 68 million. Suppose roughly 80% of people get professional haircuts, about once every 6 weeks (42 days). Haircuts per day: $68 \times 10^6 \times 0.8 / 42 \approx 1.3$ million. Sanity check: with, say, 80,000–100,000 salons, that's about 13–16 cuts per salon per day — plausible. Most sensitive assumption: the haircut frequency.

### Example 2: A geometric-mean bound

How many emails does a typical office worker receive per day? Confident bounds: at least 10, at most 250. Geometric mean: $\sqrt{10 \times 250} = \sqrt{2500} = 50$. A reasonable point estimate, with the range stated.

### Example 3: Storage for one-minute bars

You want one-minute price bars (open, high, low, close, volume: 5 numbers) for 500 US stocks. A regular trading day of 6.5 hours has 390 minutes. Storage per day: $500 \times 390 \times 5 \times 8 = 7.8 \times 10^6$ bytes, about 7.8 MB. Per year: $7.8 \text{ MB} \times 252 \approx 2$ GB. Small enough for a laptop — which tells you minute bars are cheap, and tick data (Problem 2) is where storage gets serious.

## Problems

**Problem 1.** Estimate the number of coffees bought from cafés and bakeries in Paris on a typical weekday. Show your decomposition.

**Problem 2.** Estimate the storage needed for one year of top-of-book quote updates (best bid and ask changes) for 500 liquid US stocks. Assume a busy stock averages 200,000 quote updates per day and each update takes about 30 bytes.

**Problem 3.** Estimate the number of smartphones sold in France per year.

**Problem 4.** Use the geometric mean to give a point estimate for: (a) a quantity you're confident lies between 10,000 and 1,000,000; (b) a quantity between 2 and 200. Why not use the ordinary average?

**Problem 5.** Estimate the number of times a human heart beats in an 80-year lifetime.

**Problem 6.** A market maker captures on average 0.5 basis points (0.005%) of the value of every share it trades, and trades 1 billion dollars of stock per day. Estimate its gross annual trading revenue. Then name two things that would make the true figure lower.

## Solutions

**Solution 1.** People in Paris on a weekday: about 2 million residents plus about 1 million commuters and tourists, so about 3 million. Fraction who buy at least one coffee out: maybe 40%. Coffees each for buyers: about 1.5. Estimate: $3 \times 10^6 \times 0.4 \times 1.5 = 1.8$ million per day, range perhaps 1–3 million. Sanity check: with roughly 10,000–15,000 cafés, bars and bakeries, that's about 120–180 coffees each per day — plausible for a busy counter. Most sensitive: the fraction buying coffee.

**Solution 2.** Per day: $500 \times 200000 \times 30 = 3 \times 10^9$ bytes, about 3 GB. Per year: $3 \text{ GB} \times 252 \approx 756$ GB, about 0.75 TB. Liquid names can have many more updates than the average, and full order-book data (every level, every order) is far larger — so tick-level research quickly needs serious storage (see Financial Data Engineering).

**Solution 3.** Population about 68 million; suppose about 85% own a smartphone and replace it about every 3 years. Sales per year: $68 \times 10^6 \times 0.85 / 3 \approx 19$ million. A range of 15–25 million is reasonable. Most sensitive: the replacement cycle (2 years would give about 29 million).

**Solution 4.** (a) $\sqrt{10^4 \times 10^6} = \sqrt{10^{10}} = 10^5 = 100{,}000$. (b) $\sqrt{2 \times 200} = \sqrt{400} = 20$. The ordinary averages (505,000 and 101) sit almost at the upper bound.

![Log-scale number line from 10,000 to 1,000,000: the geometric mean 100,000 sits exactly halfway, the ordinary average 505,000 sits near the upper end](/diagrams/stage-7/daily-practice-bank/04-geometric-mean-log-scale.svg)

When uncertainty is multiplicative ("within a factor of 10 either way"), the geometric mean is the middle on a log scale, and it's equally likely to be too high or too low by the same *factor*.

**Solution 5.** Resting heart rate about 70 beats per minute. Minutes in a year: $60 \times 24 \times 365 = 525{,}600$. Lifetime: $70 \times 525600 \times 80 \approx 2.9 \times 10^9$ — about 3 billion beats. (Exercise raises the rate for some hours, but only modestly changes the total.)

**Solution 6.** Daily: $10^9 \times 0.00005 = 50{,}000$ dollars. Annual: $50000 \times 252 = 12.6$ million dollars gross. It would be lower because of (1) **adverse selection** — trading against better-informed counterparties, so prices move against the market maker after fills (see Market Making Mechanics); (2) exchange fees, clearing costs and technology costs; and also hedging costs and inventory losses in volatile markets.

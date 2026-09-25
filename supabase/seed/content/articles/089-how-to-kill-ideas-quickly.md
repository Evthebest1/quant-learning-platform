---
title: "How to Kill Ideas Quickly"
topic_tag: "research"
---

The most productive researchers are not the ones with the best ideas. They are the ones who discard bad ideas fastest. Most trading ideas do not work, and that is not a failure of creativity; it is the base rate. If one idea in twenty survives serious testing, then the speed at which you reject the other nineteen decides how many good ones you find in a year. This article is about building a deliberate, cheap filter that kills ideas early, without killing too many good ones along the way.

## The arithmetic of a research funnel

Suppose you have 100 ideas, and 5 of them are genuinely good. A full, careful test (clean data, realistic costs, walk-forward validation, write-up) takes about two weeks, or 10 working days.

**Without a filter:** you test all 100. That is 1,000 working days, roughly 200 working weeks. Four years to find 5 ideas.

**With a one-day filter:** before any full test, you spend one day on a quick screen. Say the screen lets through 80% of good ideas and 20% of bad ones.

- Good ideas passing: $0.8 \times 5 = 4$
- Bad ideas passing: $0.2 \times 95 = 19$
- Screening cost: 100 days
- Full tests: $23 \times 10 = 230$ days
- Total: 330 days, about 66 working weeks

You find 4 of the 5 good ideas in about a third of the time. You lost one good idea to the filter, and that is fine: in the time saved you can generate and screen another 200 ideas. A funnel that occasionally discards a winner beats one that never does but moves at a crawl.

The lesson is not "be sloppy." It is that the first test should be cheap and aimed at the most common reasons ideas fail.

## Kill tests, in rough order of cost

**1. The story test (ten minutes).** Who is on the other side of this trade, and why are they willing to lose to you? Plausible answers include: someone paying for immediacy, someone forced to trade by rules or mandates, someone reacting slowly to information, or someone being paid a risk premium you are willing to bear. If the only answer is "the pattern was in the data," the idea is not dead, but it starts with a heavy penalty.

**2. The napkin cost test (thirty minutes).** Estimate the gross edge per trade and the cost per trade before writing code. If a mean-reversion idea expects 4 basis points per trade in a stock with a 10 basis point spread, it is dead unless you can earn the spread rather than pay it. This single test kills a large share of short-horizon ideas.

**3. The crude signal test (a few hours).** Build the simplest possible version: a sort into five buckets, average forward returns per bucket, no optimization. You are looking for a roughly monotonic pattern with the right sign. If the most extreme bucket shows the effect but the middle buckets are random, be suspicious. If the sign is wrong, stop.

**4. The significance napkin (minutes, once you have a Sharpe).** A useful approximation is that the t-statistic of a strategy's mean return is about its annual Sharpe ratio times the square root of the number of years:

$$t \approx \text{SR} \times \sqrt{T}$$

A crude test showing a Sharpe of 0.5 over 4 years gives $t \approx 0.5 \times 2 = 1.0$. That is indistinguishable from noise, and it is *before* costs and before accounting for how many things you tried. A Sharpe of 1.0 over the same 4 years gives $t \approx 2.0$, which is just about worth a closer look. If the crude version cannot clear a low bar, the polished version will not clear a higher one.

**5. The robustness poke (a few hours).** Change the obvious parameters a little. Shift the lookback from 20 days to 15 and 25. Split the sample in half. Drop the largest 5% of stocks, then the smallest. Real effects bend; fake ones break. If the result lives in one parameter setting or one year, kill it.

Only ideas that survive all five earn the full two-week treatment.

## Write the kill criteria before you look

The biggest obstacle to killing ideas is not technique; it is attachment. After a day of work, you will want the idea to live, and you will find reasons to try one more variant. The defence is to decide in advance what would count as failure.

Before running the crude test, write in your research log something like:

> "Kill if: top-minus-bottom quintile spread is under 10 basis points per month, or the sign flips in either half of the sample, or estimated costs exceed half of the gross spread."

Then honour it. If you break your own rule, write down that you broke it and why. Over time this record shows you how often your rescues turn into real strategies. For most people, the answer is rarely.

## Keep a graveyard

Killed ideas are not wasted. Keep a short entry for each one: the hypothesis, the test that killed it, and the key numbers. This does three things:

- It stops you, or a teammate, from re-testing the same idea in six months under a different name.
- It gives an honest count of how many ideas you tried, which matters for judging whether your eventual winner is real or just the best of many lucky draws.
- Sometimes a dead idea becomes useful later, for example as a conditioning variable for a different signal, or because costs in that market fell.

## Common mistakes

- **Polishing before screening.** Spending a week on clean data pipelines for an idea that a napkin cost test would have killed in thirty minutes.
- **Screening on the holdout.** Your quick tests should use only the research sample. If you screen on the data you plan to validate on, the validation is already contaminated.
- **Moving the goalposts.** "It fails on the whole sample, but works after 2015 in mid-caps" is how most false discoveries are born.
- **Killing on one bad year.** A single weak year is normal even for a good strategy. Kill on structural failures (wrong sign, costs exceed edge, fragile parameters), not on ordinary noise.

## Where AI tools help and where they hurt

Code assistants and language models make it very cheap to generate ideas and to write the crude version of a test. That is useful: it shortens steps 3 to 5. It also makes it very cheap to try a hundred variations, which inflates the number of trials and makes lucky results more likely. Faster tools make disciplined kill criteria and an honest graveyard *more* important, not less.

## Takeaways

- Most ideas fail; research speed is mostly about how fast you reject them.
- In the example, a one-day screen found 4 of 5 good ideas in 66 weeks instead of 5 in 200.
- Order kill tests from cheapest to most expensive: story, napkin costs, crude sort, t-stat check, robustness poke.
- $t \approx \text{SR} \times \sqrt{T}$: a Sharpe of 0.5 over 4 years is noise.
- Write kill criteria before looking, keep a graveyard of dead ideas, and count every trial.

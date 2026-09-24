---
title: "Multiple Testing and the P-Hacking Trap"
topic_tag: "math-stats"
---

Test one trading idea and find it "statistically significant" at the 5% level, and you have modest evidence it works. Test a hundred ideas and find five significant ones, and you have almost no evidence of anything. That is the core of the **multiple testing problem**, and it is the single biggest reason backtests look better than live trading. The quant research process is, in large part, a set of defenses against it.

## What a p-value actually promises

A **p-value** answers a narrow question: if the strategy truly had zero edge, how likely would it be to see a result at least this good by chance? A p-value below 0.05 means "fewer than 5% of zero-edge strategies would look this good."

Notice what that guarantee covers: *one* test. It says that if you test a single useless strategy, you'll be fooled at most 5% of the time. It says nothing about what happens when you test many.

## The arithmetic of trying many things

Suppose you test $m$ strategies that all have zero edge, each at the 5% level, and the tests are independent. The chance that *at least one* looks significant is

$$
P(\text{at least one false positive}) = 1 - 0.95^{m}.
$$

- $m = 1$: 5%.
- $m = 20$: about 64%.
- $m = 100$: about 99.4%.

Test a hundred worthless ideas and you are virtually guaranteed a "discovery." On average you'll find five.

A simulation makes this concrete. Generate 200 hypothetical strategies whose daily returns are pure noise (zero mean, 1% daily volatility) over five years. In one run, 11 of the 200 passed a 5% significance test (about 10 expected), and the best of them showed an annualized Sharpe ratio of about 1.1. None of them had any edge. If you only showed someone that best strategy's equity curve, it would look convincing.

## P-hacking: multiple testing in disguise

Most researchers don't consciously test 200 strategies. They test one idea, then tweak it:

- Try a 10-day lookback, then 20, then 50.
- Add a volatility filter. Remove it. Try a different one.
- Exclude a "weird" period, like a crash, "because it was unusual."
- Switch from daily to weekly rebalancing.
- Try the idea on a different universe of stocks.

Each tweak is another test. Keep the version that looks best, and you've run a multiple-testing experiment without counting the tests. This is **p-hacking** (also called data snooping or the garden of forking paths). It's dangerous precisely because each individual step feels reasonable.

The effective number of tests is not the number of backtests you ran on purpose. It's the number of paths you *could* have taken and would have accepted had they looked good.

## Adjusting for the number of tests

Several corrections exist. Two are worth knowing.

**Bonferroni correction.** To keep the chance of any false positive across $m$ tests at 5%, require each test to pass at level $0.05/m$. For $m = 100$, that's 0.0005, which corresponds to a t-statistic of about 3.5 instead of the usual 1.96. Simple and strict; it can be too conservative when tests are correlated (similar strategy variants often are).

**False discovery rate (FDR).** Instead of avoiding any false positive, control the *fraction* of your discoveries that are false. The Benjamini-Hochberg procedure does this. It's more forgiving when you're screening many ideas and expect some to be real.

Here's why FDR thinking matters even without formal corrections. Suppose (hypothetically) you test 100 ideas, of which 10 have real edge. Your tests detect a real edge 80% of the time (their power) and falsely flag 5% of the dead ones:

- True discoveries: $10 \times 0.8 = 8$.
- False discoveries: $90 \times 0.05 = 4.5$.

Over a third of your "significant" results, $4.5 / 12.5 = 36\%$, are false. And that's with a generous assumption that 10% of ideas work. In reality the share is probably lower, which pushes the false fraction higher. This is the same base-rate logic as in the Bayesian updating article, applied to research.

Some academic researchers have argued that, given how many factors have been tested in finance, a new one should clear a t-statistic of roughly 3 rather than 2 to be taken seriously. That's a reasonable default for your own research too.

## Defenses that work

1. **Log every test.** Keep a research journal recording every variant you tried, including failures. You can't correct for tests you don't count.
2. **Hold out data you never touch.** Reserve a final out-of-sample period and use it once, at the end. If you peek and tweak, it stops being out-of-sample.
3. **Start from an economic reason.** Ideas with a clear explanation for *why* the edge exists (someone is forced to trade, someone is paid to take a risk) are less likely to be flukes than patterns found by searching.
4. **Prefer robust over optimal.** If a 20-day lookback works but 15 and 25 don't, the result is probably noise. Real effects usually degrade gracefully across nearby parameters.
5. **Raise the bar.** Demand higher t-statistics when you've searched a lot, or use explicit corrections like the deflated Sharpe ratio, covered in the backtesting and strategy evaluation module.
6. **Paper trade before capital.** Live performance is the one test you can't overfit in advance.

## Takeaways

- A 5% significance level controls false positives for one test, not for many.
- Test 100 zero-edge strategies and you'll almost surely find several "significant" ones; the best can show a Sharpe above 1.
- Parameter tweaking, filters, and sample exclusions are hidden tests; this is p-hacking.
- Bonferroni and false discovery rate methods correct for multiple tests; a t-statistic near 3 is a sensible bar after searching.
- Log every test, protect a true holdout set, and favor ideas with economic reasons and robust parameters.

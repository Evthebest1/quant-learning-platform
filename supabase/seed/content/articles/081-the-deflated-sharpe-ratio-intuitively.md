---
title: "The Deflated Sharpe Ratio, Intuitively"
topic_tag: "research"
---

You have just finished a research sprint. Your best strategy shows a Sharpe ratio of 1.2 over five years of monthly data. Is that good? The honest answer is: it depends on how many strategies you tried to find it. The **deflated Sharpe ratio**, introduced by David Bailey and Marcos López de Prado, is a way of turning that intuition into a number. You do not need to memorise the formula to use the idea, and the idea is what changes your behaviour as a researcher.

## The problem: the best of many is biased upward

Start with a thought experiment. You have a coin, and you want to know whether it is biased towards heads. Flip it 20 times and get 14 heads. Suspicious, but plausible for a fair coin.

Now take 100 fair coins, flip each 20 times, and pick the one with the most heads. That winner will very likely show 14 or more heads, even though every coin is fair. The "evidence" for bias came entirely from the act of choosing the best.

Strategies work the same way. A Sharpe ratio measured from a finite sample is a noisy estimate of the true Sharpe. When you pick the best of many noisy estimates, you systematically pick one whose noise happened to be positive. The measured number overstates the truth, and the more candidates you had, the bigger the overstatement.

## Step 1: How noisy is a Sharpe ratio?

For returns that are roughly normal, the standard error of an annualised Sharpe ratio estimated over $T$ years is approximately

$$SE \approx \sqrt{\frac{1 + SR^2/2}{T}}$$

For a strategy with no edge ($SR = 0$) and $T = 5$ years, that is $\sqrt{1/5} \approx 0.45$. In plain words: a strategy with zero true skill will show an annual Sharpe anywhere from about $-0.9$ to $+0.9$ over five years, just from luck, about 95% of the time.

That is already sobering. Five years sounds like a lot of data. For estimating a Sharpe ratio, it is not.

## Step 2: The expected best of N lucky draws

If you test $N$ independent strategies that all have zero true Sharpe, their measured Sharpes look like $N$ draws from a distribution centred on zero with a spread of 0.45. The question becomes: how big is the *largest* of $N$ such draws, on average?

For a standard normal distribution, the expected maximum of $N$ draws grows slowly with $N$:

| Trials $N$ | Expected max (standard units) | Expected best Sharpe, 5 yrs |
|---|---|---|
| 10 | 1.54 | 0.69 |
| 50 | 2.25 | 1.01 |
| 100 | 2.51 | 1.12 |
| 1000 | 3.24 | 1.45 |

The last column is the second column times 0.45. So if you tried 100 independent ideas with no edge at all, you should *expect* your best one to show a Sharpe of about 1.1. Your 1.2 no longer looks impressive. It looks like roughly what luck delivers.

Notice the growth is slow (roughly like $\sqrt{2 \ln N}$). Going from 100 to 1000 trials only lifts the expected best from 1.12 to 1.45. That is why a moderately large number of trials is already enough to make mediocre results look strong, while truly great results remain hard to fake.

## Step 3: Raise the bar, then ask the question again

The deflated Sharpe ratio replaces the question "Is my Sharpe greater than zero?" with "Is my Sharpe greater than what the best of my $N$ trials would show by luck?"

Formally, it computes the probability that the true Sharpe exceeds a benchmark $SR_0$, where $SR_0$ is the expected maximum from Step 2. It also corrects for how many observations you have and for non-normal returns (skewness and fat tails make Sharpe estimates noisier, so they widen the bar further).

Let us run our example with 60 monthly observations and normal returns:

- **Against a benchmark of zero** (pretending you only tried one strategy): the probability the true Sharpe is positive comes out around 99.5%. Looks like a sure thing.
- **Against a benchmark of 1.12** (you actually tried 100): the probability drops to about 57%. That is barely better than a coin flip.

Same equity curve, same returns, completely different conclusion. The only thing that changed was admitting how many things you tried.

## What counts as a "trial"?

This is where honesty gets hard. A trial is any variant you evaluated and could have chosen instead: every lookback window, every threshold, every universe filter, every "let me just try excluding financials." If you ran a grid of 5 lookbacks by 4 holding periods by 3 universes, that is 60 trials, even if it felt like "one idea."

Trials are rarely fully independent. Twenty lookback windows from 10 to 30 days produce highly correlated results, so they count for less than 20 independent draws. The practical approach used in the literature is to cluster correlated trials and count the clusters as the effective $N$. You do not need precision here. Being off by a factor of two in $N$ moves the bar only a little, because of that slow $\sqrt{\ln N}$ growth. Being off by pretending $N = 1$ moves it enormously.

## How this changes your research habits

The deflated Sharpe ratio is less a formula than a discipline:

1. **Log every trial.** You cannot deflate by a number you did not record. An experiment log (see the article on research hygiene) makes this automatic.
2. **Decide the search space up front.** Fixing, say, three reasonable lookbacks before looking at results keeps $N$ small and your bar low.
3. **Prefer longer samples.** Doubling $T$ from 5 to 10 years cuts the noise from 0.45 to about 0.32, which shrinks the luck benchmark proportionally.
4. **Be suspicious of your own excitement.** The moment you find something great after a long search is exactly the moment the bias is largest.

This builds directly on the hypothesis-testing ideas in Statistics & Inference and on the multiple-testing discussion in Backtesting & Strategy Evaluation. The deflated Sharpe is simply multiple-testing correction applied to the metric quants care about most.

## Takeaways

- A measured Sharpe ratio is noisy: with 5 years of data, a no-edge strategy's Sharpe has a standard error around 0.45.
- The best of $N$ no-edge strategies has an expected Sharpe that grows like $\sqrt{2 \ln N}$; for 100 trials over 5 years, about 1.1.
- The deflated Sharpe ratio tests your result against that luck benchmark instead of against zero.
- In the example, the same Sharpe of 1.2 went from 99.5% confidence to 57% once 100 trials were admitted.
- Log every trial, fix the search space in advance, and use as much history as you can.

---
title: "Base Rates and Bayesian Updating for Trading Signals"
topic_tag: "math-stats"
---

You build a signal that flags stocks about to make a big move. You test it: when a big move is coming, the signal fires 90% of the time. When no big move is coming, it fires only 5% of the time. That sounds like an excellent signal. So when it fires, what is the chance a big move is actually coming? Most people say something close to 90%. The real answer, with realistic assumptions, can be closer to 27%. The missing ingredient is the **base rate**, and ignoring it is one of the most common reasoning errors in trading.

## The three numbers that matter

To turn a signal into a probability, you need three quantities:

- **Base rate** (or prior), $P(M)$: how often the event happens at all, before you look at the signal.
- **Hit rate** (sensitivity), $P(S \mid M)$: how often the signal fires when the event is real.
- **False positive rate**, $P(S \mid \text{not } M)$: how often the signal fires when the event is not coming.

What you actually want is $P(M \mid S)$: the probability the event is real *given* the signal fired. Bayes' theorem connects them:

$$
P(M \mid S) = \frac{P(S \mid M)\,P(M)}{P(S \mid M)\,P(M) + P(S \mid \text{not } M)\,P(\text{not } M)}.
$$

## Counting instead of formulas

The formula is easier to understand with counts. Suppose (hypothetically) big moves happen on 2% of stock-days. Imagine 1,000 stock-days:

- 20 have a big move coming. The signal fires on 90% of those: **18 true alarms**.
- 980 have no big move coming. The signal fires on 5% of those: **49 false alarms**.

The signal fired 18 + 49 = 67 times. Only 18 of those were real:

$$
P(M \mid S) = \frac{18}{67} \approx 0.27.
$$

A signal that is "90% accurate" is right only about 27% of the time when it fires. The false positive rate of 5% sounded small, but it applies to a huge pool of ordinary days, so false alarms outnumber real ones nearly three to one.

This is the **base-rate fallacy**: judging the meaning of evidence without considering how rare the thing you're looking for is. The rarer the event, the more false alarms dominate.

## How each input changes the answer

Using the same hit rate of 90%:

| Base rate | False positive rate | $P(M \mid S)$ |
|---|---|---|
| 2% | 5% | about 27% |
| 20% | 5% | about 82% |
| 2% | 1% | about 65% |

Two lessons jump out:

1. **Rare events need extremely clean signals.** When the base rate is low, the false positive rate matters far more than the hit rate. Cutting false positives from 5% to 1% more than doubles the signal's usefulness.
2. **The same signal means different things in different contexts.** A signal applied to a pre-filtered universe where big moves are common (say, stocks reporting earnings tomorrow) is much more reliable than the same signal run on everything.

## Updating with more evidence

Bayes' theorem chains naturally. Today's posterior becomes tomorrow's prior. Suppose a second, *independent* signal with the same 90% hit rate and 5% false positive rate also fires. Start from the 27% you just computed:

$$
P(M \mid S_1, S_2) = \frac{0.9 \times 0.269}{0.9 \times 0.269 + 0.05 \times 0.731} \approx 0.87.
$$

Two independent confirmations take you from 2% to 27% to 87%. That's the power of combining evidence, and it's the logic behind combining several weak alphas into one stronger forecast (see the statistical arbitrage and signals module).

The catch is the word *independent*. If the second signal is built from similar data or the same idea, it adds much less than this calculation suggests. Treating correlated signals as independent is a quick way to become overconfident.

## Where base rates show up in trading

**Backtest results.** "This pattern preceded 8 of the last 10 crashes." How often did it appear when *no* crash followed? Crashes are rare, so the pattern may fire constantly in normal times.

**News and tips.** An analyst who has "called" several big moves is less impressive if they make bold calls every week.

**Research ideas.** Most strategy ideas don't work. If only a small fraction of tested ideas have real edge, then even a backtest that passes a significance test has a surprisingly high chance of being a false discovery. This is base-rate reasoning applied to research itself, and it connects directly to multiple testing.

**Classification models.** An ML model predicting rare events (defaults, fraud, jumps) with high "accuracy" can be nearly useless if it's evaluated without regard to the base rate. Precision, which is exactly $P(M \mid S)$, is the number to look at. The machine learning for trading module covers these metrics.

## A practical routine

1. Before trusting a signal, write down the base rate of the event in the universe you'll trade.
2. Measure the false positive rate, not just the hit rate. Most people only check the hit rate.
3. Convert to counts on a round number like 1,000 cases. It makes the arithmetic and the intuition obvious.
4. Ask whether additional signals are genuinely independent before combining them.
5. Remember that the probability is only half the story. A 27% chance of a big move can still be a great trade if the payoff when right is large compared with the loss when wrong.

## Takeaways

- A signal's hit rate is not the probability that it's right when it fires; that requires the base rate and the false positive rate.
- With a 2% base rate, a 90% hit rate, and a 5% false positive rate, only about 27% of alarms are real.
- For rare events, reducing false positives matters much more than raising the hit rate.
- Bayesian updating chains: independent confirmations raise the probability quickly, but correlated signals add far less.
- Count cases out of 1,000 to make base-rate reasoning intuitive.

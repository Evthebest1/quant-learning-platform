---
title: "Running ML in Production: Monitoring and Drift"
topic_tag: "ai-ml"
---

Most ML courses end when the model is trained and validated. In trading, that is roughly where the hard part begins. A deployed model runs every day on fresh data, feeds real orders, and can fail in ways the backtest never showed: a data feed goes stale, a vendor changes a field, the market shifts into conditions the model never saw. Some of these failures are loud. The dangerous ones are quiet, and the model keeps producing plausible-looking predictions while it loses money. This article covers what to monitor, how to tell drift from bad luck, and what a sensible response looks like.

## Three layers to monitor

Think of monitoring in three layers, from fastest to slowest to give a verdict.

**1. Inputs (minutes to days).** Are the features the model receives the same kind of features it was trained on? Checks include missing values, stale timestamps, values outside historical ranges, sudden changes in how many stocks have data, and shifts in each feature's distribution.

**2. Outputs (days to weeks).** Do the predictions look like they used to? Check the distribution of predictions, the number of long and short positions, portfolio turnover, and exposures to the market and major factors. A model that normally turns over 20% of its book per day and suddenly turns over 60% has changed behaviour, whatever the reason.

**3. Performance (months).** Is the model still predicting returns? This is what you ultimately care about, and it is the slowest to measure.

The ordering matters. Most real incidents show up in layers 1 and 2 long before layer 3 could detect them.

## Measuring input drift: a worked example

A common, simple drift metric is the population stability index (PSI). Divide a feature's values into bins using its training distribution, then compare the share of recent observations in each bin with the share in training:

$$\text{PSI} = \sum_{i} (a_i - e_i) \ln\left(\frac{a_i}{e_i}\right)$$

where $e_i$ is the expected (training) share in bin $i$ and $a_i$ is the actual (recent) share.

Suppose a volatility feature was split into four bins with 25% of training data each. Over the last month, the shares are 10%, 20%, 30%, and 40%: the market has become more volatile. The contributions are:

| Bin | Expected | Actual | Contribution |
|---|---|---|---|
| 1 | 0.25 | 0.10 | 0.137 |
| 2 | 0.25 | 0.20 | 0.011 |
| 3 | 0.25 | 0.30 | 0.009 |
| 4 | 0.25 | 0.40 | 0.071 |

The total PSI is about 0.23. A common rule of thumb reads a PSI under 0.1 as stable, 0.1 to 0.25 as a moderate shift worth investigating, and above 0.25 as a major shift. This feature is close to the top of the moderate range. That does not mean the model is broken; it means the model is now operating in a part of feature space it saw less of in training, and its predictions there deserve less trust.

## Measuring performance: the patience problem

Suppose your model has a true average daily information coefficient (IC, the cross-sectional correlation between predictions and next-day returns) of 0.03, and the daily IC fluctuates with a standard deviation of 0.15. How long before you can tell, from live data, that the model is working?

After $n$ days, the standard error of the average IC is $0.15/\sqrt{n}$. For the average to sit two standard errors above zero, you need

$$\frac{0.03}{0.15/\sqrt{n}} \geq 2 \quad \Rightarrow \quad n \geq \left(\frac{2 \times 0.15}{0.03}\right)^2 = 100$$

About 100 trading days, nearly five months, just to confirm a healthy model is better than nothing. Detecting that it has *weakened* from 0.03 to, say, 0.015 takes considerably longer. After 60 days, the standard error is about 0.019, bigger than the effect you are trying to measure.

The lesson: performance monitoring alone cannot catch problems quickly. By the time live P&L proves a model is broken, it has been broken for months. Input and output monitoring are your early warning system; performance monitoring is the slow, final judge.

## The most common failures are boring

Headlines about "model drift" suggest subtle shifts in market behaviour. In practice, many production incidents are plumbing:

- **Stale data.** A feed stops updating and the pipeline silently forward-fills yesterday's values. Every feature looks normal, but nothing is changing.
- **Schema changes.** A vendor renames a field, changes units from thousands to millions, or alters how missing values are coded.
- **Training-serving skew.** The live feature code differs subtly from the research code: a different window, a different time zone, a different handling of holidays. The model is receiving inputs it was never trained on.
- **Universe changes.** New listings, delistings, or a changed filter mean the model is ranking a different set of stocks.

A good defence against training-serving skew is to recompute live features with the research code on a sample of days and confirm they match to many decimal places. Mismatches are common and are much cheaper to find this way than through losses.

## Shadow mode and staged rollout

Before a model trades real money, run it in **shadow mode**: it receives live data and produces predictions and hypothetical trades, but no orders go out. Compare its live predictions with what the research pipeline would produce for the same days, and track its paper performance.

Then scale in gradually: a small fraction of target capital first, increasing as input, output, and early performance checks stay healthy. This costs some profit if the model is good. It saves a great deal if it is not.

## Responding to drift

When monitoring raises a flag, the options in rough order of severity are:

1. **Investigate** the specific inputs that moved. Often it is a data problem with a quick fix.
2. **Reduce size** while you investigate. It is much easier to scale back up than to recover losses.
3. **Retrain** on more recent data, if the drift is genuine and the new regime has enough history to learn from. Retraining on a few weeks of unusual data can make things worse.
4. **Switch off** the model via a pre-agreed kill switch, triggered by clear conditions such as a drawdown limit, a broken input check, or extreme turnover.

The key word is *pre-agreed*. Decide thresholds and actions before deployment, when you are calm and not staring at a loss. In the moment, the pull to wait for a rebound is strong.

## Scheduled retraining

Many teams retrain on a fixed schedule, monthly or quarterly, rather than only in response to alarms. Each new version should pass the same walk-forward evaluation as the original and be compared against the current live model before replacing it. Keep old versions so you can roll back, and log which model version produced every prediction.

## Takeaways

- Monitor three layers: inputs (fast), outputs (medium), and performance (slow).
- PSI quantifies input drift; in the example, a shift toward high volatility gave a PSI of about 0.23.
- Confirming a healthy IC of 0.03 with daily noise of 0.15 takes about 100 trading days, so P&L is a slow alarm.
- Most incidents are plumbing: stale feeds, schema changes, training-serving skew, universe changes.
- Use shadow mode, staged rollout, and kill-switch rules agreed before going live.

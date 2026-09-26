---
title: "From Model to Production: Monitoring, Decay and Retraining"
order: 9
est_minutes: 35
---

## Theory

The first eight lessons built a research pipeline piece by piece. This lesson puts the pieces in order, then follows the model past the research stage: into live trading, where it will slowly (or suddenly) stop working. Lesson 1 warned that markets change and edges decay. A production ML system has to detect that happening, respond in a disciplined way, and know when to give up. On a real desk that part of the work gets less attention than model building, but it causes more of the losses.

### Step 1: The whole pipeline in one list

Every stage must use only information available at the time it would really have been computed:

1. **Data** that is point-in-time, cleaned, and adjusted for corporate actions (Financial Data Engineering).
2. **Features** that look only backward (Feature Engineering Without Leakage).
3. **Labels** from the triple-barrier method, with exit times recorded (Lesson 2).
4. **Sample weights** from label uniqueness (Lesson 2).
5. **A model**: regularized linear (Lesson 3) as the baseline, a tree ensemble (Lesson 4) if it clearly beats it.
6. **Model selection** with purged, embargoed cross-validation (Lesson 5).
7. **Feature importance** under the same folds, to prune features and sanity-check what the model uses (Lesson 6).
8. **Calibration** on held-out data, then **bet sizing** (Lesson 7), optionally through a **meta-model** on a primary rule (Lesson 8).
9. **A walk-forward backtest** with realistic costs (Backtesting & Strategy Evaluation).
10. **The holdout**, run once.

A weakness at any step contaminates everything after it. A leak in step 2 makes steps 6 to 10 look good for the wrong reason, which is why the checks at each stage matter more than the choice of model.

### Step 2: The final evaluation, honestly

Before going live, write down three numbers and be honest about each:

- **The walk-forward Sharpe ratio after costs.** Not the cross-validation score; the walk-forward simulation of what you would have traded.
- **The number of things you tried.** Models, feature sets, label settings, thresholds. Overfitting and Multiple Testing showed that the best of many trials is biased upward; the deflated Sharpe ratio corrects for it.
- **The holdout result.** One run, reported whatever it says.

Then set an expectation for live trading that is *lower* than the backtest. Live results almost always fall short of a backtest, because of residual overfitting, costs that were underestimated, and decay that started while you were researching. Deciding in advance how much shortfall you will accept avoids arguing with yourself later.

### Step 3: Going live in stages

A model does not go from backtest to full size in one step.

- **Shadow mode** (paper trading): the model runs on live data, produces positions and records hypothetical fills, but trades nothing. This catches pipeline bugs: a feature that is computed differently live than in research, a data feed that arrives late, a timestamp in the wrong time zone.
- **Small capital**: trade at a fraction of the target size, and compare actual fills with the backtest's assumed fills (implementation shortfall, Transaction Cost Analysis in Execution Algorithms).
- **Ramp up** as live results accumulate and stay consistent with expectations.

### Step 4: Why models decay

Three different things go wrong, and each needs a different check:

- **Feature drift:** the inputs' distribution changes. Volatility features shift in a crisis; a data vendor changes a definition. The model is now predicting on inputs unlike those it trained on (recall that trees cannot extrapolate, Lesson 4).
- **Concept drift:** the relationship between features and labels changes. The signal gets crowded and arbitraged away (alpha decay, Lesson 1), or the market regime changes so a relationship reverses.
- **Pipeline breaks:** nothing changed in the market, but something broke in the code or data: a stale price, a missing field filled with zero, a changed ticker. These are the most common cause of a sudden, dramatic change in behaviour.

### Step 5: Monitoring

A live model needs checks at three levels, each with a pre-set alarm level.

**Inputs.** Compare each feature's live distribution with its training distribution. A standard summary is the **population stability index (PSI)**. Split the training values into bins (often 10 deciles). Let $e_i$ be the fraction of training values in bin $i$ and $a_i$ the fraction of recent live values in the same bin:

$$\text{PSI} = \sum_i (a_i - e_i)\ln\frac{a_i}{e_i}$$

PSI is zero when the distributions match and grows as they diverge. A common rule of thumb, inherited from credit scoring: below 0.1 is stable, 0.1 to 0.25 is a moderate shift worth investigating, above 0.25 is a major shift. Also check simple things: missing values, values outside the training range, features that stop changing.

**Outputs.** Track the distribution of predicted probabilities and the resulting positions. A model that suddenly puts every probability near 0.9, or goes long everything, is usually a pipeline break.

**Performance.** Track the live hit rate, mean return per trade and Sharpe ratio, and compare them with the backtest *using standard errors*. The hit rate over $n$ independent trades has standard error $\sqrt{p(1-p)/n}$. With a backtest hit rate of 0.55 and 250 live trades, the standard error is 0.031, so a live hit rate of 0.52 is well within noise. Performance is the slowest and noisiest signal of decay, which is why input and output checks come first.

### Step 6: Retraining

Retraining refits the model on more recent data. Choices to make in advance:

- **When.** On a fixed calendar (monthly, quarterly), which is simple and predictable, or when a trigger fires (a PSI alarm, a significant performance drop). Calendar retraining is the usual default, with triggers as a backstop.
- **Window.** An **expanding window** uses all history since the start: more data, less noise, but slow to adapt. A **rolling window** uses only the most recent $W$ days: it adapts faster, but with less data it fits more noise. The right $W$ is itself a hyperparameter, chosen by walk-forward on the research data, not by eye.
- **Unresolved labels.** At retraining time, the most recent labels have not finished: a 10-day label that started 4 days ago has no outcome yet. Those rows cannot be used. The same logic gives walk-forward its purge gap (Lesson 5).
- **Champion and challenger.** Do not swap the retrained model in blindly. Run the new version (the **challenger**) in shadow mode next to the live one (the **champion**) and promote it only if it does at least as well. This catches a retrain that went wrong.

Retraining is not a cure for everything. If the edge has been arbitraged away, a retrained model will fit whatever noise is in the recent window and look confident about it. Frequent retraining on a short window can also make positions jump around every time the model is refit, which costs money.

### Step 7: Kill switches and retirement

Write down before launch, not after a bad month, the conditions under which the model is cut in size or switched off: a drawdown beyond a multiple of the backtest's worst (Drawdowns and Stop-Losses, Risk Management in Practice), a hit rate significantly below the break-even rate, a PSI above 0.25 on a key feature that cannot be explained. Rules decided in calm conditions are much better than decisions taken while losing money. And accept that every model is temporary: the realistic life cycle of an ML signal is research, launch, a period of profit, decay, and retirement, while the next one is being researched.

## Examples

### Example 1: Population stability index by hand

A volatility feature was split into training quartiles, so $e = (0.25, 0.25, 0.25, 0.25)$. Over the last month, the live values fall into those bins with fractions $a = (0.10, 0.20, 0.30, 0.40)$: volatility has risen.

| bin | $e_i$ | $a_i$ | $a_i - e_i$ | $\ln(a_i/e_i)$ | product |
|---|---|---|---|---|---|
| 1 | 0.25 | 0.10 | −0.15 | −0.916 | 0.1374 |
| 2 | 0.25 | 0.20 | −0.05 | −0.223 | 0.0112 |
| 3 | 0.25 | 0.30 | +0.05 | +0.182 | 0.0091 |
| 4 | 0.25 | 0.40 | +0.15 | +0.470 | 0.0705 |

PSI $= 0.1374 + 0.0112 + 0.0091 + 0.0705 \approx 0.228$. Every term is non-negative (the difference and the log always have the same sign). This is a moderate shift, near the 0.25 line: investigate whether the model has seen such a volatility regime before, and whether its predictions in the top bin are sensible.

![Training quartiles at 0.25 each vs live shares 0.10, 0.20, 0.30, 0.40: volatility has shifted to the top bins, PSI about 0.228](/diagrams/stage-5/machine-learning-for-trading/09-psi-bins.svg)

### Example 2: A static model versus a retrained one, through a regime change

We simulate 3,000 days. Until day 1,800, feature 0 predicts the next day's return; after it, feature 0 stops working and feature 1 starts. One model is trained once on days 0 to 999 and never touched. The other is retrained every 250 days on the most recent 1,000 days. Both go long or short one unit each day and pay 2 basis points per unit of position change.

```python
import numpy as np
from sklearn.linear_model import LogisticRegression

rng = np.random.default_rng(9)
n, k = 3000, 4
X = rng.normal(size=(n, k))                       # features known at the close of day t
beta = np.where(np.arange(n)[:, None] < 1800,     # the market changes at day 1800:
                [0.20, 0.00, 0, 0],               #   before: feature 0 predicts
                [0.00, 0.20, 0, 0])               #   after:  feature 0 dies, feature 1 works
ret = 0.01 * ((X * beta).sum(1) + rng.normal(size=n))   # return from close t to close t+1
y = (ret > 0).astype(int)

def positions(train_rows, test_rows):
    m = LogisticRegression().fit(X[train_rows], y[train_rows])
    return np.where(m.predict_proba(X[test_rows])[:, 1] > 0.5, 1, -1)

cost = 0.0002                                      # 2 bp per unit of position change
start, step, window = 1000, 250, 1000
pos_static = np.zeros(n)
pos_static[start:] = positions(np.arange(0, start), np.arange(start, n))
pos_roll = np.zeros(n)
for s in range(start, n, step):
    # rows s-window .. s-1: their next-day returns are all known by the close of day s
    pos_roll[s:s + step] = positions(np.arange(s - window, s), np.arange(s, min(s + step, n)))

for name, pos in [("static", pos_static), ("retrained", pos_roll)]:
    pnl = pos * ret - cost * np.abs(np.diff(pos, prepend=0))
    print(name)
    for a in range(start, n, 500):
        b = a + 500
        hit = np.mean(np.sign(pos[a:b]) == np.sign(ret[a:b]))
        print(f"  days {a}-{b - 1}: hit rate {hit:.3f}  P&L {100 * pnl[a:b].sum():+6.1f}%")
```

```
static
  days 1000-1499: hit rate 0.550  P&L  +35.4%
  days 1500-1999: hit rate 0.550  P&L  +42.5%
  days 2000-2499: hit rate 0.492  P&L   -7.7%
  days 2500-2999: hit rate 0.484  P&L  +10.7%
retrained
  days 1000-1499: hit rate 0.556  P&L  +40.4%
  days 1500-1999: hit rate 0.548  P&L  +65.9%
  days 2000-2499: hit rate 0.518  P&L  +18.4%
  days 2500-2999: hit rate 0.578  P&L  +91.5%
```

(P&L is the sum of daily returns, in percent.) Before the break both models hit about 55%. After it, the static model's hit rate drops to about 49%: it is still betting on feature 0, which no longer works. Its $+10.7\%$ in the last block despite a 48.4% hit rate is luck: 500 days of 1% daily noise have a standard deviation of about $\sqrt{500} \times 1\% \approx 22\%$, so P&L over one block is a noisy guide, and the hit rate is the cleaner signal here.

The retrained model adapts, but not instantly. At day 2,000 its 1,000-day window still contains 800 days from the old regime, so in days 2,000 to 2,499 it is only partly adapted (51.8%). By the last block its window is mostly post-break and it hits 57.8%. The window length sets this trade-off: a shorter window would adapt faster but fit more noise in normal times.

### Example 3: Is the live hit rate significantly worse?

The backtest hit rate was 0.55. Over its most recent 250 trading days, a live model hit 0.492 (the static model's rate after the break in Example 2). Is that evidence of decay?

Standard error under the backtest's rate: $\sqrt{0.55 \times 0.45/250} = \sqrt{0.00099} \approx 0.0315$. The shortfall is $0.492 - 0.55 = -0.058$, so

$$z = \frac{-0.058}{0.0315} \approx -1.84$$

That is suggestive (a one-sided probability of roughly 3% if nothing had changed) but not overwhelming, especially if you check many models every month. After 500 days at the same hit rate, the standard error falls to 0.0222 and $z \approx -2.61$: now a clear signal. Performance-based alarms are slow; this is why input monitoring (PSI) and a pre-set retraining schedule matter. A model can lose money for a year before its performance statistics alone prove it has decayed.

## Problems

**Problem 1.** A feature's training distribution over four bins is $e = (0.2, 0.3, 0.3, 0.2)$. Last month's live distribution is $a = (0.25, 0.30, 0.25, 0.20)$. Compute the PSI and classify the shift.

**Problem 2.** A model's backtest hit rate is 0.53. After 120 live trades its hit rate is 0.47. Compute the z-statistic. Roughly how many trades would be needed before a shortfall of 0.06 reaches 2 standard errors?

**Problem 3.** You retrain at the close of day $s$ using labels defined as the return from the close of day $t$ to the close of day $t + 10$. Which rows are unusable at retraining time, and why? What does this imply for the most recent market behaviour your retrained model can learn from?

**Problem 4.** Your signal is a slow value factor (relationships stable over years) and a colleague proposes retraining weekly on a 6-month rolling window. Another signal is a short-term order-flow model in a market whose microstructure changed twice in the past year. Which retraining setup would you choose for each, and why?

**Problem 5.** Overnight, a live model's positions go from roughly half long and half short to 98% long. The market was quiet. What do you check first, and in what order?

**Problem 6.** Write three specific, measurable kill-switch rules for a model whose walk-forward backtest had a Sharpe ratio of 1.2, a maximum drawdown of 8%, and a hit rate of 0.54 with even payoffs.

## Solutions

**Solution 1.** Terms: bin 1: $(0.05)\ln(1.25) = 0.05 \times 0.223 = 0.0112$; bin 2: 0; bin 3: $(-0.05)\ln(0.8333) = -0.05 \times (-0.182) = 0.0091$; bin 4: 0. PSI $\approx 0.020$. Below 0.1: stable, no action needed.

**Solution 2.** Standard error $= \sqrt{0.53 \times 0.47/120} = \sqrt{0.002076} \approx 0.0456$. $z = (0.47 - 0.53)/0.0456 \approx -1.32$: not significant. For a 0.06 shortfall to be 2 standard errors we need $2\sqrt{0.2491/n} = 0.06$, so $n = 4 \times 0.2491/0.0036 \approx 277$ trades. After 120 trades you simply cannot tell yet, which is why the kill-switch rules and input checks should not rely on performance alone.

**Solution 3.** Label $t$ is known only at the close of day $t + 10$. At the close of day $s$, labels with $t + 10 \le s$, i.e. $t \le s - 10$, are resolved. Rows $t = s - 9, \dots, s$ (the last 10 days) have unresolved labels and must be left out. So the retrained model has no labeled information about the last 10 days of market behaviour; any regime change in that period is invisible to it until the labels resolve. With triple-barrier labels the unresolved set is every row whose barriers have not yet been touched and whose time limit has not passed.

**Solution 4.** Value factor: the relationship changes slowly, and a 6-month window holds very little information about a signal whose payoff plays out over months to years, so a weekly refit on it mostly fits noise and churns positions. Use a long or expanding window and infrequent (quarterly or annual) retraining. Order-flow model: the relationship genuinely changed recently and short-horizon data is plentiful (many observations per day), so a shorter rolling window with frequent retraining is appropriate, plus trigger-based retraining when monitoring detects a structural change. In both cases, choose the window length by walk-forward testing on history rather than by intuition.

**Solution 5.** A sudden, extreme change in outputs in a quiet market points to a pipeline break before a market change. Check, in order: (1) the inputs: were today's features computed correctly? Look for missing values filled with defaults, stale or zero prices, a changed data field, a feature far outside its training range (PSI or simple range checks). (2) The model version: did a retrain or deployment happen overnight, and was the right model file loaded? (3) The calibration and sizing layer: did a calibrator or threshold change? Only when all of these check out consider that the market has changed. Meanwhile, reduce the position to its prior size or flat; do not trade 98% long on an unexplained change.

**Solution 6.** Examples (the exact numbers are choices; the point is that they are specific and decided in advance): (1) **Drawdown:** if the live drawdown exceeds 12% (1.5 times the backtest maximum), halve the size; at 16% (2 times), switch off pending review. (2) **Hit rate:** if after at least 250 trades the hit rate is significantly below the backtest (z below $-2$ against 0.54), or at or below the 0.50 break-even rate, cut the size by half and trigger a review. (3) **Inputs:** if any of the top five features by importance has PSI above 0.25 over the last month, stop taking new positions until the shift is explained. A rolling 12-month live Sharpe below 0 is a reasonable fourth rule, but with a backtest Sharpe of 1.2 a single year's Sharpe has a standard error of about 1.3 ($\sqrt{1 + 1.2^2/2}$), so it should trigger review, not automatic shutdown.

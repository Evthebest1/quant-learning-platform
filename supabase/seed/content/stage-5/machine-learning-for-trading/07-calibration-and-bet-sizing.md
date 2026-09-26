---
title: "From Predictions to Positions: Calibration and Bet Sizing"
order: 7
est_minutes: 33
---

## Theory

A classifier outputs predictions. A trading desk needs positions: long or short, and how big. Between the two sits a translation step that ML courses usually skip and that decides whether a model makes money. This lesson covers the three pieces of that step: why accuracy is the wrong yardstick, how to make a model's probabilities trustworthy (calibration), and how to turn a trustworthy probability into a position size.

### Step 1: Accuracy is not profit

**Accuracy** is the fraction of predictions that are right. It treats every correct call as equally good and every mistake as equally bad. Trades are not like that.

Suppose each trade wins $W$ when right and loses $L$ when wrong (in the same units, say multiples of daily volatility). If the win probability is $p$, the expected profit per trade is

$$\text{EV} = pW - (1-p)L$$

Setting this to zero gives the **break-even win rate**

$$p^* = \frac{L}{W + L}$$

With symmetric payoffs, $W = L$, the break-even is 50%. But Lesson 2 labels trades with triple barriers, whose widths are rarely symmetric. With a profit target at 3 vols and a stop at 1 vol, $p^* = 1/4$: a model right only 30% of the time makes money. With a target at 1 vol and a stop at 2, $p^* = 2/3$: a model right 64% of the time loses money (Example 1).

Two more gaps between accuracy and profit:

- **Base rates.** If 75% of labels are $-1$, a model that always says $-1$ is 75% accurate and useless. Always compare with the majority-class rate.
- **Costs.** Every trade pays spread and impact (Execution Algorithms, Stage 4), which lowers $W$ and raises $L$, pushing $p^*$ up.

So the question to ask of a model is not "how often is it right?" but "when it says a trade has a 60% chance, is that true, and is 60% above break-even after costs?"

### Step 2: Probabilities, and what calibration means

Most classifiers can output a probability (`predict_proba` in scikit-learn) instead of just a class. A model is **calibrated** if its probabilities mean what they say: among all trades where it said 0.60, about 60% won.

The standard check is a **reliability table** (or its plot, a reliability diagram):

1. On test data, group predictions into bins, say 0.0–0.2, 0.2–0.4, and so on.
2. For each bin, compare the average predicted probability with the actual win rate.

A calibrated model has the two columns roughly equal. If the actual win rate is closer to 0.5 than the predictions, the model is **overconfident**; if further from 0.5, **underconfident**.

Two scores summarize probability quality over all predictions. The **Brier score** is the mean squared error of the probabilities, $\frac{1}{n}\sum_i (\hat{p}_i - y_i)^2$ with $y_i \in \{0, 1\}$. Always predicting 0.5 scores exactly 0.25, a useful benchmark. **Log-loss** (from Lesson 6) punishes confident mistakes much more heavily. Lower is better for both.

### Step 3: Why financial models are miscalibrated

Calibration fails in finance for predictable reasons:

- **Overfitting.** A boosted model that has fitted noise produces extreme probabilities (0.1, 0.9) where the truth is close to 0.5. With the faint signals of Lesson 1, this is the normal state of an untuned model. Example 2's model says 0.88 on trades that win 58% of the time.
- **Forest averaging.** Random forests average many trees' votes, which tends to pull probabilities toward the middle (underconfidence), the opposite problem.
- **Changing base rates.** A model trained in a period where 55% of labels were $+1$ carries that base rate into a period where it is 45%.
- **Sample weights and resampling.** Uniqueness weights (Lesson 2) or class rebalancing change the effective base rate the model learned.

### Step 4: Fixing calibration

The fix is a second, simple model that maps raw scores to calibrated probabilities:

- **Platt scaling** fits a logistic curve $\hat{p} = 1/(1 + e^{-(a s + b)})$ to the raw score $s$. Two parameters, so it is stable with little data, but it assumes the distortion has that S-shape.
- **Isotonic regression** fits any non-decreasing step function. It is more flexible, so it needs more data (thousands of rows) to avoid fitting noise itself.

The calibrator must be fitted on data the model did **not** train on. On its own training data an overfitted model looks near-perfectly confident and correct, so a calibrator fitted there learns nothing. The clean setup is time-ordered: fit the model on one period, fit the calibrator on the next, evaluate on a third, with purge gaps between them (Lesson 5). scikit-learn's `CalibratedClassifierCV` automates this with cross-validation folds, which should then be purged folds passed as `cv`.

Calibration does not add skill. It cannot make a useless model useful; it makes the model's probabilities honest, so that the sizing step below does not bet big on fake confidence.

### Step 5: From probability to bet size

With a calibrated probability $p$ in hand, the size of the bet should grow with the edge. The Kelly criterion from Position Sizing and the Kelly Criterion (Risk Management in Practice) gives the growth-optimal fraction of capital for a bet that wins $b$ per unit staked and loses 1:

$$f^* = p - \frac{1 - p}{b}$$

For even payoffs ($b = 1$) this is $f^* = 2p - 1$: at $p = 0.55$, bet 10% of capital. Practitioners use a fraction of it (commonly half Kelly), because $p$ is estimated with error and full Kelly is violently volatile.

A second popular rule, suited to models whose probability is itself noisy, measures how far $p$ is from a coin flip in standard-deviation units and maps it through the normal CDF $\Phi$ (Probability):

$$z = \frac{p - 0.5}{\sqrt{p(1 - p)}}, \qquad m = 2\Phi(z) - 1$$

$m$ runs from $-1$ to $1$ and is used as a fraction of the **maximum allowed position**, not of capital. It rises slowly near $p = 0.5$ and faster as the edge grows (Example 3). For a short signal, apply the same rule to the probability of the $-1$ class.

### Step 6: Practical adjustments

Raw sizes need three adjustments before they become orders:

- **A minimum edge.** Only trade when $p$ exceeds the break-even rate after costs by some margin; below it, the position is zero.
- **Discretization.** Rounding sizes to a grid (for example multiples of 10% of the maximum) stops the position churning as $p$ wobbles from 0.61 to 0.62, which would pay costs for nothing (Turnover and Signal Decay, Statistical Arbitrage & Signals).
- **Overlapping bets.** With 10-day labels, a new signal arrives every day while earlier ones are still open. A common rule is to hold the **average** of the sizes of all signals still active, rather than stacking them, so total exposure stays within limits.

Then the result goes through the risk layer: volatility targeting, position limits and portfolio constraints (Risk Management in Practice).

## Examples

### Example 1: A 30% hit rate that makes money, a 64% hit rate that loses

Ignore timeouts and costs for the moment.

**Strategy A:** profit target 3 vols, stop 1 vol. On a driftless random walk the upper barrier is hit first 25% of the time (Labeling Financial Data, Problem 3), so $p^* = 1/(3 + 1) = 0.25$ is also the break-even. A model selects trades that win 30% of the time:

$$\text{EV} = 0.30 \times 3 - 0.70 \times 1 = 0.20 \text{ vols per trade}$$

Its accuracy looks terrible (a model that always predicted "loss" would be 70% accurate on these trades), but it earns 0.2 vols per trade.

**Strategy B:** profit target 1 vol, stop 2 vols. Break-even $p^* = 2/3 \approx 0.667$. A model selects trades that win 64% of the time:

$$\text{EV} = 0.64 \times 1 - 0.36 \times 2 = -0.08 \text{ vols per trade}$$

64% accuracy, losing money. The barrier widths, not the accuracy, set the bar.

### Example 2: An overconfident model and isotonic calibration

A gradient-boosting classifier is trained on a weak signal (true win probabilities mostly between 0.3 and 0.7). We fit it on the first third of the data, fit an isotonic calibrator on the second third, and evaluate on the last third.

```python
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.isotonic import IsotonicRegression
from sklearn.metrics import brier_score_loss

rng = np.random.default_rng(5)
n = 12000
X = rng.normal(size=(n, 6))
p_true = 1 / (1 + np.exp(-0.5 * X[:, 0]))     # weak signal: true win prob mostly 0.3-0.7
y = (rng.random(n) < p_true).astype(int)

# time-ordered thirds: fit the model, fit the calibrator, test
fit, cal, test = slice(0, 4000), slice(4000, 8000), slice(8000, n)
gb = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.1, random_state=0)
gb.fit(X[fit], y[fit])
iso = IsotonicRegression(out_of_bounds="clip").fit(gb.predict_proba(X[cal])[:, 1], y[cal])

raw = gb.predict_proba(X[test])[:, 1]
calib = iso.predict(raw)
yt = y[test]
print("raw bin     n   raw mean  calibrated  actual win rate")
for lo in np.arange(0.0, 1.0, 0.2):
    m = (raw >= lo) & (raw < lo + 0.2)
    print(f"{lo:.1f}-{lo + 0.2:.1f} {m.sum():5d}   {raw[m].mean():.3f}     "
          f"{calib[m].mean():.3f}       {yt[m].mean():.3f}")
print(f"Brier: raw {brier_score_loss(yt, raw):.4f}, calibrated {brier_score_loss(yt, calib):.4f}, "
      f"always 0.5 {brier_score_loss(yt, np.full(len(yt), 0.5)):.4f}")
```

```
raw bin     n   raw mean  calibrated  actual win rate
0.0-0.2   499   0.127     0.380       0.377
0.2-0.4   944   0.306     0.462       0.450
0.4-0.6  1089   0.502     0.493       0.509
0.6-0.8   909   0.694     0.539       0.504
0.8-1.0   559   0.881     0.626       0.583
Brier: raw 0.2810, calibrated 0.2469, always 0.5 0.2500
```

The raw model is badly overconfident: when it says 0.88, trades win 58% of the time; when it says 0.13, they win 38%. Its Brier score (0.281) is worse than always saying 0.5. The model does rank trades correctly (the win rate broadly rises across the bins, with only a small dip between the two middle bins), but its numbers are inflated. After isotonic calibration the probabilities track the actual win rates closely, and the Brier score (0.247) beats the coin-flip benchmark, modestly, as a weak signal should. Sizing off the raw probabilities would have been dangerous: even-odds Kelly at $p = 0.88$ is $2 \times 0.88 - 1 = 0.76$ of capital, on trades whose true Kelly fraction is about $2 \times 0.583 - 1 \approx 0.17$.

![Reliability diagram: the raw model's points lie far off the diagonal, saying 0.88 when trades win 58%; calibrated points sit near the diagonal](/diagrams/stage-5/machine-learning-for-trading/07-reliability-diagram.svg)

### Example 3: Probability to size

```python
import numpy as np
from scipy.stats import norm

p = np.array([0.50, 0.52, 0.55, 0.60, 0.70])
kelly = 2 * p - 1                                   # even-odds Kelly fraction
z = (p - 0.5) / np.sqrt(p * (1 - p))                # distance of p from 0.5, in std devs
size = 2 * norm.cdf(z) - 1                          # z-score bet size, between -1 and 1
for row in zip(p, kelly, 0.5 * kelly, size):
    print("p={:.2f}  Kelly={:.3f}  half-Kelly={:.3f}  z-size={:.3f}".format(*row))
```

```
p=0.50  Kelly=0.000  half-Kelly=0.000  z-size=0.000
p=0.52  Kelly=0.040  half-Kelly=0.020  z-size=0.032
p=0.55  Kelly=0.100  half-Kelly=0.050  z-size=0.080
p=0.60  Kelly=0.200  half-Kelly=0.100  z-size=0.162
p=0.70  Kelly=0.400  half-Kelly=0.200  z-size=0.337
```

Check one by hand: at $p = 0.60$, $z = 0.10/\sqrt{0.24} = 0.10/0.490 = 0.204$, $\Phi(0.204) \approx 0.581$, so $m = 2 \times 0.581 - 1 = 0.162$. Both rules give zero at $p = 0.5$ and grow with the edge. Note what they measure: Kelly is a fraction of capital for a single even-odds bet; the z-size is a fraction of the desk's maximum position. Either way, a calibrated 0.55 deserves a small position, while the raw overconfident 0.88 from Example 2 would have received a very large one.

## Problems

**Problem 1.** A strategy's profit target is 2 vols and its stop is 1 vol. Each trade costs 0.1 vol in total, paid whether it wins or loses. What is the break-even win rate before and after costs?

**Problem 2.** A reliability table on test data shows: predicted 0.30 bin, actual 0.41; predicted 0.50, actual 0.50; predicted 0.70, actual 0.59. Is the model over- or underconfident? What would you do, and which data would you use?

**Problem 3.** A calibrated model gives $p = 0.56$ for an even-odds bet. Compute the Kelly and half-Kelly fractions. Repeat for a bet that pays 1.5 per unit staked ($b = 1.5$).

**Problem 4.** Four predictions and outcomes: (0.70, win), (0.60, loss), (0.55, win), (0.80, win). Compute the Brier score. Compare it with a model that always predicts the base rate of these four outcomes.

**Problem 5.** A colleague calibrates a random forest by fitting isotonic regression on the forest's predictions for its own training rows. Explain why this fails.

**Problem 6.** Compute the z-score bet size $m$ for $p = 0.65$. If the maximum position is 2 million dollars, what position does this imply, and what would it be after rounding down to a grid of 250,000 dollars?

## Solutions

**Solution 1.** Before costs: $p^* = L/(W + L) = 1/3 \approx 0.333$. After costs, a win nets $2 - 0.1 = 1.9$ and a loss costs $1 + 0.1 = 1.1$, so $p^* = 1.1/(1.9 + 1.1) = 1.1/3.0 \approx 0.367$. Costs raise the bar by about 3.3 percentage points.

**Solution 2.** At low predictions the actual rate is higher than predicted, and at high predictions lower: actual rates are closer to 0.5 than the predictions, so the model is overconfident. Fit a calibrator (Platt scaling if data is limited, isotonic with several thousand rows) on a period the model did not train on, separated by a purge gap, and evaluate it on a later period. Also consider regularizing the model itself (larger leaves, fewer boosting rounds), since overconfidence usually signals overfitting.

**Solution 3.** Even odds: $f^* = 2 \times 0.56 - 1 = 0.12$; half Kelly $0.06$. With $b = 1.5$: $f^* = 0.56 - 0.44/1.5 = 0.56 - 0.2933 = 0.2667$; half Kelly $\approx 0.133$. The better payoff more than doubles the optimal bet at the same win probability.

**Solution 4.** Squared errors: $(0.7 - 1)^2 = 0.09$; $(0.6 - 0)^2 = 0.36$; $(0.55 - 1)^2 = 0.2025$; $(0.8 - 1)^2 = 0.04$. Brier $= 0.6925/4 \approx 0.173$. The base rate is $3/4$; always predicting 0.75 gives $(3 \times 0.0625 + 0.5625)/4 = 0.75/4 = 0.1875$. The model's 0.173 is better, though with four observations this proves nothing.

**Solution 5.** On its training rows, the forest's predictions are contaminated: each training row was used to build most of the trees, so the forest "remembers" it and predicts its label with too much confidence and too much accuracy. The calibrator then learns a mapping that is roughly the identity (or that the model is even underconfident), and applying it to new data leaves the real out-of-sample miscalibration in place. Calibration must be fitted on held-out, time-separated data (or purged cross-validation folds).

**Solution 6.** $z = 0.15/\sqrt{0.65 \times 0.35} = 0.15/0.477 = 0.314$. $\Phi(0.314) \approx 0.623$, so $m = 2 \times 0.623 - 1 = 0.247$. Position: $0.247 \times 2{,}000{,}000 \approx 494{,}000$ dollars. Rounded down to the 250,000-dollar grid: 250,000 dollars. (Rounding to the nearest grid point would give 500,000; rounding down is the more conservative choice, and either stops the position from changing with every tiny change in $p$.)

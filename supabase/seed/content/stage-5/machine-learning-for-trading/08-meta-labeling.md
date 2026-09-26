---
title: "Meta-Labeling"
order: 8
est_minutes: 32
---

## Theory

Most trading signals are right only some of the time. A trend-following rule works in steady markets and gets chopped up in choppy ones; a mean-reversion rule works until a real news shock arrives. Rather than asking ML to discover a strategy from scratch, **meta-labeling** keeps the strategy you already have and asks ML a narrower, easier question: *when* is this strategy's signal worth acting on, and how much should you bet? This lesson builds the idea step by step, introduces precision and recall to measure it, and shows it turning a losing rule into a profitable one on simulated data.

### Step 1: Two questions hidden in every trade

Every trade answers two questions:

1. **Side:** long or short?
2. **Size:** how much, including zero (skip the trade)?

A classifier trained on Lesson 2's $\{-1, 0, +1\}$ labels tries to answer both at once. Meta-labeling splits them between two models:

- A **primary model** chooses the side. It can be anything: a momentum rule, a mean-reversion z-score, an economic model, even a human portfolio manager's calls.
- A **secondary model** (the meta-model) sees each signal from the primary and predicts the probability that acting on it would make money. That probability then sets the size, with zero meaning "skip".

![Flow: features feed a primary model that picks long or short, then a secondary model estimates the win probability that sets the size](/diagrams/stage-5/machine-learning-for-trading/08-meta-labeling-flow.svg)

### Step 2: Building meta-labels

The secondary model needs labels, and they come from the triple-barrier method (Lesson 2) with one change: the barriers are set **in the direction of the primary's side**.

For each signal at time $t$ with side $s_t \in \{-1, +1\}$:

- The **profit barrier** is where the trade in direction $s_t$ gains $k_{\text{up}}\sigma_t$: above the price for a long, below it for a short.
- The **stop barrier** is where the trade loses $k_{\text{dn}}\sigma_t$.
- The **vertical barrier** is the maximum holding period.

The **meta-label** is binary:

$$z_t = \begin{cases} 1 & \text{if the trade in direction } s_t \text{ made money (profit barrier first, or positive at the time limit)} \\ 0 & \text{otherwise} \end{cases}$$

Only days where the primary fires get a row. The secondary model is a binary classifier on these rows; its features describe the conditions at time $t$, not the side itself.

### Step 3: Measuring a filter: precision and recall

Think of the secondary model as a filter on the primary's signals. For each signal it says "take" or "skip", and each trade turns out to be a winner or a loser. Four outcomes are possible:

- **True positive (TP):** taken, and a winner.
- **False positive (FP):** taken, but a loser.
- **False negative (FN):** skipped, but would have won.
- **True negative (TN):** skipped, and would have lost.

Two ratios summarize the filter:

$$\text{precision} = \frac{TP}{TP + FP}, \qquad \text{recall} = \frac{TP}{TP + FN}$$

**Precision** is the win rate of the trades you actually take. **Recall** is the share of all winning opportunities you captured. The **F1 score**, $2PR/(P + R)$, combines them into one number.

The trade-off is built into the idea. A primary model tuned for high recall catches most opportunities but with poor precision (many false alarms). The secondary model's job is to raise precision by removing false positives, while giving up as little recall as possible. Precision matters because, from Lesson 7, profit depends on the win rate of the trades taken relative to the break-even rate.

### Step 4: What the secondary model should see

The secondary model is learning *when the primary works*. Useful features describe the environment and the signal's quality:

- **Regime:** volatility level, recent trend strength, market-wide correlation.
- **Signal strength:** how extreme the primary's input was (a z-score of 3 versus 1.1).
- **Trading conditions:** spread, volume, time to the next scheduled news event.
- **The primary's recent record:** its hit rate over the last few weeks, which captures slow regime changes.

Leave the side itself out if the edge should not depend on direction; include it if you suspect, say, that the primary's shorts work and its longs do not.

### Step 5: Why it helps

- **An easier problem.** Predicting whether a known rule will work under current conditions is a lower bar than predicting direction from scratch, so there is less room to overfit.
- **The side comes from something you understand.** The primary rule has an economic story (trends persist; spreads mean-revert). The ML model only modulates it. If the ML model fails, the damage is limited to sizing a sensible strategy badly, not to taking random directional bets.
- **It wraps anything.** The primary can be a fundamental analyst's recommendations. Meta-labeling then learns which of that analyst's calls to follow, and how strongly, which is useful for discretionary funds.
- **Sizing comes for free.** The secondary model's probability, once calibrated (Lesson 7), feeds straight into the bet-sizing rules of Lesson 7.

### Step 6: The usual cautions still apply

Meta-labels are triple-barrier labels, so they overlap: use uniqueness weights (Lesson 2) and purged cross-validation (Lesson 5). The base rate of the meta-label is the primary's raw precision, often well below 50%, so judge the secondary model against that base rate, not against 50%. And do not tune the primary and secondary models on the same data repeatedly until the pair looks good; that is just multiple testing (Overfitting and Multiple Testing) with two layers.

Finally, the threshold that turns a probability into "take" controls the precision–recall trade-off. A higher threshold gives higher precision but fewer trades. The best threshold maximizes total expected profit after costs, not precision (Problem 4).

## Examples

### Example 1: A meta-label by hand

The primary model says **short** at $P_0 = 100$. Daily volatility is $\sigma_0 = 0.02$; profit at 2 vols, stop at 1 vol, 5-day limit.

For a short, profit comes from a fall: the profit barrier is $100 \times (1 - 2 \times 0.02) = 96$. The stop is a rise: $100 \times (1 + 0.02) = 102$.

Path A, closes on days 1 to 5: 99.1, 97.8, 98.5, 96.4, 95.7. No close reaches 102. Day 5 at 95.7 is at or below 96, so the profit barrier is hit: meta-label $z = 1$.

Path B: 100.8, 102.3, 99.0, 96.5, 95.5. Day 2 at 102.3 hits the stop first: $z = 0$, even though the price later fell below 96. The meta-label describes the trade the desk would actually have held, including its stop.

Path C: 99.5, 100.4, 99.2, 98.8, 99.6. Neither barrier is hit; at the time limit the short is up $100 - 99.6 = 0.4$, so $z = 1$ under the "positive at the time limit" rule.

### Example 2: Filtering a losing trend rule

A primary trend rule goes long when momentum is positive and short when negative. By construction its trades make money when volatility is low and the trend is strong, and lose otherwise; on average they lose slightly after costs. A random forest learns when to take them, using volatility, trend strength and three noise features. We train on the first 3,000 signals and test on the last 3,000.

```python
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score, recall_score

rng = np.random.default_rng(8)
n = 6000                                  # one trade signal per week, non-overlapping
mom = rng.normal(size=n)                  # primary model: go long if mom > 0, short if < 0
side = np.sign(mom)
vol_z = rng.normal(size=n)                # volatility z-score at signal time
noise = rng.normal(size=(n, 3))           # three irrelevant features
# return of the primary's trade (in vol units, after costs): trend-following
# works when volatility is low and the trend is strong, and loses otherwise
edge = -0.15 * vol_z + 0.10 * (np.abs(mom) - 0.8) - 0.03
trade_ret = edge + rng.normal(size=n)
meta = (trade_ret > 0).astype(int)        # meta-label: did the primary's trade make money?

X = np.column_stack([vol_z, np.abs(mom), noise])   # side is NOT a feature
tr, te = slice(0, 3000), slice(3000, n)
clf = RandomForestClassifier(n_estimators=300, min_samples_leaf=100, random_state=0)
clf.fit(X[tr], meta[tr])
p = clf.predict_proba(X[te])[:, 1]
take = p > 0.5
r, m = trade_ret[te], meta[te]

print(f"primary alone : trades={len(r)}  precision={m.mean():.3f}  "
      f"mean ret={r.mean():+.4f}  total={r.sum():+.1f}")
print(f"with meta     : trades={take.sum()}  precision={precision_score(m, take):.3f}  "
      f"recall={recall_score(m, take):.3f}  mean ret={r[take].mean():+.4f}  total={r[take].sum():+.1f}")
size = np.clip(2 * p - 1, 0, None)        # even-odds Kelly-style size, long-only on the meta-prob
print(f"sized by prob : total={np.sum(size * r):+.1f}  per unit of size={np.sum(size * r) / size.sum():+.4f}")
```

```
primary alone : trades=3000  precision=0.488  mean ret=-0.0174  total=-52.1
with meta     : trades=1423  precision=0.548  recall=0.533  mean ret=+0.1170  total=+166.6
sized by prob : total=+26.1  per unit of size=+0.2039
```

Taken alone, the trend rule wins 48.8% of the time and loses 0.017 vols per trade, $-52$ vols in total. The meta-model keeps 1,423 of the 3,000 signals. The win rate of kept trades rises to 54.8% and the mean return to $+0.117$ vols, turning the total into $+167$ vols. It gave up almost half the winners (recall 0.533): that is the price of removing most of the losers. The last line sizes each trade by Lesson 7's even-odds rule $\max(2p - 1, 0)$. The total is smaller because the sizes are small fractions, but each unit of size earns about 0.20 vols, roughly 1.7 times the flat-size filter's 0.117, because more capital goes to the trades the model is most confident about.

Note that the secondary model never learned a direction. It learned the conditions (low volatility, strong trend) under which the primary's direction is worth following.

### Example 3: Counting the filter's effect

A primary model generates 200 signals in a year, of which 90 would have won. The secondary model takes 100 of them, of which 60 win. Assume each winner earns 1 unit and each loser loses 1 unit.

- Primary alone: precision $90/200 = 0.45$, recall 1 (it takes everything). P&L $= 90 - 110 = -20$.
- With the filter: $TP = 60$, $FP = 40$, $FN = 90 - 60 = 30$, $TN = 110 - 40 = 70$. Precision $60/100 = 0.60$, recall $60/90 \approx 0.667$, F1 $= 2(0.6)(0.667)/(0.6 + 0.667) \approx 0.632$. P&L $= 60 - 40 = +20$.

The filter skipped 30 winners but also 70 losers. With symmetric payoffs, raising precision from 0.45 to 0.60 turns a loss of 20 units into a gain of 20.

## Problems

**Problem 1.** A secondary model on 200 signals gives $TP = 40$, $FP = 20$, $FN = 30$, $TN = 110$. Compute precision, recall and F1, and the primary model's own precision.

**Problem 2.** The primary says **long** at $P_0 = 50$ with $\sigma_0 = 0.03$, profit at 2 vols, stop at 1 vol, 4-day limit. Closes: 51.0, 49.2, 48.4, 52.9. Find the barriers and the meta-label.

**Problem 3.** A primary strategy with profit target 2 units and stop 1 unit takes 1,000 trades a year with precision 0.35. A meta-model keeps 400 of them with precision 0.45. Compute expected P&L per trade and per year for each. Which is better, and by how much?

**Problem 4.** For the secondary model's threshold, you measure on validation data (symmetric payoffs of 1 unit, no costs): threshold 0.50 keeps 1,400 trades at precision 0.55; threshold 0.55 keeps 700 at precision 0.58; threshold 0.60 keeps 200 at precision 0.62. Which threshold maximizes total P&L? What changes if each trade costs 0.05 units?

**Problem 5.** Give two reasons why meta-labeling a simple momentum rule is usually less prone to overfitting than training a classifier to predict the direction of returns from the same features.

**Problem 6.** A discretionary portfolio manager makes about 300 calls a year. How could you use meta-labeling to help them? What would the rows, labels and features be?

## Solutions

**Solution 1.** Precision $= 40/60 \approx 0.667$. Recall $= 40/70 \approx 0.571$. F1 $= 2(0.667)(0.571)/(0.667 + 0.571) = 0.762/1.238 \approx 0.615$ (exactly $16/26$). The primary's own precision is the share of winners among all signals: $(TP + FN)/200 = 70/200 = 0.35$.

**Solution 2.** Profit barrier $= 50 \times (1 + 2 \times 0.03) = 53$; stop $= 50 \times (1 - 0.03) = 48.5$. Day 1 (51.0) and day 2 (49.2) are inside. Day 3 at 48.4 is at or below 48.5: the stop is hit first. Meta-label $z = 0$, even though day 4 closes at 52.9 with a gain.

**Solution 3.** Primary: $\text{EV} = 0.35 \times 2 - 0.65 \times 1 = 0.05$ per trade, $1{,}000 \times 0.05 = 50$ units per year. Meta: $0.45 \times 2 - 0.55 \times 1 = 0.35$ per trade, $400 \times 0.35 = 140$ units per year. The filtered strategy earns 2.8 times as much with 60% fewer trades (which also means lower costs than this calculation assumes, and less capital tied up).

**Solution 4.** With symmetric payoffs, EV per trade $= 2 \times \text{precision} - 1$. Threshold 0.50: $0.10 \times 1{,}400 = 140$. Threshold 0.55: $0.16 \times 700 = 112$. Threshold 0.60: $0.24 \times 200 = 48$. The 0.50 threshold maximizes total P&L despite having the lowest precision. With a 0.05 cost per trade: $0.05 \times 1{,}400 = 70$, $0.11 \times 700 = 77$, $0.19 \times 200 = 38$. Now 0.55 wins narrowly. Costs push the best threshold up, because marginal low-precision trades stop paying for themselves. (With so few trades at 0.60, its precision estimate is also the least reliable.)

**Solution 5.** (1) The problem is narrower: the model only learns when a rule with an economic rationale works, not the full mapping from features to direction, so it needs less data and has fewer ways to fit noise. (2) The direction comes from a rule chosen for a reason, not fitted, so the fitted part of the system has fewer degrees of freedom. If the secondary model learns nothing useful, it outputs probabilities near the base rate and the system roughly reverts to the primary rule, a known quantity, rather than making random bets. A third reason: the meta-label's success can be checked against a clear benchmark (the primary's raw precision).

**Solution 6.** Rows: each of the PM's calls, with its timestamp and side. Labels: the meta-label, i.e. whether each call made money under the triple-barrier rule matching the desk's actual stop, target and holding period. Features: conditions at the time of the call (volatility, market trend, sector momentum, time since earnings, size of the position the PM proposed, the PM's recent hit rate). The secondary model then estimates, for a new call, the probability it will be a winner, and that probability sets the size, possibly scaling the position down or vetoing it. With about 300 calls a year the sample is small, so use a simple, heavily regularized model and several years of history, and treat the output as advice rather than an automatic rule at first.

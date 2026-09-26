---
title: "Labeling Financial Data"
order: 2
est_minutes: 32
---

## Theory

Supervised learning needs examples of the form (features, label). In image recognition the labels come for free: a human says "cat". In trading, nobody hands you labels. You have to decide what the model should predict, and that decision shapes everything downstream: which patterns the model can find, how many useful examples you have, and whether a good prediction can actually be traded. This lesson builds up from the simplest labeling scheme to the triple-barrier method, then deals with the overlap problem that Lesson 1 flagged.

### Step 1: The simplest label: sign of the forward return

Pick a **horizon** $h$, the number of days ahead you care about. At each day $t$, compute the **forward return** from the close of day $t$ to the close of day $t+h$:

$$r_{t,t+h} = \frac{P_{t+h}}{P_t} - 1$$

where $P_t$ is the price at the close of day $t$. The simplest label is its sign: $+1$ if the return was positive, $-1$ otherwise. This is a **fixed-horizon label**. A classifier trained on it answers "will the price be higher in $h$ days?"

Example: $P_t = 100$, $h = 5$, $P_{t+5} = 100.30$. The forward return is 0.30%, so the label is $+1$. It is the same label you would give to a 10% gain. That is the first weakness: a tiny move, well within daily noise, gets the same label as a large, tradeable move.

### Step 2: Add a threshold

Fix the first weakness with a **threshold** $\tau$. Label $+1$ if $r_{t,t+h} > \tau$, $-1$ if $r_{t,t+h} < -\tau$, and $0$ ("no clear move") otherwise:

$$y_t = \begin{cases} +1 & r_{t,t+h} > \tau \\ 0 & |r_{t,t+h}| \le \tau \\ -1 & r_{t,t+h} < -\tau \end{cases}$$

With $\tau = 1\%$, the 0.30% move above becomes a 0. The model now learns to separate real moves from noise.

But a fixed $\tau$ has a second weakness: volatility changes. A 1% move over 5 days is a big deal in a calm market with 0.5% daily volatility and nothing in a crisis with 3% daily volatility. In calm periods almost every label will be 0; in turbulent ones almost none will.

The fix: scale the threshold by current volatility. Let $\sigma_t$ be an estimate of daily return volatility known at time $t$ (for example the standard deviation of the last 20 daily returns, or an EWMA estimate from Time Series Analysis). Use $\tau_t = k\,\sigma_t\sqrt{h}$ for some multiple $k$. The $\sqrt{h}$ scales one-day volatility to $h$ days (the square-root-of-time rule from Brownian Motion in Stochastic Processes). Now "a significant move" means the same thing in every regime.

### Step 3: The path matters, not just the endpoint

Fixed-horizon labels only look at the price on day $t+h$. A real trader cannot ignore what happens in between. Suppose you buy at 100, the price drops to 92 on day 3, and recovers to 101 by day 5. The fixed-horizon label says $+1$. But a real position would likely have been stopped out at, say, 95. The label describes a trade nobody would actually have held.

Traders manage positions with three exits:

1. **Profit-taking**: close the position when it has gained enough.
2. **Stop-loss**: close it when it has lost too much.
3. **Time limit**: close it after $h$ days regardless.

A label should describe what that trade would have done.

### Step 4: The triple-barrier method

The **triple-barrier method** turns those three exits into a label. At time $t$, draw three barriers around the price path:

- an **upper barrier** at $P_t(1 + k_{\text{up}}\sigma_t)$,
- a **lower barrier** at $P_t(1 - k_{\text{dn}}\sigma_t)$,
- a **vertical barrier** at day $t + h$.

Walk forward day by day from $t+1$. The label is determined by the first barrier the price touches:

- upper barrier first: $y_t = +1$,
- lower barrier first: $y_t = -1$,
- vertical barrier first (neither horizontal barrier hit within $h$ days): $y_t = 0$, or alternatively the sign of the return at $t+h$ if you want only two classes.

The multiples $k_{\text{up}}$ and $k_{\text{dn}}$ set the width in units of volatility. Wide barriers (say 3 daily vols) produce mostly 0s; narrow ones produce mostly $\pm 1$ labels that are close to coin flips. They do not have to be symmetric: a strategy with a tight stop and a wide profit target uses $k_{\text{dn}} < k_{\text{up}}$.

Two by-products come for free. You get the **exit time** $t_1$, the day each label was resolved, which Step 5 and Lesson 5 need. And each label now matches a trade a desk could actually hold, so a model trained on these labels learns something closer to "which trades would have worked".

### Step 5: Overlap: labels that share information

Every label spans an interval of time: label $i$ starts at $t_i$ and ends at its exit time $t_{1,i}$. When intervals overlap, the labels depend on some of the same daily returns. Lesson 1 showed that overlapping 20-day labels built from independent returns are 95% correlated one day apart.

This causes two problems.

- **Overcounting.** A model trained on 2,000 overlapping labels behaves as if it has 2,000 independent pieces of evidence, but it has far fewer. Periods where many labels overlap (for example a calm stretch where every label runs all the way to the vertical barrier, so each day is covered by many labels) get too much weight.
- **Leakage.** If one label ends up in the training set and an overlapping label in the test set, the model has already seen part of the test outcome. Lesson 5 fixes this with purging.

To address overcounting, measure how unique each label is. On each day $d$, the **concurrency** $c_d$ is the number of labels whose interval covers $d$. Label $i$'s **average uniqueness** is the average of $1/c_d$ over the days in its interval:

$$\bar{u}_i = \frac{1}{|T_i|} \sum_{d \in T_i} \frac{1}{c_d}$$

where $T_i$ is the set of days label $i$ spans and $|T_i|$ is how many there are. A label that overlaps nothing has $\bar{u}_i = 1$. A label that shares every day with two others has $\bar{u}_i = 1/3$.

### Step 6: Using uniqueness

Uniqueness gets used in two ways:

- As a **sample weight** in training: most scikit-learn models accept a `sample_weight` argument in `fit`, and weighting by $\bar{u}_i$ stops crowded periods from dominating. Many practitioners also multiply by the absolute return over the label's interval, so large, informative moves count more than tiny ones.
- As a measure of **effective sample size**: $\sum_i \bar{u}_i$ is a rough count of how many independent labels you have. For random forests (Lesson 4), a common trick is to set each tree's bootstrap sample size to about this number instead of the full row count, so trees do not all see near-copies of the same observations.

What it means for a desk: labeling is where domain knowledge enters ML. Choosing barriers that match how the strategy really trades (its stop-loss, its profit target, its maximum holding period) usually does more for performance than switching model families.

## Examples

### Example 1: Triple barrier by hand

At $t = 0$ the price is $P_0 = 50$ and daily volatility is $\sigma_0 = 0.02$. Use $k_{\text{up}} = 2$, $k_{\text{dn}} = 1.5$ and a vertical barrier at 5 days. The closes on days 1 to 5 are 50.8, 49.6, 48.7, 51.5, 52.3.

Barriers: upper $= 50 \times (1 + 2 \times 0.02) = 52$; lower $= 50 \times (1 - 1.5 \times 0.02) = 48.5$.

Walk forward: day 1 (50.8) in range; day 2 (49.6) in range; day 3 (48.7) above 48.5, still in range; day 4 (51.5) in range; day 5 (52.3) is above 52, but day 5 is also the vertical barrier. Treating a touch on the last day as a hit, the label is $+1$ with exit time $t_1 = 5$.

Compare the fixed-horizon label with a 1% threshold: $r_{0,5} = 52.3/50 - 1 = 4.6\%$, also $+1$. Now change day 3 to 48.4. The lower barrier is touched first, so the triple-barrier label becomes $-1$ with $t_1 = 3$, while the fixed-horizon label is still $+1$. The triple-barrier label reflects the stop-loss that a real position would have hit.

![Price path from 50 between an upper barrier at 52 and a lower one at 48.5 with a vertical barrier at day 5: +1 at day 5, or −1 at day 3 if that close is 48.4](/diagrams/stage-5/machine-learning-for-trading/02-triple-barrier.svg)

### Example 2: Triple-barrier labels on a simulated path

The function below labels every day of a simulated price path, using a trailing 20-day volatility estimate for the barrier widths.

```python
import numpy as np
import pandas as pd

def triple_barrier(close, vol, horizon=10, k_up=2.0, k_dn=2.0):
    """Label each day +1 / -1 / 0 by which barrier the price hits first."""
    labels, exit_idx = [], []
    for t in range(len(close) - horizon):
        up = close[t] * (1 + k_up * vol[t])
        dn = close[t] * (1 - k_dn * vol[t])
        label, end = 0, t + horizon          # default: vertical barrier
        for s in range(t + 1, t + horizon + 1):
            if close[s] >= up:
                label, end = 1, s
                break
            if close[s] <= dn:
                label, end = -1, s
                break
        labels.append(label)
        exit_idx.append(end)
    return np.array(labels), np.array(exit_idx)

rng = np.random.default_rng(7)
rets = rng.normal(0, 0.01, 1000)
close = 100 * np.exp(np.cumsum(rets))
vol = pd.Series(rets).rolling(20).std().fillna(0.01).to_numpy()  # daily vol estimate (1% until 20 days of history)

labels, exits = triple_barrier(close, vol, horizon=10, k_up=2.0, k_dn=2.0)
print("counts (-1, 0, +1):", [int((labels == v).sum()) for v in (-1, 0, 1)])
print("average holding days:", round((exits - np.arange(len(exits))).mean(), 2))
```

```
counts (-1, 0, +1): [480, 184, 326]
average holding days: 5.46
```

With barriers at 2 daily vols and a 10-day limit, about 19% of labels time out and the rest resolve in about 5.5 days on average. There are more $-1$ than $+1$ labels because this particular simulated path happened to fall by about half over its 1,000 days. The daily returns have zero mean, but with overlapping labels a single long drift produces many same-signed labels: another reminder that 990 labels are not 990 independent facts.

### Example 3: Computing uniqueness

Five labels span the days below (start and end inclusive). Label 0 covers days 0 to 3, label 1 covers 1 to 4, and so on.

```python
import numpy as np

# each label is active from its start day to its end day (inclusive)
starts = np.array([0, 1, 2, 5, 6])
ends   = np.array([3, 4, 4, 7, 6])
n_days = ends.max() + 1

active = np.zeros((len(starts), n_days))
for i, (s, e) in enumerate(zip(starts, ends)):
    active[i, s:e + 1] = 1

concurrency = active.sum(axis=0)                 # labels alive on each day
uniq = [(active[i] / np.where(concurrency > 0, concurrency, 1))[active[i] > 0].mean()
        for i in range(len(starts))]
print("concurrency by day:", concurrency.astype(int).tolist())
print("average uniqueness:", np.round(uniq, 3).tolist())
```

```
concurrency by day: [1, 2, 3, 3, 2, 1, 2, 1]
average uniqueness: [0.542, 0.417, 0.389, 0.833, 0.5]
```

Check label 0 by hand: concurrencies on days 0 to 3 are 1, 2, 3, 3, so $\bar{u}_0 = (1 + 1/2 + 1/3 + 1/3)/4 = 2.1667/4 \approx 0.542$. The sum of uniquenesses is about 2.68: these five labels carry roughly the information of 2.7 independent ones.

## Problems

**Problem 1.** $P_t = 200$, $h = 10$, $P_{t+10} = 203$. Give the fixed-horizon label with no threshold, with a fixed threshold $\tau = 2\%$, and with a volatility-scaled threshold $\tau_t = k\sigma_t\sqrt{h}$ using $k = 0.5$ and $\sigma_t = 1\%$.

**Problem 2.** $P_0 = 80$, $\sigma_0 = 0.025$, $k_{\text{up}} = k_{\text{dn}} = 2$, vertical barrier at 4 days. Closes on days 1 to 4: 81.5, 83.0, 84.2, 83.6. Find the barriers, the label and the exit time. What would the label be if you instead used a vertical-barrier rule of "sign of the return at day 4" for timeouts?

**Problem 3.** A strategy's risk rules are: stop out at a loss of 1 daily vol, take profit at 3 daily vols, maximum hold 20 days. Write down the triple-barrier parameters that match it. Would you expect more $+1$ or more $-1$ labels on a driftless random walk? Why?

**Problem 4.** Three labels span days 0–2, 1–2 and 2–4. Compute the concurrency on each day and each label's average uniqueness.

**Problem 5.** Explain why using $\sigma_t$ computed from the returns between $t$ and $t+h$ (instead of before $t$) to set barrier widths would be a mistake.

## Solutions

**Solution 1.** Forward return $= 203/200 - 1 = 1.5\%$. No threshold: $+1$. Fixed $\tau = 2\%$: $|1.5\%| \le 2\%$, so $0$. Volatility-scaled: $\tau_t = 0.5 \times 0.01 \times \sqrt{10} \approx 0.0158$, i.e. 1.58%; $1.5\% \le 1.58\%$, so again $0$ (just barely).

**Solution 2.** Upper $= 80 \times 1.05 = 84$; lower $= 80 \times 0.95 = 76$. Days 1 and 2 are inside. Day 3 at 84.2 is at or above 84, so the label is $+1$ with exit time $t_1 = 3$. The timeout rule never comes into play because a horizontal barrier was hit first, so the label is $+1$ under either convention.

**Solution 3.** $k_{\text{dn}} = 1$, $k_{\text{up}} = 3$, $h = 20$ days. On a driftless random walk, the nearer barrier is hit first more often. Roughly, for a driftless walk started between two barriers, the probability of hitting the upper barrier first is (distance to lower)/(total distance) $= 1/(1+3) = 25\%$, ignoring the time limit. So expect many more $-1$ labels than $+1$ labels (and some timeouts). A model trained on these labels must beat a base rate far from 50/50, which matters when you evaluate its accuracy (Lesson 7).

**Solution 4.** Concurrency: day 0: 1 (label A only); day 1: 2 (A, B); day 2: 3 (A, B, C); day 3: 1 (C); day 4: 1 (C). Uniqueness: A (days 0–2): $(1 + 1/2 + 1/3)/3 = 1.8333/3 \approx 0.611$. B (days 1–2): $(1/2 + 1/3)/2 \approx 0.417$. C (days 2–4): $(1/3 + 1 + 1)/3 \approx 0.778$.

**Solution 5.** That volatility uses information from the future: at time $t$ you do not yet know how volatile the next $h$ days will be. The label would then encode future information in the barrier widths (for instance, barriers become wide exactly when the future turns out turbulent, making timeouts artificially common in crises). Labels may look forward by design (they are what you predict), but every input that defines the trade at time $t$, including the barrier widths, must be known at time $t$. Otherwise the labels describe trades that could never have been set up.

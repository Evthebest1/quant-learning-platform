---
title: "Participation and POV: Trading With the Market's Rhythm"
order: 3
est_minutes: 26
---

## Theory

VWAP (Lesson 2) follows a volume *forecast* made before the day starts. If the forecast is wrong, the schedule is wrong. A **percent-of-volume** algorithm (POV, also called a **participation** or **inline** algorithm) fixes this by reacting to the volume that actually happens: it simply tries to be a fixed fraction of the market's trading, all the time. This lesson covers how POV works, what the participation rate controls, and its biggest weakness — you don't know when (or whether) you'll finish.

### Step 1: The idea in one sentence

"Be 10% of everything that trades until I'm done." If the market trades 50,000 shares in the next ten minutes, a 10% POV algorithm wants roughly 5,000 of them to be its own. If the market goes quiet, it slows down; if volume explodes, it speeds up.

The **participation rate** $r$ is the one number you choose. Typical values run from about 3–5% (patient, low impact) to 20–30% (aggressive).

### Step 2: The arithmetic of "10% of volume"

There is a small trap here. Your own trades show up on the public tape and are part of total volume. If others trade $V$ shares and you trade $q$, your participation is

$$r = \frac{q}{V + q}$$

Solving for how much you should trade given what others did:

$$q = \frac{r}{1 - r}\, V$$

At $r = 10\%$, you trade $0.1/0.9 \approx 11.1\%$ of *other* traders' volume. An algorithm that naively trades 10% of observed volume on each print ends up at $0.1/1.1 \approx 9.1\%$ of total volume. It sounds pedantic, but over a large order it shifts the finish time noticeably.

### Step 3: How long will the order take?

If the day's average daily volume is ADV and today is typical, a POV order for $Q$ shares needs the market's total volume to reach $Q/r$ (so that your share of it equals $Q$). As a fraction of a normal day:

$$\text{fraction of day's volume needed} = \frac{Q}{r \cdot \text{ADV}}$$

A number: $Q = 300{,}000$, ADV $= 3{,}000{,}000$, $r = 15\%$. The market needs to trade $300{,}000/0.15 = 2{,}000{,}000$ shares, which is two-thirds of a normal day's volume. Because volume is U-shaped (Lesson 2), two-thirds of the *volume* is not two-thirds of the *clock*: starting at the open, you'd finish somewhere in the mid-afternoon.

The key point: the end time is not fixed. It depends on how busy the market turns out to be.

### Step 4: What the participation rate trades off

Choosing $r$ is the impact-versus-risk decision from Lesson 1, in a single dial:

- **Higher $r$** means you finish sooner, so less timing risk and less chance the price runs away. But you are a larger fraction of each moment's liquidity, so impact per share is higher. Lesson 5 shows impact grows with how much you trade relative to volume.
- **Lower $r$** means small impact, but the order takes longer, carries more price risk, and may not finish.

A useful rule of thumb on desks: below about 5% participation you are mostly invisible; above about 20–25% you are a dominant participant, and the market will notice.

### Step 5: Completion risk

Because POV follows actual volume, a quiet day can leave the order unfinished at the close. The algorithm has done nothing wrong — it traded exactly 10% of volume — but the manager now holds a partially filled order, and the unfilled part carries opportunity cost (Lesson 1). This is **completion risk**.

Real POV algorithms add controls to manage it:

- **End time with catch-up**: a deadline; if the algorithm is behind, it is allowed to raise its rate toward a maximum.
- **Min and max rate**: a band, e.g. "between 8% and 20%", instead of one number.
- **Price limit**: stop buying above a set price. This caps what you pay but *increases* completion risk, since the algorithm stops exactly when the price is running away.

Each control is a choice about which risk the manager would rather carry: the risk of not finishing, or the risk of paying too much to finish.

### Step 6: Weaknesses of following volume

POV reacts to volume, and volume is not neutral information:

- **Chasing momentum.** Volume spikes often come with big price moves — someone large is trading, or news hit. A POV buyer speeds up precisely when the price is jumping, often in the wrong direction for them.
- **Block prints.** A single 500,000-share block trade reported to the tape would tell a 10% POV algorithm to buy about 55,000 shares immediately. Real algorithms exclude large block prints or cap how much they can trade in any short window.
- **Predictability.** An algorithm that reliably trades a fixed fraction of volume leaves a footprint. Other traders can detect a persistent 10% buyer and trade ahead of it. Algorithms add randomness to child order sizes and timing to blur the pattern (more on information leakage in Lesson 6).

### Step 7: POV versus VWAP

On a normal day, a POV algorithm and a full-day VWAP algorithm trade in similar shapes, since both follow volume. The difference is what they fix:

- **VWAP fixes the end time** (the whole window) and lets the participation rate vary if volume is off-forecast.
- **POV fixes the participation rate** and lets the end time vary.

A desk picks VWAP when "done by the close" matters most, and POV when "don't be more than X% of the market" matters most — often for large orders in less liquid names, where exceeding a participation threshold is the main source of damage.

## Examples

### Example 1: Simulating completion risk

A 220,000-share order in a stock with ADV of 2,000,000 (11% of ADV) is run at 10% POV from the open. Market volume per bucket is the Lesson 2 profile, times a day-level factor (busy, normal or quiet day), times random bucket-level noise. We simulate 2,000 days of each type.

```python
import numpy as np

rng = np.random.default_rng(7)
profile = np.array([12, 9, 7, 6, 5, 4.5, 4.5, 5, 5.5, 6, 7, 9.5, 19]) / 100
adv = 2_000_000                  # average daily volume
order = 220_000                  # 11% of ADV
rate = 0.10                      # participate in 10% of market volume

def run_pov(day_factor):
    # market volume per bucket = profile * ADV * (today's activity) * noise
    vol = profile * adv * day_factor * rng.lognormal(0, 0.25, size=13)
    done = 0.0
    for v in vol:
        # our prints add to the tape, so to be 10% of total we trade r/(1-r) of the others
        done += min(rate / (1 - rate) * v, order - done)
    return done

for f in [1.3, 1.0, 0.7]:
    fills = [run_pov(f) for _ in range(2000)]
    finished = np.mean([x >= order for x in fills])
    print(f"day volume x{f}: avg filled {np.mean(fills)/order:6.1%}, "
          f"finished {finished:6.1%} of days")
```

```
day volume x1.3: avg filled 100.0%, finished 100.0% of days
day volume x1.0: avg filled  98.5%, finished  68.0% of days
day volume x0.7: avg filled  73.0%, finished   0.0% of days
```

On a normal day, the order is only just achievable: it finishes about two days in three, and on the others it falls a little short. On a quiet day (70% of normal volume), it never finishes and leaves about a quarter of the order undone. On a busy day there is plenty of room.

*Why this matters on a desk:* the trader looks at $Q/(r \cdot \text{ADV})$ before starting. Here it is $220{,}000/200{,}000 = 1.1$, meaning a normal day is not quite enough; the trader should either raise the rate, add an end-time catch-up, or warn the manager that the order will probably spill into tomorrow.

![Cumulative fills of a 220k-share order at 10% POV: a busy day finishes early, a quiet day ends only 70% done](/diagrams/stage-4/execution-algorithms/03-pov-completion.svg)

### Example 2: When does a POV order finish?

$Q = 300{,}000$, ADV $= 3{,}000{,}000$, $r = 15\%$, starting at the open on a typical day. Total market volume needed: $300{,}000/0.15 = 2{,}000{,}000$, i.e. $66.7\%$ of the day's volume. Using the cumulative profile from Lesson 2's Example 1, 64.5% of volume has traded by the end of the 14:00 bucket and 71.5% by the end of the 14:30 bucket. So the order finishes during the 14:30–15:00 half hour, roughly five hours into a 6.5-hour day.

### Example 3: A volume spike

A 10% POV buyer is running quietly when, at 11:00, a 400,000-share block prints on the tape. A naive algorithm would try to buy $400{,}000 \times 0.1/0.9 \approx 44{,}444$ shares at once — perhaps ten times its usual pace — just as the price may be reacting to the block. A well-built algorithm treats the block as an outlier: it excludes prints above a size threshold from the volume count, or caps its own trading in any five-minute window. The general lesson: "follow the volume" needs guard rails, because the volume itself can be a signal of danger.

## Problems

**Problem 1.** A POV algorithm runs at 20%. In the last hour, other traders traded 400,000 shares. How many shares should the algorithm have traded? Verify that this is 20% of total volume.

**Problem 2.** A 250,000-share order in a stock with ADV of 5,000,000 is run at 10% POV from the open. What fraction of a normal day's volume must trade before it finishes? Using the Lesson 2 profile (cumulative 48% after the 12:30 bucket, 53% after the 13:00 bucket), in which half hour does it finish?

**Problem 3.** The same order must be completed by the close at no more than 10% participation. Below what fraction of normal daily volume will it fail to finish? If today's volume is 40% of normal, what fraction of the order gets done?

**Problem 4.** An algorithm is meant to run at 10% participation but each time it simply trades 10% of the volume *printed by others*. What is its actual participation in total volume? If it is meant to be at 25% and makes the same mistake, what is its actual participation?

**Problem 5.** Bad news hits a stock at 11:00 and its volume triples for the rest of the day while the price falls fast. You are running a sell order. Compare what a full-day VWAP algorithm and a 10% POV algorithm will do in the next hour, and give one advantage and one disadvantage of each.

## Solutions

**Solution 1.** $q = \frac{r}{1-r}V = \frac{0.2}{0.8} \times 400{,}000 = 100{,}000$ shares. Check: total volume is $500{,}000$, and $100{,}000/500{,}000 = 20\%$.

**Solution 2.** Market volume needed: $250{,}000/0.10 = 2{,}500{,}000$, which is 50% of ADV. Cumulative volume passes 50% after 48% (end of 12:30 bucket) and before 53% (end of 13:00 bucket), so the order finishes in the 13:00–13:30 half hour.

**Solution 3.** At 10%, the order fills $0.10 \times (\text{total day volume})$. To reach 250,000 you need total volume of at least 2,500,000, i.e. 50% of normal. Below half a normal day, it cannot finish. At 40% of normal, total volume is 2,000,000 and the algorithm gets 200,000 shares, which is 80% of the order; the remaining 50,000 shares carry opportunity cost.

**Solution 4.** It trades $q = 0.1V$ where $V$ is others' volume, so its share of total is $0.1V/(V + 0.1V) = 0.1/1.1 \approx 9.09\%$. At 25%: $0.25/1.25 = 20\%$. The error grows with the rate; at high rates the algorithm is materially slower than intended.

**Solution 5.** VWAP follows its pre-set forecast, so it keeps selling at the scheduled pace: it will *not* speed up with the volume. POV triples its selling pace, since it stays at 10% of a market that is three times busier. VWAP advantage: it doesn't pile into a crashing, possibly overshooting market. VWAP disadvantage: its participation rate collapses relative to actual volume, so it falls behind the price move and sells the rest later at worse prices if the fall continues. POV advantage: it uses the extra liquidity to get out while it is available and keeps its impact footprint at 10%. POV disadvantage: it sells hardest exactly when prices are moving fastest against a seller, which can mean selling near the bottom of an overreaction.

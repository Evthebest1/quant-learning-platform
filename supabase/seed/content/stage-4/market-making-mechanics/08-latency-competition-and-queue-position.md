---
title: "Latency, Competition and Queue Position"
order: 8
est_minutes: 30
---

## Theory

The models so far treated a quote as a price and a size. In a real electronic market, a quote is also a *place in line*. Two market makers showing the same bid at the same price do not get the same fills: the one who got there first trades first. And a quote that was right a millisecond ago can be wrong now, so whoever updates fastest avoids losses the others take. This lesson explains why speed and queue position are central to modern market making, not a sideshow.

### Step 1: Price-time priority — the queue

Recall the order book from Stage 2 (Market Microstructure, "The Order Book"): at each price level, resting limit orders wait to be filled. Most equity and many futures exchanges use **price-time priority**, also called FIFO (first in, first out):

1. Better prices trade first (a higher bid beats a lower one).
2. At the same price, orders that arrived earlier trade first.

So at a given price level there is a **queue**. If 3,000 shares are ahead of your 100-share bid, 3,000 shares must trade (or be cancelled) at that price before you get anything. Your **queue position** is how much volume sits ahead of you.

Some markets use **pro-rata** allocation instead: an incoming order is shared among all resting orders at the best price in proportion to their size. There, time matters less and size matters more, which encourages posting large orders. Some interest-rate futures have used pro-rata or hybrid rules; most equity markets are FIFO.

### Step 2: Why the front of the queue is valuable — fill rate

The obvious benefit: the front of the queue gets filled more often. If market sell orders arrive at random with random sizes, an order at the front gets filled by almost any arriving order, while an order behind 4,000 shares needs a lot of volume to reach it. Example 2 simulates this: with orders arriving on average every 10 seconds and averaging 300 shares, the chance of a fill within a minute is essentially 100% at the front but about 3% behind 4,000 shares.

Queue position is lost easily. On most exchanges, changing an order's price means cancelling it and joining the back of the queue at the new price. (Reducing size typically keeps priority; increasing it usually does not.) This makes every requote costly: Lesson 4's skewing, done naively, throws away queue position each time.

### Step 3: Why the front of the queue is valuable — fill quality

The less obvious benefit is subtler and more important. Think about *which* orders reach you.

- At the **front**, you are filled by the normal stream of small orders, most of them uninformed.
- At the **back**, you are filled only when an order big enough to eat the whole queue arrives. Large, aggressive orders that sweep a level are disproportionately informed or urgent, and the price tends to move further after them.

So the back of the queue gets both fewer fills *and* worse fills — a direct instance of Lesson 5's winner's curse. A worked number: suppose front-of-queue fills have a 60-second markout of $0.005 - 0.002 = 0.003$ per share (half-spread minus adverse selection), while back-of-queue fills have $0.005 - 0.006 = -0.001$. Same price, same spread, opposite signs. Queue position alone decides whether quoting that level is profitable.

### Step 4: Tick size makes queues matter more or less

The **tick size** is the minimum price increment. When the tick is large compared with the natural spread (a low-priced, very liquid stock where the spread is always exactly one cent), the stock is **queue-constrained**: nobody can improve the price by a fraction of a cent, so competition happens entirely in the queue, which can be very long. Being early in line is everything.

When the tick is small relative to the spread (a high-priced stock, or crypto with tiny ticks), you can jump ahead simply by quoting one tick better. Queues are short and competition happens on price instead. Knowing which regime a product is in tells a desk whether to invest in queue-management logic or in sharper pricing.

### Step 5: The speed race — stale quotes and being picked off

Now add time. When news arrives — a move in the index future, a trade in a related stock — every resting quote becomes **stale**: its price was set on old information. Two races start at once:

- Market makers race to **cancel** or update their stale quotes.
- Fast takers race to **trade against** the stale quotes before they are cancelled. This is often called **latency arbitrage** or "sniping".

If the fair value jumps up 0.03 and your 200-share ask is still resting at the old price, anyone who reaches it first buys from you at 0.03 below fair: a \$6 loss. These events happen thousands of times a day across a book. Being a little slower than the fastest competitor means systematically losing these races, which shows up as adverse selection concentrated at very short markout horizons (Lesson 5).

This is why market makers spend heavily on speed:

- **Colocation**: servers in the exchange's own data centre, metres from the matching engine.
- **Fast links between venues**: microwave and millimetre-wave radio between Chicago futures and New Jersey equity data centres, beating fibre because light travels faster through air than glass. The best fibre route gave round trips of roughly 13 milliseconds; microwave networks brought that to a bit over 8.
- **Hardware**: FPGAs and custom network cards that react to market data in well under a microsecond.

### Step 6: Why it matters — economics and design debates

Speed and queue position are not about earning more spread; they are about avoiding adverse selection and keeping good fills. In the Lesson 1 waterfall, they shrink the adverse-selection line. Since that line is often most of the gross spread, a small speed edge can be the difference between a profitable and an unprofitable market maker.

It is also why market making concentrates in a few firms: the fixed cost of competitive speed is large, and the race is winner-takes-most. Economists have argued that this race is socially wasteful — the prize is transferring stale-quote losses from slower to faster firms, which is ultimately paid for with wider spreads. One proposal (Budish, Cramton and Shim) is **frequent batch auctions**: collect orders over short intervals, such as a fraction of a second, and match them all at once at a single price, so being microseconds faster no longer wins. Some venues have introduced **speed bumps** (small deliberate delays on incoming orders) with a similar goal. For a quant, the practical lesson is simpler: the matching rules of each venue — priority, tick size, speed bumps, fees — shape which strategies can work there, and a market-making model that ignores them is incomplete.

## Examples

### Example 1: Pro-rata versus FIFO

A price level holds 10,000 shares, of which your order is 1,000 and you joined last. A 2,000-share market sell arrives.

- **FIFO**: the 9,000 shares ahead of you absorb it all. You get 0.
- **Pro-rata**: you get $2{,}000 \times 1{,}000/10{,}000 = 200$ shares.

Under pro-rata, posting a larger order increases your share of every incoming order, which is why pro-rata markets see large displayed sizes — and why participants sometimes post more than they really want, knowing they will only get a fraction.

### Example 2: Fill probability and fill quality by queue position

Sell market orders arrive with probability 0.1 each second, with exponentially distributed sizes averaging 300 shares. We rest a bid with some volume ahead of us and wait up to 60 seconds. We ignore cancellations ahead of us (which would help us move up).

```python
import numpy as np

rng = np.random.default_rng(8)
n_trials, horizon = 20_000, 60      # seconds we are willing to wait
p_order, mean_size = 0.1, 300       # a sell market order arrives w.p. 0.1 each second

for ahead in [0, 500, 1000, 2000, 4000]:
    filled, trigger_sizes = 0, []
    for _ in range(n_trials):
        queue = ahead
        for _ in range(horizon):
            if rng.random() < p_order:
                m = rng.exponential(mean_size)
                if m > queue:               # order reaches us (at least partly)
                    filled += 1
                    trigger_sizes.append(m)
                    break
                queue -= m                  # it ate part of the queue ahead of us
    avg = np.mean(trigger_sizes) if trigger_sizes else float("nan")
    print(f"ahead={ahead:>5}  P(fill in 60s)={filled / n_trials:.3f}  avg size of filling order={avg:6.0f}")
```

```
ahead=    0  P(fill in 60s)=0.998  avg size of filling order=   301
ahead=  500  P(fill in 60s)=0.931  avg size of filling order=   548
ahead= 1000  P(fill in 60s)=0.768  avg size of filling order=   627
ahead= 2000  P(fill in 60s)=0.372  avg size of filling order=   692
ahead= 4000  P(fill in 60s)=0.031  avg size of filling order=   796
```

Two effects. Fill probability collapses as the queue ahead grows. And the orders that do reach you get larger: at the front, a typical order of about 300 shares; at the back, the filling order averages nearly 800. If larger orders carry more information (Step 3), back-of-queue fills are systematically more toxic. The front row is better in both quantity and quality.

![Fill probability falling and average filling-order size rising as more shares sit ahead in the queue](/diagrams/stage-4/market-making-mechanics/08-queue-position.svg)

### Example 3: The cost of losing speed races

A market maker quotes 200 shares on each side in a stock where about 500 times a day the fair value jumps by 0.03 in one direction. Each time, if it loses the race to cancel, it is picked off for $200 \times 0.03 = 6$. If it loses 40% of races, the daily cost is $500 \times 0.40 \times 6 = 1{,}200$, or \$1,200 a day. Cutting the loss rate to 10\% saves $500 \times 0.30 \times 6 = 900$ a day, around \$225,000 a year over 250 days — in one stock. Across hundreds of stocks, that is the budget that justifies microwave links and FPGAs.

## Problems

**Problem 1.** Your bid has 1,500 shares ahead of it in a FIFO queue. Volume trades at your price level at an average of 50 shares per second and nobody ahead cancels. Roughly how long until your order starts to fill? How does the answer change if orders ahead cancel at an additional 25 shares per second?

**Problem 2.** A pro-rata level holds 25,000 shares; your order is 5,000. A 3,000-share market order arrives. How many shares do you receive? How many would you receive under FIFO if you were at the front? At the back?

**Problem 3.** Front-of-queue fills have a half-spread of 0.005 and adverse selection of 0.0015 per share; back-of-queue fills have the same half-spread and adverse selection of 0.0065. You get 70% of your fills at the front. What is your average PnL per share before fees? What if competition pushes you to 40% at the front?

**Problem 4.** Using Example 3's numbers, the market maker could instead halve its quoted size to 100 shares to limit pick-off losses. Compute the new daily pick-off cost at a 40% loss rate. What does it give up?

**Problem 5.** In Example 2, explain why the average size of the filling order is close to 300 when there is nothing ahead, and why it grows with the queue.

**Problem 6.** Explain how a frequent batch auction removes the advantage of being a few microseconds faster. Does it remove adverse selection entirely?

## Solutions

**Solution 1.** At 50 shares per second, $1{,}500/50 = 30$ seconds. If cancellations add 25 shares per second, the queue ahead shrinks at 75 shares per second, so $1{,}500/75 = 20$ seconds. Cancellations ahead of you are as good as trades for your queue position.

**Solution 2.** Pro-rata: $3{,}000 \times 5{,}000/25{,}000 = 600$ shares. FIFO at the front: all 3,000 (your order is 5,000, so the incoming order is fully absorbed by you). FIFO at the back: 20,000 shares are ahead, so you get 0.

**Solution 3.** Front: $0.005 - 0.0015 = 0.0035$. Back: $0.005 - 0.0065 = -0.0015$. With 70% at the front: $0.7(0.0035) + 0.3(-0.0015) = 0.00245 - 0.00045 = 0.0020$ per share. With 40% at the front: $0.4(0.0035) + 0.6(-0.0015) = 0.0014 - 0.0009 = 0.0005$ per share. Losing queue position cut the margin by 75%, with no change in quoted prices.

**Solution 4.** Each pick-off now costs $100 \times 0.03 = 3$, so the daily cost is $500 \times 0.40 \times 3 = 600$, half the previous \$1,200. The cost: half the size means roughly half the benign fills too, so spread capture also falls. Shrinking size scales the whole business down; getting faster improves its quality.

**Solution 5.** Order sizes are exponential with mean 300, which is memoryless: given that an order is larger than the queue $Q$ ahead of you, its expected size is $Q + 300$. With nothing ahead, every arriving order fills you and the average is just the mean, 300. With a queue, only orders bigger than the remaining queue reach you, so the ones that do are larger on average. (The averages in the output are below $\text{ahead} + 300$ because earlier orders have already eaten part of the queue.)

**Solution 6.** In a batch auction all orders arriving within the interval are treated as simultaneous and matched at one clearing price. A taker who sees news a few microseconds earlier cannot hit a stale quote before the market maker cancels, because both the take and the cancel land in the same batch and are processed together. Competition shifts from speed back to price. It does not remove adverse selection from genuinely informed traders — someone who knows more than the market for minutes or hours still profits — it only removes the component that comes from pure reaction speed.

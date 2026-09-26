---
title: "Deep Learning on Limit Order Book Data"
order: 8
est_minutes: 35
---

## Theory

Lesson 6 argued that deep learning earns its keep where there is a lot of data, real non-linear structure and a raw input that is hard to summarise by hand. The limit order book is the clearest example in trading. This lesson shows what the data looks like, which hand-made features a network has to beat, how the raw book is fed to a network, and why "we can predict the next price move" is not the same as "we can make money".

### Step 1: The raw data — snapshots and events

Recall the order book from Market Microstructure (The Order Book: Bids, Asks, and Depth): at every moment there is a queue of buy limit orders at each bid price and a queue of sell limit orders at each ask price. Two views of it are used as data:

- A **snapshot** lists the top $L$ price levels on each side with their sizes. With $L = 10$ that is 10 bid prices, 10 bid sizes, 10 ask prices and 10 ask sizes: **40 numbers** describing the book at one instant.
- The **event stream** records every change: a new limit order, a cancellation, a trade. Each event produces a new snapshot.

For a liquid stock or futures contract there can be hundreds of thousands to millions of book events per day. That volume is the first reason deep learning works better here than on daily returns: one day of one instrument can hold more samples than decades of daily data for thousands of stocks.

### Step 2: The target — the next mid-price move

The **mid-price** is the average of the best bid and best ask: $m = (P^b + P^a)/2$. The usual prediction task is: will the mid-price be higher, lower or about the same a short horizon ahead, measured in events (say the next 10 or 50) rather than in seconds?

A raw one-step comparison is very noisy, so a common trick is to **smooth** the future. Compare the current mid $m_t$ with the average of the next $k$ mids, $\bar m_t^{+}$:

$$\ell_t = \frac{\bar m_t^{+} - m_t}{m_t}$$

Then label **up** if $\ell_t > \alpha$, **down** if $\ell_t < -\alpha$, and **stationary** otherwise, for a small threshold $\alpha$. This three-class set-up is the standard benchmark task in the research literature. Since the mid often doesn't move at all over a few events, the stationary class is frequently the largest, which matters for evaluation (Step 6).

### Step 3: The hand-made features a network must beat

Before any network, desks already use simple book features with genuine short-term predictive power. Take a book with best bid 100.00 for 500 shares and best ask 100.01 for 200 shares.

- **Spread**: $P^a - P^b = 0.01$, one tick.
- **Top-of-book imbalance**:

$$I = \frac{Q^b - Q^a}{Q^b + Q^a} = \frac{500 - 200}{700} = 0.43$$

where $Q^b$ and $Q^a$ are the sizes at the best bid and best ask. $I$ runs from $-1$ to $+1$. Intuition: the thin ask queue (200 shares) is more likely to be eaten through than the thick bid queue, so the next move is more likely up.

- **Microprice**: the mid weighted towards the side that is likely to be hit:

$$m^{\text{micro}} = \frac{P^a Q^b + P^b Q^a}{Q^b + Q^a} = \frac{100.01 \times 500 + 100.00 \times 200}{700} = 100.00714$$

It sits above the mid of 100.005, closer to the ask, because buying pressure dominates.

- **Order-flow imbalance (OFI)**: how much net buying pressure arrived at the top of the book between two snapshots. Cont, Kukanov and Stoikov (2014) defined it event by event: bid size added (or the bid price moving up) counts as positive, ask size added (or the ask price moving down) counts as negative, with the matching rules for queues that shrink or levels that disappear (Example 2 codes the exact formula). They found short-horizon price changes are roughly linear in OFI, which makes it a strong baseline.

These are the order-flow ideas met in Market Making Mechanics (Toxic Flow and Order-Flow Analysis). A deep model is only worth deploying if it beats a logistic regression on features like these (Lesson 6's baseline rule).

![Order book bars: a thick 500-share bid vs a thin 200-share ask pulls the microprice above the mid](/diagrams/stage-5/deep-learning-and-sequence-models/08-book-imbalance-microprice.svg)

### Step 4: Feeding the raw book to a network

The deep-learning bet is that the network can find better combinations of the raw 40 numbers, and of how they evolve, than the hand-made features capture. The standard input is the last $T$ snapshots stacked into a $T \times 40$ array, for example $T = 100$: 4,000 numbers per sample, like a small image with time on one axis and book levels on the other.

Preprocessing matters as much as architecture:

- **Prices relative to the mid, in ticks.** A bid at 99.98 when the mid is 100.005 becomes "2.5 ticks below mid". The raw level (100 versus 3,500) carries no information about the next move and would make every stock look different.
- **Sizes on a comparable scale.** Take logs, or z-score each size with statistics from a *trailing* window (never the whole day, which leaks the future, Lesson 6).

A well-known architecture from 2019, **DeepLOB** (Zhang, Zohren and Roberts), shows how the pieces from this module combine:

1. **Convolutions across the levels** (Lesson 4): a first filter combines each price with its size, the next combines bid and ask at the same level, then across levels. These are learned versions of features like imbalance.
2. **Convolutions across time** with several filter lengths in parallel, to pick up patterns over different numbers of events.
3. **An LSTM** (Lesson 3) on top to carry memory across the window, then a softmax over up, stationary, down.

Attention-based variants (Lesson 5) are used too, but with long event windows the $T^2$ cost of attention is a real constraint.

![DeepLOB pipeline: raw book, convolution across levels, convolution across time, LSTM memory, softmax up/flat/down](/diagrams/stage-5/deep-learning-and-sequence-models/08-deeplob-pipeline.svg)

### Step 5: Why deep learning works better here

Three reasons, each the opposite of the daily-returns problem (Lesson 2, Step 6):

1. **Data volume.** Millions of labelled events, and not just millions of rows. Consecutive windows overlap heavily, just as in Lesson 6, so the number of *independent* samples is smaller than the row count, but still enormous.
2. **Stronger signal.** At a horizon of a few events, the book really does push the price. A queue about to be exhausted is a mechanical reason for the next move, not a faint statistical tendency.
3. **Stable structure.** The mechanics of queues are much the same across stocks and years. Research by Sirignano and Cont (2019) found that a model trained on many stocks pooled together predicted well on stocks it had never seen, evidence of "universal" features of price formation. Pooling across instruments is both a data multiplier and a guard against overfitting one stock's quirks.

### Step 6: The catch — prediction is not profit

Suppose a model predicts the direction of the next mid move with 65% accuracy. To profit by trading on it as a **taker** (crossing the spread with market orders), you buy at the ask and later sell at the bid. Relative to the mid-to-mid move you are predicting, the round trip costs one full spread, plus fees. If the predicted move is half a tick and the spread is one tick, even a perfect prediction loses money.

In general, with hit rate $p$, typical mid move $\Delta$ and round-trip cost $c$ (spread plus fees), the expected profit per trade is

$$\text{profit} = (2p - 1)\,\Delta - c$$

which is positive only if $p > \tfrac{1}{2} + \tfrac{c}{2\Delta}$. With $c = \Delta$, you would need $p > 1$: impossible.

So where do these models create value? Mostly **inside** other activities:

- **Execution** (Execution Algorithms): a child order to buy can wait if the model expects the price to tick down, and cross the spread now if it expects an up-move. The cost of trading is already committed; the model saves a fraction of a tick on each order.
- **Market making** (Market Making Mechanics, Quoting and Skewing): a market maker earns the spread instead of paying it, and uses the prediction to skew quotes or pull an order about to be run over by informed flow.
- **Latency.** A prediction is only useful if it arrives before the event it predicts. A large network that needs milliseconds may lose to a simple linear signal computed in microseconds (Market Making Mechanics, Latency, Competition and Queue Position).

Evaluation must reflect this. Report accuracy per class, not just overall accuracy (if 70% of labels are stationary, predicting "stationary" every time scores 70% and is useless), and always convert the forecast into the trading decision it will drive, with costs.

## Examples

![Profit per trade vs hit rate for a 1-tick spread: moves of 2 ticks break even at 75%, moves of 0.5 ticks always lose](/diagrams/stage-5/deep-learning-and-sequence-models/08-profit-vs-hit-rate.svg)

### Example 1: Book features from a three-level snapshot

```python
import numpy as np

bid_px = np.array([100.00, 99.99, 99.98]); bid_sz = np.array([500, 800, 1200])
ask_px = np.array([100.01, 100.02, 100.03]); ask_sz = np.array([200, 600, 900])

spread = ask_px[0] - bid_px[0]
mid = (ask_px[0] + bid_px[0]) / 2
imb1 = (bid_sz[0] - ask_sz[0]) / (bid_sz[0] + ask_sz[0])
imb3 = (bid_sz.sum() - ask_sz.sum()) / (bid_sz.sum() + ask_sz.sum())
micro = (ask_px[0] * bid_sz[0] + bid_px[0] * ask_sz[0]) / (bid_sz[0] + ask_sz[0])

print(f"spread {spread:.2f}  mid {mid:.3f}")
print(f"level-1 imbalance {imb1:.4f}  3-level imbalance {imb3:.4f}")
print(f"microprice {micro:.5f}")
```

Output:

```
spread 0.01  mid 100.005
level-1 imbalance 0.4286  3-level imbalance 0.1905
microprice 100.00714
```

The top of the book leans strongly to the buy side ($I = 0.43$), so the microprice (100.00714) sits well above the mid. Adding levels 2 and 3 tells a milder story: 2,500 shares bid against 1,700 offered, an imbalance of $800/4{,}200 = 0.19$. Which depth matters, and how much weight each level deserves, is exactly the kind of question a convolutional layer across levels can learn from data instead of guessing.

### Example 2: Order-flow imbalance, event by event

Five successive states of the top of the book. For each event we compute the OFI contribution from the Cont–Kukanov–Stoikov rules: on the bid side, add the new bid size if the bid price did not fall, and subtract the old bid size if the bid price did not rise; on the ask side, the mirror image with opposite signs.

```python
import numpy as np

# top of book after each event: bid price, bid size, ask price, ask size
book = np.array([
    [100.00, 500, 100.01, 200],   # start
    [100.00, 650, 100.01, 200],   # new buy limit order joins the bid
    [100.00, 650, 100.01, 120],   # market buy takes 80 from the ask
    [100.00, 650, 100.02, 600],   # ask level emptied: best ask moves up
    [100.01, 300, 100.02, 600],   # new bid inside the spread
])

def ofi_step(prev, cur):
    pb0, qb0, pa0, qa0 = prev
    pb1, qb1, pa1, qa1 = cur
    e = qb1 * (pb1 >= pb0) - qb0 * (pb1 <= pb0)     # bid side: demand added
    e += -qa1 * (pa1 <= pa0) + qa0 * (pa1 >= pa0)   # ask side: supply removed
    return e

steps = [ofi_step(book[i - 1], book[i]) for i in range(1, len(book))]
print("OFI per event:", [int(s) for s in steps], " total:", int(sum(steps)))
mids = (book[:, 0] + book[:, 2]) / 2
print("mid prices:", np.round(mids, 3))
```

Output:

```
OFI per event: [150, 80, 120, 300]  total: 650
mid prices: [100.005 100.005 100.005 100.01  100.015]
```

Reading each event: (1) prices unchanged, bid queue grows by 150, so $+150$. (2) The ask queue shrinks by 80, supply removed, so $+80$. (3) The ask price rises: the whole old ask queue of 120 has gone, counted $+120$, and the new, higher ask level doesn't count against it because the ask price did not fall. (4) The bid price rises to 100.01 with 300 shares: $+300$, and the old bid is not subtracted because the bid price did not stay put or fall. All four events push the same way, total OFI is $+650$, and the mid rises from 100.005 to 100.015, one full tick. Summing OFI over a window gives one number that a linear model can relate to the next price change; a network sees the same raw events and can learn non-linear versions of it.

### Example 3: 78% accuracy, still losing money as a taker

We simulate a market where imbalance genuinely predicts the next mid move: the probability of an up-move is $0.5 + 0.3I$. The mid moves by half a tick; the spread is one tick. We trade the sign of the imbalance, first on every event, then only when $|I| > 0.9$.

```python
import numpy as np

rng = np.random.default_rng(42)
n = 200_000
imb = rng.uniform(-1, 1, n)                       # order-book imbalance before each move
up = rng.random(n) < 0.5 + 0.3 * imb              # next mid move is up with this probability
move = np.where(up, 0.5, -0.5)                    # mid moves half a tick (spread = 1 tick)

for thresh in (0.0, 0.9):
    sel = np.abs(imb) > thresh                    # only trade when the signal is strong
    pred = np.sign(imb[sel])
    hit = np.mean(pred == np.sign(move[sel]))
    gross = np.mean(pred * move[sel])             # ticks captured per trade, mid to mid
    net = gross - 1.0                             # a taker pays the full 1-tick spread round trip
    print(f"|imb| > {thresh}: trades {sel.sum():6d}  hit rate {hit:.3f}  "
          f"gross {gross:+.3f} ticks  net of spread {net:+.3f} ticks")
```

Output:

```
|imb| > 0.0: trades 200000  hit rate 0.649  gross +0.149 ticks  net of spread -0.851 ticks
|imb| > 0.9: trades  20005  hit rate 0.783  gross +0.283 ticks  net of spread -0.717 ticks
```

The theory predicts these numbers. Over all events, $|I|$ averages 0.5, so the hit rate is $0.5 + 0.3 \times 0.5 = 0.65$ and the gross gain is $(2 \times 0.65 - 1) \times 0.5 = 0.15$ ticks. Trading only strong signals ($|I|$ averaging 0.95) lifts the hit rate to about 0.785 and the gain to about 0.285 ticks. Both are genuine, statistically overwhelming predictions, and both lose between 0.7 and 0.85 ticks per round trip, because the move they predict is smaller than the spread. The break-even hit rate is $\tfrac{1}{2} + \tfrac{1}{2 \times 0.5} = 1.5$: unreachable. The same signal is valuable to a market maker who *earns* the spread and uses $I$ to avoid being run over, or to an execution algorithm deciding whether to cross now or wait.

## Problems

**Problem 1.** The best bid is 25.00 for 3,000 shares and the best ask is 25.01 for 1,000 shares. Compute the spread, the mid, the top-of-book imbalance and the microprice. Which way does the microprice lean, and why?

**Problem 2.** The top of the book goes from (bid 50.00 × 400, ask 50.02 × 300) to (bid 50.00 × 250, ask 50.02 × 500). Compute the OFI contribution of this change. Then do the same for a change from (bid 50.00 × 400, ask 50.02 × 300) to (bid 50.01 × 100, ask 50.02 × 300). Interpret each sign.

**Problem 3.** The current mid is 50.000 and the next five mids are 50.000, 50.005, 50.010, 50.010 and 50.015. Compute the smoothed label value $\ell_t$ in basis points. What is the class label with $\alpha = 1$ basis point, and with $\alpha = 2$ basis points?

**Problem 4.** A model reads the last 100 snapshots of a 10-level book. How many numbers are in one input sample? If the first layer were a dense layer with 64 neurons, how many parameters would it have? Why do architectures like DeepLOB start with small convolutions across levels instead?

**Problem 5.** A model predicts the direction of the mid-price move over the next 50 events, and the typical move at that horizon is 2 ticks. The spread is 1 tick and the exchange fee is 0.2 ticks per side. Using $p > \tfrac{1}{2} + \tfrac{c}{2\Delta}$, what hit rate does a taker strategy need to break even, with and without fees?

**Problem 6.** On a test set, 70% of labels are stationary, 15% up and 15% down. Model X has 71% overall accuracy. What accuracy does the trivial "always stationary" model get? Name a better way to evaluate Model X, and explain why the evaluation should end in a trading decision.

## Solutions

**Solution 1.** Spread: $25.01 - 25.00 = 0.01$, one tick. Mid: $25.005$. Imbalance: $(3{,}000 - 1{,}000)/4{,}000 = 0.5$. Microprice: $(25.01 \times 3{,}000 + 25.00 \times 1{,}000)/4{,}000 = (75{,}030 + 25{,}000)/4{,}000 = 25.0075$. It leans towards the ask, above the mid, because the bid queue is three times the ask queue: the 1,000-share ask is much more likely to be consumed first, which would lift the mid.

**Solution 2.** First change: prices unchanged on both sides. Bid side: $+250 - 400 = -150$ (the bid queue shrank by 150). Ask side: $-500 + 300 = -200$ (ask queue grew by 200). OFI $= -350$: net selling pressure, since buyers withdrew and sellers added supply. Second change: the bid price rose to 50.01, so add the new bid size and don't subtract the old one: $+100$. Ask unchanged: $-300 + 300 = 0$. OFI $= +100$: a buyer stepped inside the spread, which is buying pressure even though the new queue is small.

**Solution 3.** Average of the next five mids: $(50.000 + 50.005 + 50.010 + 50.010 + 50.015)/5 = 250.040/5 = 50.008$. $\ell_t = (50.008 - 50.000)/50.000 = 0.00016 = 1.6$ basis points. With $\alpha = 1$ bp: $1.6 > 1$, label up. With $\alpha = 2$ bp: $|1.6| < 2$, label stationary. The threshold choice directly changes the class balance and so what the model learns: too small and noise gets labelled as moves; too large and almost everything is stationary.

**Solution 4.** $100 \times 10 \times 4 = 4{,}000$ numbers. A dense layer: $4{,}000 \times 64 + 64 = 256{,}064$ parameters in the first layer alone. Small convolutions reuse the same few weights at every level and every time step (Lesson 4), so the first layers have only tens or hundreds of parameters. They also build in structure we believe in: a price should be read with its size, and bid and ask at the same level belong together. Fewer parameters with the right structure means less overfitting and features that transfer across stocks.

**Solution 5.** Without fees, $c = 1$ tick: $p > 0.5 + 1/(2 \times 2) = 0.75$. With fees of 0.2 ticks on each of two trades, $c = 1.4$ ticks: $p > 0.5 + 1.4/4 = 0.85$. Directional accuracy of 75–85% at a 50-event horizon is far beyond what realistic models achieve, so taking liquidity on this signal alone is unlikely to work. The same forecast used to time execution or skew market-making quotes doesn't have to clear this bar.

**Solution 6.** Always predicting stationary scores 70%, so Model X's 71% is barely better, and it may be almost entirely predicting stationary. Better evaluation: a confusion matrix and per-class precision and recall (or the F1 score averaged across classes), focusing on the up and down classes, which are the ones that would trigger action. Finally, run the predictions through the intended use (an execution or market-making simulation with realistic spreads, fees and latency) and measure the saving or P&L. The model is valuable only if that number beats the version using simple features like imbalance and OFI.

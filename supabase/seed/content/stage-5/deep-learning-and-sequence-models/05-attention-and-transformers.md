---
title: "Attention and Transformers"
order: 5
est_minutes: 35
---

## Theory

The transformer is the architecture behind every large language model, and increasingly behind time-series and cross-asset models too. Its core operation, attention, is surprisingly simple: a weighted average where the weights are computed from the data itself. This lesson computes attention by hand on a three-day example, then assembles the pieces into a transformer.

### Step 1: The idea — look back directly instead of remembering

An RNN (Lesson 3) squeezes the entire past into one hidden vector, and has to carry information step by step, with the vanishing-gradient problem that brings. **Attention** takes another route: at every time step, look directly at *all* earlier steps, decide how relevant each one is, and take a relevance-weighted average of what they contain.

A trader's analogy is **analogue forecasting**: "find past days that looked like today, and average what happened after them." If today resembles days 3 and 7 much more than day 5, those days get most of the weight. Attention is a learned, differentiable version of that search.

### Step 2: Queries, keys and values

Attention borrows the vocabulary of a lookup table. Each time step produces three vectors:

- a **query** $q$: "what am I looking for?"
- a **key** $k$: "what do I contain, for matching purposes?"
- a **value** $v$: "what do I hand over if selected?"

In an ordinary dictionary, a query matches exactly one key and you get exactly that key's value. Attention is a *soft* dictionary: the query is compared with every key, each comparison produces a weight, and the answer is a weighted average of all the values. Matching well means a bigger weight.

### Step 3: Scoring with dot products

The similarity between a query and a key is their dot product $q \cdot k$: large when they point the same way, zero when they are perpendicular, negative when opposed. For a query $q = (1, 0)$ and keys $k_1 = (1, 0)$, $k_2 = (0, 1)$, $k_3 = (1, 1)$, the scores are $1$, $0$, $1$.

The scores are then divided by $\sqrt{d_k}$, where $d_k$ is the length of the key vectors. Why: if query and key components are independent with unit variance, their dot product has variance $d_k$. With $d_k = 64$ scores would typically be around $\pm 8$, and the softmax in the next step would put almost all the weight on one key, which makes gradients nearly zero for all the others. Dividing by $\sqrt{d_k}$ keeps scores near unit scale. Here $d_k = 2$, so the scaled scores are $1/\sqrt{2} = 0.7071$, $0$, $0.7071$.

### Step 4: Softmax weights and the weighted average

The **softmax** (met in Lesson 1) turns scores into positive weights that sum to 1:

$$a_j = \frac{e^{s_j}}{\sum_i e^{s_i}}$$

For our scores: $e^{0.7071} = 2.0281$ and $e^0 = 1$, summing to $5.0562$, so the weights are $(0.4011, 0.1978, 0.4011)$. With values $v_1 = (1, 0)$, $v_2 = (0, 2)$, $v_3 = (3, 1)$, the output is

$$0.4011\,(1, 0) + 0.1978\,(0, 2) + 0.4011\,(3, 1) = (1.6044, 0.7967)$$

Stacking all queries as rows of a matrix $Q$, all keys in $K$ and all values in $V$, every time step's output is computed at once:

$$\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right) V$$

with the softmax taken along each row. This is **scaled dot-product attention**. Row $i$ of the softmax matrix says how much step $i$ attends to each step $j$.

![Attention on three keys: scaled scores 0.71, 0.00, 0.71 become weights 0.40, 0.20, 0.40 and a weighted-average output (1.60, 0.80)](/diagrams/stage-5/deep-learning-and-sequence-models/05-attention-weighted-average.svg)

### Step 5: Where Q, K and V come from, masks, and heads

Queries, keys and values are not given; they are learned linear maps of each step's input vector $x_t$: $q_t = W_Q x_t$, $k_t = W_K x_t$, $v_t = W_V x_t$. Training chooses $W_Q, W_K, W_V$ so that "similar in the ways that matter for the forecast" produces large scores. This is **self-attention**: the sequence attends to itself.

Two refinements:

- **Causal mask.** For forecasting, step $i$ must not see steps $j > i$. Before the softmax, set those scores to $-\infty$, so their weights become exactly zero. This is the same no-peeking rule as causal convolutions in Lesson 4, and language models use it too (each word sees only the words before it).
- **Multi-head attention.** Run several attention operations ("heads") in parallel with different $W_Q, W_K, W_V$, and concatenate their outputs. One head might track recent days, another might look for days with similar volatility, another for the same weekday.

![Two 3Ã—3 attention matrices: without a mask, days attend to the future; with a causal mask, future weights are zero](/diagrams/stage-5/deep-learning-and-sequence-models/05-attention-matrix-mask.svg)

### Step 6: Positional encoding — attention can't see order

Look at the formula again: nothing in it depends on *where* a step sits in the sequence. Shuffle the input days and the outputs are shuffled the same way, but otherwise identical. For language and time series order is everything, so the position must be added to the input. The original transformer adds a **positional encoding** vector to each input: for position $p$ and component pairs $i = 0, 1, \dots$,

$$\text{PE}(p, 2i) = \sin\!\left(\frac{p}{10000^{2i/d}}\right), \qquad \text{PE}(p, 2i+1) = \cos\!\left(\frac{p}{10000^{2i/d}}\right)$$

Each pair of components is a clock ticking at a different speed: the first pair rotates fast (distinguishes neighbouring days), later pairs slowly (distinguish months). A useful property: the dot product between two positions' encodings depends only on the distance between them, so "3 days ago" looks the same wherever you are in the series. Many modern models learn position vectors instead, or add calendar features (day of week, time to earnings) directly, which is often the better choice for financial data.

### Step 7: The transformer block, and its cost

A **transformer block** is: multi-head self-attention, then a small MLP applied to each step separately, with a residual connection (Lesson 4) and a normalisation layer around each. Stack a few (or, for LLMs, dozens, up to around a hundred in the largest) such blocks and you have a transformer.

The cost is the attention matrix: $n$ steps give an $n \times n$ matrix per head. A day of one-minute bars ($n = 390$) is $152{,}100$ entries per head, fine. A day of tick data with $100{,}000$ events would be $10^{10}$, which is why tick-level models downsample, use local windows, or use cheaper attention variants.

On desks, transformers show up in three places: language models reading news and filings (Lesson 7), cross-sectional models where each "token" is a stock and attention learns which stocks inform each other, and time-series forecasters. For daily return forecasting from price history alone, the same warning as always applies: more capacity means more capacity to fit noise, and Lesson 6's honest baselines come first.

## Examples

### Example 1: Full self-attention on three days, with and without a mask

We compute the attention matrix and outputs for three days, then repeat with a causal mask. Day 3's query is the $q = (1, 0)$ used in Steps 3 and 4.

```python
import numpy as np

Q = np.array([[0.0, 1.0], [1.0, 1.0], [1.0, 0.0]])   # one query per day
K = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])   # one key per day
V = np.array([[1.0, 0.0], [0.0, 2.0], [3.0, 1.0]])   # one value per day

def attention(Q, K, V, causal=False):
    S = Q @ K.T / np.sqrt(K.shape[1])                # scaled scores
    if causal:                                       # day i may not see day j > i
        S = np.where(np.triu(np.ones_like(S), k=1) == 1, -np.inf, S)
    A = np.exp(S - S.max(axis=1, keepdims=True))
    A = A / A.sum(axis=1, keepdims=True)             # softmax per row
    return A, A @ V

A, out = attention(Q, K, V)
print(np.round(A, 4)); print(np.round(out, 4))
A, out = attention(Q, K, V, causal=True)
print(np.round(A, 4)); print(np.round(out, 4))
```

Output:

```
[[0.1978 0.4011 0.4011]
 [0.2483 0.2483 0.5035]
 [0.4011 0.1978 0.4011]]
[[1.4011 1.2033]
 [1.7587 1.    ]
 [1.6044 0.7967]]
[[1.     0.     0.    ]
 [0.5    0.5    0.    ]
 [0.4011 0.1978 0.4011]]
[[1.     0.    ]
 [0.5    1.    ]
 [1.6044 0.7967]]
```

The third row of each matrix reproduces the hand calculation: weights $(0.4011, 0.1978, 0.4011)$, output $(1.6044, 0.7967)$. Without the mask, day 1 puts 40% of its weight on days 2 and 3, which is looking into the future. With the causal mask, day 1 can only see itself (weight 1), day 2 splits evenly between days 1 and 2 (their scaled scores are equal, $1/\sqrt{2}$ each), and day 3, the last day, is unaffected. Subtracting the row maximum before exponentiating is a standard trick that avoids overflow without changing the softmax.

### Example 2: Sinusoidal positional encodings

We build the encodings for 50 positions with $d = 4$ and check that similarity depends only on distance.

```python
import numpy as np

def pos_encoding(n_pos, d):
    P = np.zeros((n_pos, d))
    pos = np.arange(n_pos)[:, None]
    freq = 1.0 / 10000 ** (np.arange(0, d, 2) / d)
    P[:, 0::2] = np.sin(pos * freq)
    P[:, 1::2] = np.cos(pos * freq)
    return P

P = pos_encoding(50, 4)
print(np.round(P[:3], 4))
# similarity depends on the distance between positions, not where they are
print(round(P[3] @ P[5], 4), round(P[20] @ P[22], 4), round(P[20] @ P[30], 4))
```

Output:

```
[[ 0.      1.      0.      1.    ]
 [ 0.8415  0.5403  0.01    1.    ]
 [ 0.9093 -0.4161  0.02    0.9998]]
0.5837 0.5837 0.1559
```

With $d = 4$ there are two clocks: one at frequency 1 (components 0 and 1, i.e. $\sin p$, $\cos p$) and one at frequency $1/100$ (components 2 and 3). Positions 3 and 5 have exactly the same similarity as positions 20 and 22, because each sine/cosine pair contributes $\sin a \sin b + \cos a \cos b = \cos(a - b)$, which depends only on the gap. A gap of 10 gives a different value, so the model can tell "2 days ago" from "10 days ago".

### Example 3: Reading an attention matrix as a desk would

Suppose a cross-sectional transformer treats each of five bank stocks as a token and, on a given day, the attention row for Bank A is $(0.10, 0.55, 0.20, 0.05, 0.10)$ over Banks A to E. Then Bank A's updated representation is 55% built from Bank B's value vector. If Bank B just reported earnings, that is the model learning a **lead-lag** or information-spillover effect: news about one bank informs the forecast for its peers. Researchers inspect such matrices to sanity-check a model. But caution: attention weights show where information flowed inside one layer, not a causal explanation of the forecast, and with many layers and heads they can be misleading on their own.

## Problems

**Problem 1.** With keys $k_1 = (1, 0)$, $k_2 = (0, 1)$, $k_3 = (1, 1)$ and $d_k = 2$, compute the attention weights for the query $q = (2, 0)$. Compare with the weights for $q = (1, 0)$ from Step 4. What does scaling up a query do?

**Problem 2.** Query and key components are independent with mean 0 and variance 1, and $d_k = 64$. What is the standard deviation of $q \cdot k$, and of $q \cdot k/\sqrt{d_k}$? Why does the difference matter for training?

**Problem 3.** Verify by hand the second row of the causal attention matrix in Example 1, and the corresponding output.

**Problem 4.** Two input sequences of five daily returns end with the same return on day 5, but days 1 to 4 appear in a different order (say, a steady rise versus a steady fall into day 5). Explain why a transformer layer with no positional information and no mask gives exactly the same output at day 5 for both. Why is this a problem for markets?

**Problem 5.** An attention layer over one-minute bars covers a full trading day of 390 bars and has 8 heads. How many attention weights does one forward pass compute? What happens if you switch to 100,000 tick events per day?

## Solutions

**Solution 1.** Scaled scores: $(2, 0, 2)/\sqrt{2} = (1.4142, 0, 1.4142)$. Exponentials: $4.1133, 1, 4.1133$, sum $9.2266$. Weights: $(0.4458, 0.1084, 0.4458)$. For $q = (1, 0)$ they were $(0.4011, 0.1978, 0.4011)$. Doubling the query doubles every score, which makes the softmax more peaked: the mismatched key 2 falls from about 20% to about 11%. The model controls how "sharp" its attention is through the scale of queries and keys; very large scales approach a hard (argmax) lookup.

**Solution 2.** $q \cdot k = \sum_{i=1}^{64} q_i k_i$ is a sum of 64 independent terms, each with mean 0 and variance 1, so its variance is 64 and standard deviation 8. After dividing by $\sqrt{64} = 8$, the standard deviation is 1. Scores with spread $\pm 8$ push the softmax into saturation: one weight near 1, the rest near 0. There, the softmax's derivatives are almost zero, so the other keys receive almost no gradient and training stalls. Scaling keeps attention soft enough to learn from.

**Solution 3.** Day 2's query is $(1, 1)$. Scores against $k_1 = (1, 0)$ and $k_2 = (0, 1)$: $1$ and $1$, scaled to $0.7071$ each. Day 3 is masked ($-\infty$, weight 0). Softmax of two equal scores: $(0.5, 0.5)$. Output: $0.5\,(1, 0) + 0.5\,(0, 2) = (0.5, 1)$. This matches the row $[0.5, 1]$ in the output.

**Solution 4.** Without positions, each step's query, key and value depend only on its own input $x_t$. Day 5's output is $\sum_j a_j v_j$, where $a_j$ comes from the scores $q_5 \cdot k_j$. Day 5's input is the same in both sequences, so $q_5$ is the same; the other four days contribute the same set of (key, value) pairs, just listed in a different order; and a softmax-weighted sum doesn't depend on the order of its terms. So the output is identical. More generally, permuting the inputs just permutes the outputs. The model literally can't tell "rising into today" from "falling into today", or yesterday from last week. For markets, recency and order are the whole story (momentum, reversal, volatility clustering), so positional encodings or time features are essential.

**Solution 5.** Per head: $390^2 = 152{,}100$ weights. Eight heads: $1{,}216{,}800$ per layer per forward pass, which is cheap. With $100{,}000$ tick events: $10^{10}$ weights per head, $8 \times 10^{10}$ for eight heads, which is impractical in both memory and time. Solutions: aggregate ticks into bars or event windows, attend only within a local window (cost linear in $n$ times the window size), or use a convolutional/recurrent front end (Lessons 3 and 4) to compress the sequence before attention.

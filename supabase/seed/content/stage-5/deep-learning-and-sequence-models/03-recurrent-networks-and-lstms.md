---
title: "Recurrent Networks and LSTMs"
order: 3
est_minutes: 32
---

## Theory

Market data arrives as sequences: prices tick by tick, returns day by day, order-book snapshots every millisecond. The feed-forward networks of Lesson 1 take a fixed-size vector and have no notion of "before" and "after". Recurrent networks were built to read sequences one step at a time while carrying a memory. This lesson explains how they work, why the basic version forgets almost everything, and how the LSTM fixes that.

### Step 1: The problem with fixed windows

The simplest way to feed a time series to an MLP is a **lag window**: to predict tomorrow, give it the last 20 returns as 20 separate inputs. This works but has two flaws. First, the window length is a hard cut: something that happened 21 days ago is invisible. Second, the network has separate weights for "return 3 days ago" and "return 4 days ago", so a pattern it learns at one position has to be relearned at every other position. Both waste the little data finance gives you.

What we want is a model that reads one observation at a time, updates a running summary, and uses the same rule at every step. You already know one: an exponential moving average, $m_t = (1 - a)\,m_{t-1} + a\,x_t$. A recurrent network is a learned, nonlinear generalisation of exactly that.

### Step 2: The hidden state

A **recurrent neural network** (RNN) keeps a vector $h_t$, the **hidden state**, which summarises everything it has seen up to time $t$. At each step it combines the previous state with the new input:

$$h_t = \tanh(W_h h_{t-1} + W_x x_t + b)$$

A scalar example with $w_h = 0.5$, $w_x = 1$, $b = 0$, starting from $h_0 = 0$, reading returns (in %) $0.1, -0.2, 0.3$:

- $h_1 = \tanh(0 + 0.1) = 0.0997$
- $h_2 = \tanh(0.5 \times 0.0997 - 0.2) = \tanh(-0.1502) = -0.1490$
- $h_3 = \tanh(0.5 \times (-0.1490) + 0.3) = \tanh(0.2255) = 0.2217$

Each state blends the new return with a half-weighted echo of the past. A prediction is read off the state with an ordinary output layer, $\hat{y}_t = w_y^\top h_t + b_y$.

The key design choice: $W_h$, $W_x$, $b$ are the **same at every time step**. This **weight sharing** means a pattern learned on Monday's data applies on Friday's, and the network can read sequences of any length.

![RNN unrolled over three steps with the same weights, hidden state 0.100, âˆ’0.149, 0.222](/diagrams/stage-5/deep-learning-and-sequence-models/03-rnn-unrolled.svg)

### Step 3: Unrolling and backpropagation through time

To train an RNN, write out the recurrence for a sequence of length $T$ as one long feed-forward network with $T$ copies of the same layer: this is called **unrolling**. Backpropagation (Lesson 2) then works as usual, and because the copies share weights, each weight's gradient is the sum of its gradients from every time step. This is **backpropagation through time** (BPTT).

The chain rule now runs backwards through time. How much does the state $T$ steps ago influence the state today? For the scalar RNN,

$$\frac{\partial h_T}{\partial h_0} = \prod_{t=1}^{T} w_h \left(1 - h_t^2\right)$$

using the fact that the derivative of $\tanh$ is $1 - \tanh^2$.

### Step 4: Vanishing and exploding gradients

That product is the whole problem. Each factor is $w_h$ times a number between 0 and 1. If the factors are typically below 1, the product shrinks geometrically: with factors of 0.5, twenty steps give $0.5^{20} \approx 9.5 \times 10^{-7}$. The gradient signal from 20 days ago is a millionth of today's, so the network effectively cannot learn dependencies longer than a handful of steps. This is the **vanishing gradient** problem.

If the factors are above 1 (large $w_h$ with an unsaturated state, or a linear recurrence), the product grows geometrically instead: the **exploding gradient** problem, where training steps become huge and erratic. Explosions are easy to patch with **gradient clipping** (cap the gradient's norm before each step). Vanishing is the deep one, because it silently caps the model's memory.

For finance this matters: the effects you'd hope a sequence model could catch, such as volatility clustering that persists for weeks or a macro regime lasting months, are exactly the long-range ones a plain RNN can't learn.

![Gradient size vs steps back in time on a log scale: decaying geometrically for recurrent weights 0.5, 1.0 and 2.0](/diagrams/stage-5/deep-learning-and-sequence-models/03-vanishing-gradient.svg)

### Step 5: The LSTM — a memory with gates

The **long short-term memory** network (LSTM) adds a second state, the **cell state** $c_t$, designed to carry information across many steps with minimal decay. Three **gates**, each a sigmoid output between 0 and 1, control it:

- **Forget gate** $f_t$: how much of the old memory to keep (1 = keep all, 0 = wipe).
- **Input gate** $i_t$: how much of the new candidate information to write.
- **Output gate** $o_t$: how much of the memory to reveal as the hidden state.

Each gate reads the previous hidden state and the current input, e.g. $f_t = \sigma(W_f [h_{t-1}, x_t] + b_f)$, and there is a candidate memory $g_t = \tanh(W_g [h_{t-1}, x_t] + b_g)$. The update is

$$c_t = f_t \, c_{t-1} + i_t \, g_t, \qquad h_t = o_t \tanh(c_t)$$

The crucial feature is that the cell update is *additive*, with the forget gate as a multiplier. The gradient flowing back along the cell is $\partial c_t / \partial c_{t-1} = f_t$ (plus smaller indirect terms). If the network learns to set $f_t \approx 1$ when memory should be kept, the gradient passes through many steps nearly undiminished. The LSTM chooses, from data, when to remember and when to reset.

Intuition in market terms: a volatility-forecasting LSTM might learn to keep a slowly decaying "stress level" in its cell state, write to it on large-move days (input gate open), and wipe it after a regime change (forget gate near zero). That's a learned, nonlinear cousin of the GARCH variance recursion from Time Series Analysis, $\sigma_t^2 = \omega + \alpha r_{t-1}^2 + \beta \sigma_{t-1}^2$, where $\beta$ plays the role of a fixed forget gate.

![LSTM cell: the cell state runs along the top, updated additively through forget and input gates, with an output gate on the hidden state](/diagrams/stage-5/deep-learning-and-sequence-models/03-lstm-cell.svg)

### Step 6: Variants and how desks use them

The **GRU** (gated recurrent unit) merges the forget and input gates into one "update" gate and drops the separate cell state. It has fewer parameters and often performs about as well. An LSTM with hidden size $n_h$ and input size $n_x$ has four gate-sized weight blocks, so $4\,(n_h(n_h + n_x) + n_h)$ parameters, four times a plain RNN.

Where recurrent models earn their keep: sequences with a lot of data and real structure, such as limit-order-book event streams (millions of events a day), intraday volume curves, and volatility forecasting. Where they usually disappoint: predicting daily price direction from past prices, for the reasons in Lesson 2 and Lesson 6. Today transformers (Lesson 5) and convolutional models (Lesson 4) have displaced LSTMs in many applications, partly because RNNs must be processed step by step and can't be parallelised over time.

## Examples

### Example 1: Running a scalar RNN

The Step 2 recurrence in code.

```python
import numpy as np

w_h, w_x, b = 0.5, 1.0, 0.0
x = [0.1, -0.2, 0.3]                     # three daily returns (in %)
h = 0.0
for t, xt in enumerate(x, start=1):
    h = np.tanh(w_h * h + w_x * xt + b)
    print(t, round(h, 4))
```

Output:

```
1 0.0997
2 -0.149
3 0.2217
```

These match the hand calculation ($-0.149$ is $-0.1490$ with the trailing zero dropped). A real RNN does the same thing with vectors: $h_t$ might have 32 components and $W_h$ would be $32 \times 32$.

### Example 2: Measuring how fast memory vanishes

We run a scalar RNN over 60 random inputs and accumulate $\partial h_T / \partial h_0$ step by step, for three values of the recurrent weight.

```python
import numpy as np

rng = np.random.default_rng(3)
x = rng.standard_normal(60) * 0.5        # 60 days of inputs

def sensitivity(w_h, w_x=1.0, T=60):
    """d h_T / d h_0 for h_t = tanh(w_h h_{t-1} + w_x x_t)."""
    h, grad = 0.0, 1.0
    out = {}
    for t in range(T):
        h = np.tanh(w_h * h + w_x * x[t])
        grad *= w_h * (1 - h**2)          # chain rule: one factor per step
        if t + 1 in (5, 20, 60):
            out[t + 1] = grad
    return out

for w in (0.5, 1.0, 2.0):
    s = sensitivity(w)
    print(w, "  ".join(f"T={k}: {v:.2e}" for k, v in s.items()))
```

Output:

```
0.5 T=5: 4.63e-03  T=20: 1.26e-09  T=60: 1.37e-25
1.0 T=5: 1.40e-01  T=20: 1.06e-04  T=60: 8.57e-12
2.0 T=5: 9.43e-01  T=20: 9.78e-11  T=60: 5.04e-41
```

With $w_h = 0.5$ the influence of the starting state is already below 1% after 5 steps. Raising $w_h$ helps at short range, but look at $w_h = 2$: the state is driven into the flat tails of $\tanh$, where the derivative $1 - h^2$ is close to zero, so the product collapses anyway. There is no single weight that gives a tanh RNN a long, stable memory. That's the structural problem the LSTM's additive cell state solves.

### Example 3: One LSTM step on a shock day

A scalar LSTM enters the day with $h_{t-1} = 0.5$ and a large accumulated memory $c_{t-1} = 2.0$. Today's input is a big negative return, $x_t = -3$. We use made-up gate weights chosen so that large moves close the forget gate and open the input gate.

```python
import numpy as np

sig = lambda z: 1 / (1 + np.exp(-z))
h_prev, c_prev, x = 0.5, 2.0, -3.0       # big negative input: a shock day

f = sig(1.0 + 0.5 * x)                   # forget gate
i = sig(-1.0 - 1.0 * x)                  # input gate
g = np.tanh(0.8 * x)                     # candidate memory
o = sig(0.5 + 0.2 * h_prev)              # output gate
c = f * c_prev + i * g                   # new cell state
h = o * np.tanh(c)                       # new hidden state
print(f"f={f:.4f} i={i:.4f} g={g:.4f} o={o:.4f}")
print(f"c={c:.4f} h={h:.4f}")
```

Output:

```
f=0.3775 i=0.8808 g=-0.9837 o=0.6457
c=-0.1113 h=-0.0716
```

By hand: $f = \sigma(-0.5) = 0.3775$, so only 38% of the old memory survives ($0.3775 \times 2 = 0.7551$). The input gate is wide open, $i = \sigma(2) = 0.8808$, and the candidate is strongly negative, $g = \tanh(-2.4) = -0.9837$, adding $-0.8664$. The new cell state $c = 0.7551 - 0.8664 = -0.1113$: the shock has overwritten most of the old memory. On a quiet day ($x \approx 0$) the same weights would give $f = \sigma(1) \approx 0.73$ and $i = \sigma(-1) \approx 0.27$, mostly preserving memory. In a real LSTM, these gate behaviours are learned rather than hand-set.

## Problems

**Problem 1.** A scalar RNN has $w_h = 0.8$, $w_x = 0.5$, $b = 0$, $h_0 = 0$. Compute $h_1, h_2, h_3$ for inputs $x = (1, 1, -2)$.

**Problem 2.** Consider a *linear* RNN $h_t = w\,h_{t-1} + x_t$, so that $\partial h_T / \partial h_0 = w^T$. Compute this for $T = 50$ with $w = 0.9$ and with $w = 1.1$. What does each mean for training?

**Problem 3.** In an LSTM, suppose that over a 100-day stretch the forget gate outputs exactly 1 and the input gate exactly 0. What is $c_{100}$ in terms of $c_0$, and what is $\partial c_{100} / \partial c_0$ along the cell path? Why is this the whole point of the LSTM?

**Problem 4.** An LSTM reads 5 features per day with hidden size 32. How many parameters does the LSTM layer have? How many would a plain RNN layer of the same sizes have?

**Problem 5.** Show that the exponential moving average $m_t = (1 - a)m_{t-1} + a\,x_t$ is a special case of a recurrent network. Then map the GARCH(1,1) variance recursion $\sigma_t^2 = \omega + \alpha r_{t-1}^2 + \beta \sigma_{t-1}^2$ onto the same form. What does an LSTM add?

## Solutions

**Solution 1.** $h_1 = \tanh(0.5) = 0.4621$. $h_2 = \tanh(0.8 \times 0.4621 + 0.5) = \tanh(0.8697) = 0.7012$. $h_3 = \tanh(0.8 \times 0.7012 - 1) = \tanh(-0.4391) = -0.4128$. Two positive inputs build up a positive state; one large negative input flips it, but less than it would from scratch ($\tanh(-1) = -0.7616$) because of the memory of the earlier positives.

**Solution 2.** $0.9^{50} \approx 0.0052$ and $1.1^{50} \approx 117.4$. With $w = 0.9$ the gradient from 50 steps back is about half a percent of a one-step gradient: long-range patterns contribute almost nothing to learning (vanishing). With $w = 1.1$ it is over a hundred times larger: gradients from the distant past dominate, training steps blow up, and the hidden state itself grows without bound (exploding). The knife-edge $w = 1$ is the only stable long memory, and a tanh RNN can't sit on it (Example 2).

**Solution 3.** With $f_t = 1$ and $i_t = 0$, $c_t = 1 \cdot c_{t-1} + 0 = c_{t-1}$ every day, so $c_{100} = c_0$ and $\partial c_{100}/\partial c_0 = \prod f_t = 1$. Information (and gradient) passes 100 steps without decaying at all. A plain RNN has no way to do this; the LSTM can learn to, and learn *when* to (keep memory in calm regimes, reset it with a small $f_t$ when the context changes). That is how LSTMs capture dependencies over hundreds of steps.

**Solution 4.** Each of the four blocks (three gates plus the candidate) has a $32 \times (32 + 5)$ weight matrix and 32 biases: $32 \times 37 + 32 = 1216$. LSTM total: $4 \times 1216 = 4864$. Plain RNN: one block, 1216. The LSTM's extra capacity costs four times the parameters, which matters when data is scarce.

**Solution 5.** The EMA is the recurrence $h_t = w_h h_{t-1} + w_x x_t$ with $w_h = 1 - a$, $w_x = a$, no bias and the identity activation: a linear, scalar RNN with fixed weights. GARCH(1,1) is the same form with state $h_t = \sigma_t^2$, input $x_t = r_{t-1}^2$, recurrent weight $w_h = \beta$, input weight $w_x = \alpha$, and bias $\omega$. An LSTM generalises both: many state components instead of one, nonlinear activations, weights learned from data, and gates that make the effective "$\beta$" depend on the input (e.g. forget faster after a regime-changing shock). Whether that flexibility beats GARCH out of sample is an empirical question; often it barely does, and GARCH is the baseline any volatility LSTM must beat.

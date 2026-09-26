---
title: "Convolutions and Temporal Models"
order: 4
est_minutes: 30
---

## Theory

Recurrent networks read a sequence one step at a time. Convolutional networks take a different approach: slide a small, learned pattern detector along the series and apply it everywhere at once. You have used convolutions for years without the name: every moving average is one. This lesson builds 1D convolutions from that starting point, then shows how dilations let a small network see a long history, which is the idea behind the temporal convolutional networks used on order-book and intraday data.

### Step 1: A moving average is a convolution

A 3-day weighted moving average of returns with weights $0.5, 0.3, 0.2$ on today, yesterday and the day before:

$$y_t = 0.5\,x_t + 0.3\,x_{t-1} + 0.2\,x_{t-2}$$

With returns (in %) $x = (1, -2, 0.5, 3, -1)$, on the fourth day (day 3, counting from day 0 as in Example 1) this gives $0.5(3) + 0.3(0.5) + 0.2(-2) = 1.25$. The same three weights slide along the whole series, producing one output per day. That sliding weighted sum is a **1D convolution**, and the weight vector $w = (0.5, 0.3, 0.2)$ is called the **kernel** or **filter**. Its length $k$ is the **kernel size**.

A moving average uses weights *you* chose. A convolutional layer *learns* the kernel from data, so it can discover whichever local pattern is predictive: a smoothing, a difference (momentum), a "spike then reversal" shape, and so on.

### Step 2: The general convolutional layer

With kernel $w_0, \dots, w_{k-1}$ and bias $b$, a single-filter convolutional layer computes

$$y_t = g\!\left(\sum_{j=0}^{k-1} w_j\, x_{t-j} + b\right)$$

where $g$ is an activation such as ReLU. Two extensions make it practical:

- **Multiple input channels.** If each day has several features (return, volume, spread), the input is a matrix with one row per day and one column per feature, called a **channel**. The kernel becomes a small matrix: $k$ lags times $C_{\text{in}}$ channels.
- **Multiple filters.** A layer usually learns many kernels at once (say 16), each producing its own output series. The outputs become the channels for the next layer.

Parameter count: $C_{\text{out}} \times C_{\text{in}} \times k$ weights plus $C_{\text{out}}$ biases. With 8 input features, 16 filters and $k = 3$, that is $16 \times 8 \times 3 + 16 = 400$, regardless of how long the series is. Compare a dense layer reading a 64-day window of 8 features into 16 neurons: $64 \times 8 \times 16 + 16 = 8208$ parameters. Weight sharing across time, as in RNNs, is what keeps convolutions lean.

(Terminology note: deep-learning libraries usually implement "convolution" without flipping the kernel, which mathematicians call cross-correlation. For a learned kernel it makes no difference: the network just learns the flipped weights.)

### Step 3: Causality — never let the filter see tomorrow

A kernel can look at past and future values ($x_{t+1}$ is just another position). For images that's fine. For trading it is fatal: a model at time $t$ that reads $x_{t+1}$ is using information you won't have when you trade. A **causal** convolution only uses $x_t, x_{t-1}, \dots$, and at the start of the series it pads with zeros on the left.

This is a common real-world leak. Many libraries' default "same" padding centres the kernel, so a size-3 filter at time $t$ reads $x_{t-1}, x_t, x_{t+1}$. The backtest looks spectacular and the live model doesn't work. Always pad on the left by $(k - 1)$ times the dilation (Step 5), and test causality directly: change a future input and confirm no past output moves.

![Causal convolution reads days 1 to 3 for the day-3 output; centred same padding also reads day 4, tomorrow](/diagrams/stage-5/deep-learning-and-sequence-models/04-causal-vs-same-padding.svg)

### Step 4: Stacking layers and the receptive field

The **receptive field** of an output is the set of input time steps that can affect it. One layer of kernel size $k$ has receptive field $k$. Stack a second layer on top: each of its outputs reads $k$ outputs of the first layer, each of which reads $k$ inputs, overlapping, so the receptive field grows to $2k - 1$. With $L$ stacked layers:

$$\text{RF} = 1 + L(k - 1)$$

With $k = 3$ and 4 layers, $\text{RF} = 9$ days. To see a year (252 days) this way you'd need 126 layers. Linear growth is too slow.

### Step 5: Dilations — exponential reach

A **dilated** convolution skips inputs: with dilation $d$, the kernel reads $x_t, x_{t-d}, x_{t-2d}, \dots$. A size-2 kernel with $d = 4$ reads today and four days ago. Stack layers with dilations $1, 2, 4, 8, \dots$ and each layer doubles the span of the one below:

$$\text{RF} = 1 + (k - 1)\sum_{\ell=1}^{L} d_\ell$$

With $k = 2$ and dilations $1, 2, 4, 8$: $\text{RF} = 1 + (1 + 2 + 4 + 8) = 16$. With dilations up to 128 (8 layers), $\text{RF} = 1 + 255 = 256$, a full trading year, using only 8 layers with a handful of parameters each. Every input day is still covered exactly once along some path, so nothing is skipped.

![Four stacked kernel-2 layers: without dilation the output sees 5 days, with dilations 1, 2, 4, 8 it sees 16](/diagrams/stage-5/deep-learning-and-sequence-models/04-dilated-receptive-field.svg)

### Step 6: Temporal convolutional networks in practice

A **temporal convolutional network** (TCN) is a stack of causal, dilated convolutional layers, usually with **residual connections**: each block outputs its input plus a learned correction, $y = x + F(x)$. Residual connections give gradients a direct path through the stack, which largely avoids the vanishing-gradient problem of Lesson 3.

Compared with an LSTM, a TCN processes all time steps in parallel (fast on GPUs), has a fixed and known receptive field, and trains more stably. Its limitation is that it can't see beyond its receptive field at all, whereas an RNN's memory is in principle unbounded.

Desk uses: convolutional layers are a standard front end for limit-order-book models, where each snapshot has dozens of price and size levels and the network learns local patterns across levels and across time before passing a summary to a recurrent or attention layer. Intraday volume and volatility forecasting, and fast signal extraction from tick data, are other natural fits: lots of data, genuinely local structure.

A useful sanity check from the Time Series Analysis module: a single linear causal convolution with no activation is exactly an autoregressive (AR) model. So an AR model is the baseline a convolutional model must beat, and Example 3 shows the equivalence directly.

## Examples

### Example 1: A causal convolution from scratch

We implement a causal, optionally dilated convolution and apply it to the returns from Step 1.

```python
import numpy as np

def causal_conv(x, w, dilation=1):
    """y[t] = sum_j w[j] * x[t - j*dilation], zeros before the start."""
    k = len(w)
    pad = (k - 1) * dilation
    xp = np.concatenate([np.zeros(pad), x])
    return np.array([sum(w[j] * xp[pad + t - j * dilation] for j in range(k))
                     for t in range(len(x))])

x = np.array([1.0, -2.0, 0.5, 3.0, -1.0])   # daily returns in %
w = np.array([0.5, 0.3, 0.2])               # weights on t, t-1, t-2
print(causal_conv(x, w))
print(np.convolve(x, w)[:len(x)])           # numpy's convolution agrees
```

Output:

```
[ 0.5  -0.7  -0.15  1.25  0.5 ]
[ 0.5  -0.7  -0.15  1.25  0.5 ]
```

Check day 2 by hand: $0.5(0.5) + 0.3(-2) + 0.2(1) = -0.15$. The first two outputs use zero padding for the days before the series started, so day 0 is just $0.5 \times 1$. The left padding is what makes it causal: output $t$ never touches $x_{t+1}$.

### Example 2: Measuring the receptive field empirically

Put a spike at one input day, run it through four stacked layers of kernel size 2, and check whether the final output moves. Repeat for every day.

```python
import numpy as np

def causal_conv(x, w, dilation=1):
    k = len(w)
    pad = (k - 1) * dilation
    xp = np.concatenate([np.zeros(pad), x])
    return np.array([sum(w[j] * xp[pad + t - j * dilation] for j in range(k))
                     for t in range(len(x))])

T = 40
for dilations in ([1, 1, 1, 1], [1, 2, 4, 8]):
    seen = []
    for s in range(T):                   # put a spike at day s
        y = np.zeros(T); y[s] = 1.0
        for d in dilations:              # 4 stacked layers, kernel size 2
            y = causal_conv(y, np.array([1.0, 1.0]), d)
        if y[-1] != 0:                   # does the last output feel it?
            seen.append(s)
    print(dilations, "last output sees days", seen[0], "to", seen[-1],
          "-> receptive field", len(seen))
```

Output:

```
[1, 1, 1, 1] last output sees days 35 to 39 -> receptive field 5
[1, 2, 4, 8] last output sees days 24 to 39 -> receptive field 16
```

Both match the formulas: undilated, $1 + 4 \times 1 = 5$; dilated, $1 + (1 + 2 + 4 + 8) = 16$. Same number of layers and parameters, more than three times the reach. Notice also that no day after 39 (the output's own day) could ever appear: the stack is causal.

### Example 3: A linear convolution is an AR model

Simulate an AR(2) series $x_t = 0.3\,x_{t-1} - 0.2\,x_{t-2} + \varepsilon_t$, then "train" a size-3 causal linear filter to predict $x_t$ from $x_{t-1}, x_{t-2}, x_{t-3}$ by least squares.

```python
import numpy as np

rng = np.random.default_rng(7)
n = 3000
x = np.zeros(n)
e = rng.standard_normal(n)
for t in range(2, n):                    # AR(2): the "true" pattern
    x[t] = 0.3 * x[t - 1] - 0.2 * x[t - 2] + e[t]

k = 3                                    # kernel covers t-1, t-2, t-3
X = np.column_stack([x[k - j - 1: n - j - 1] for j in range(k)])
y = x[k:]
w = np.linalg.lstsq(X, y, rcond=None)[0] # "train" the filter
print(np.round(w, 3))
```

Output:

```
[ 0.317 -0.19   0.027]
```

The learned kernel recovers the AR coefficients (0.3, $-0.2$, 0) up to estimation noise. A convolutional network is this plus nonlinearity, many filters and depth. If the extra machinery can't beat the plain AR fit out of sample, it isn't earning its complexity.

## Problems

**Problem 1.** Apply the causal kernel $w = (0.6, 0.4)$ (weights on $t$ and $t-1$) to $x = (2, 0, -1, 1)$ with zero padding. Then design a size-2 kernel that outputs the one-day *change* $x_t - x_{t-1}$.

**Problem 2.** Compute the receptive field of (a) 4 layers with $k = 3$ and no dilation, (b) 4 layers with $k = 3$ and dilations $1, 2, 4, 8$.

**Problem 3.** Using kernel size 2 and dilations $1, 2, 4, \dots$ doubling each layer, how many layers do you need for the receptive field to cover at least 252 trading days?

**Problem 4.** A colleague's convolutional model uses a size-3 kernel with the library's default "same" padding and reports a 70% directional hit rate on daily returns. What do you suspect, and how would you test it?

**Problem 5.** A layer reads 8 channels and has 16 filters of size 3. How many parameters does it have? How many would a dense layer have that reads a 64-day window of the same 8 features and outputs 16 numbers? Why does the difference matter for financial data?

## Solutions

**Solution 1.** $y_0 = 0.6(2) = 1.2$; $y_1 = 0.6(0) + 0.4(2) = 0.8$; $y_2 = 0.6(-1) + 0.4(0) = -0.6$; $y_3 = 0.6(1) + 0.4(-1) = 0.2$. So $y = (1.2, 0.8, -0.6, 0.2)$. A differencing kernel is $w = (1, -1)$: $y_t = x_t - x_{t-1}$. Applied to a price series this gives price changes, i.e. a convolution can learn the "take returns" step on its own.

**Solution 2.** (a) $1 + L(k - 1) = 1 + 4 \times 2 = 9$. (b) $1 + (k - 1)\sum d = 1 + 2 \times (1 + 2 + 4 + 8) = 31$.

**Solution 3.** With $L$ layers, $\text{RF} = 1 + (1 + 2 + \dots + 2^{L-1}) = 2^L$. We need $2^L \ge 252$: $2^7 = 128$ is too small and $2^8 = 256$ is enough, so 8 layers.

**Solution 4.** Centred ("same") padding makes a size-3 kernel read $x_{t-1}, x_t, x_{t+1}$, and deeper layers leak further into the future. The model is peeking at tomorrow's return, which trivially produces a high hit rate. Tests: (1) perturb inputs after time $t$ and check whether the prediction at $t$ changes (for a causal model it must not); (2) shift all features back by one extra day and see if performance collapses; (3) re-implement with explicit left padding of $(k - 1) \times d$. A 70% daily hit rate on returns is itself a red flag: real, tradable daily signals are typically in the low 50s.

**Solution 5.** Convolution: $16 \times 8 \times 3 + 16 = 400$. Dense: $64 \times 8 \times 16 + 16 = 8{,}208$, about 20 times more. The convolution assumes the same local pattern is useful at every point in time and learns it once; the dense layer must learn it separately for every lag. With the small, noisy datasets of finance, fewer parameters per unit of useful structure means much less overfitting (Lesson 2).

---
title: "Neural Networks from First Principles"
order: 1
est_minutes: 30
---

## Theory

Deep learning sounds exotic, but a neural network is just a function built out of very simple pieces: weighted sums and a small bent curve, stacked on top of each other. This lesson builds one from nothing and runs it by hand, so that nothing in the rest of the module (training, recurrent nets, transformers) is a black box.

### Step 1: The job — turn features into a forecast

Every model in the Machine Learning module solved the same problem: you have a vector of **features** $x$ (numbers describing the situation right now, such as a stock's last-month return, its volume relative to normal, its valuation) and you want a number $\hat{y}$ (a forecast: next-week return, or the probability the stock goes up). A model is a function $\hat{y} = f(x)$ with adjustable knobs called **parameters**.

The simplest choice is linear regression: $\hat{y} = w_1 x_1 + w_2 x_2 + b$. Its weakness is that it can only draw straight lines. If momentum only matters when volume is high, or a signal works for small moves but reverses for big ones, a straight line can't capture it. Neural networks are a systematic way of building bendy functions out of straight-line pieces.

### Step 2: One neuron

A **neuron** does two things:

1. It computes a weighted sum of its inputs plus a constant, called the **pre-activation**: $z = w_1 x_1 + w_2 x_2 + \dots + w_n x_n + b$. The $w_i$ are **weights**, $b$ is the **bias**.
2. It passes $z$ through a fixed nonlinear function $g$, called the **activation function**, and outputs $a = g(z)$.

A quick number first. Take inputs $x = (1, 2)$, weights $w = (0.3, 0.2)$ and bias $b = -0.1$. Then $z = 0.3 + 0.4 - 0.1 = 0.6$. If the activation is "replace negatives by zero", the neuron outputs $0.6$. With inputs $(1, -2)$ instead, $z = 0.3 - 0.4 - 0.1 = -0.2$, and the output is $0$: the neuron is "off".

In vector notation a neuron is

$$a = g(w^\top x + b)$$

Without $g$ this is exactly linear regression. The activation is the only new ingredient.

### Step 3: Activation functions

Three activations cover almost everything you will meet:

- **ReLU** (rectified linear unit): $\text{ReLU}(z) = \max(z, 0)$. Zero for negative inputs, the identity for positive ones. It's the default in hidden layers: cheap, and its slope is exactly 1 when active, which helps training (Lesson 2).
- **Sigmoid**: $\sigma(z) = 1/(1 + e^{-z})$. Squashes any number into $(0, 1)$, with $\sigma(0) = 0.5$. Used at the output when you want a probability.
- **Tanh**: $\tanh(z)$, squashes into $(-1, 1)$ and is centred at zero. Common inside recurrent networks (Lesson 3).

Why must the activation be nonlinear? Stack two linear layers without one: $W_2(W_1 x + b_1) + b_2 = (W_2 W_1)x + (W_2 b_1 + b_2)$. That is again a single linear function, so depth would buy you nothing. The bend in $g$ is what lets many neurons combine into curved, piecewise shapes. With ReLU, a network is literally a piecewise-linear function whose "kinks" are placed where training decides.

![ReLU, sigmoid and tanh plotted against the pre-activation: ReLU unbounded above, sigmoid between 0 and 1, tanh between âˆ’1 and 1](/diagrams/stage-5/deep-learning-and-sequence-models/01-activation-functions.svg)

### Step 4: A layer is many neurons side by side

A **layer** is a set of neurons that all read the same input vector. If a layer has $m$ neurons each reading $n$ inputs, stack their weight vectors as the rows of an $m \times n$ matrix $W$ and their biases into a vector $b$ of length $m$. The whole layer is one line:

$$h = g(Wx + b)$$

where $g$ is applied element by element. The output $h$ is called the **hidden representation**: $m$ new features the network invented from the original $n$.

A **multilayer perceptron** (MLP, also called a feed-forward or fully connected network) chains layers: input $\to$ hidden layer 1 $\to$ hidden layer 2 $\to \dots \to$ output layer. "Deep" just means more than one hidden layer. Running the input through all layers to get the output is called the **forward pass**.

### Step 5: A forward pass by hand

Let's build a network with 2 inputs, 2 hidden ReLU neurons, and 1 sigmoid output that gives the probability a stock rises tomorrow. The inputs are a momentum z-score and a volume z-score: $x = (1.0, 2.0)$.

Hidden layer:

$$W_1 = \begin{pmatrix} 0.5 & -0.4 \\ 0.3 & 0.2 \end{pmatrix}, \qquad b_1 = \begin{pmatrix} 0.1 \\ -0.1 \end{pmatrix}$$

Neuron 1: $z_1 = 0.5(1) - 0.4(2) + 0.1 = -0.2$, so $h_1 = \text{ReLU}(-0.2) = 0$.

Neuron 2: $z_2 = 0.3(1) + 0.2(2) - 0.1 = 0.6$, so $h_2 = 0.6$.

Output layer, with weights $w_2 = (0.7, -0.5)$ and bias $b_2 = 0.05$:

$$z_{\text{out}} = 0.7(0) - 0.5(0.6) + 0.05 = -0.25, \qquad p = \sigma(-0.25) = \frac{1}{1 + e^{0.25}} \approx 0.4378$$

The network says 43.8% chance of an up day. Notice what happened inside: neuron 1 was switched off for this input, so the output depended only on neuron 2. For a different input, neuron 1 might switch on and neuron 2 off. That on/off pattern changing across the input space is exactly how the network produces a nonlinear function.

![Small network: two inputs, two ReLU hidden units (one switched off), and a sigmoid output of 0.438, with every weight labelled](/diagrams/stage-5/deep-learning-and-sequence-models/01-forward-pass-network.svg)

### Step 6: What the output layer should be

The last layer is chosen to match the target:

- **Regression** (forecast a return): no activation at the output, $\hat{y} = w^\top h + b$. The output can be any real number.
- **Binary classification** (up or down): sigmoid output, read as a probability.
- **Several classes** (e.g. "down / flat / up"): a **softmax** output, which turns $k$ scores $s_j$ into probabilities $e^{s_j}/\sum_i e^{s_i}$ that sum to 1. Softmax reappears as the heart of attention in Lesson 5.

### Step 7: Why it works, and the catch for finance

The **universal approximation theorem** says a network with one hidden layer and enough neurons can approximate any reasonable continuous function as closely as you like. So flexibility is never the bottleneck. The bottleneck is *data*.

Count parameters. A layer with $n$ inputs and $m$ neurons has $nm$ weights plus $m$ biases. A modest network with 20 inputs, hidden layers of 64 and 32, and one output has $1344 + 2080 + 33 = 3457$ parameters. Ten years of daily data for one stock is about 2,500 observations, each carrying a signal-to-noise ratio so low that an $R^2$ of 1% on next-day returns would be excellent. A model with more knobs than data points, fed mostly noise, will happily memorise the noise. This is the central tension of the module: image and language models work because they have billions of clean examples; a trading model has a few thousand noisy ones. Lesson 2 shows how training works and how to fight overfitting, and Lesson 6 shows how naive deep-learning price forecasts fool their authors.

Where desks do use neural nets profitably: cross-sectional models trained across thousands of stocks at once (much more data), fast approximations of expensive pricing models (a network trained to mimic a slow Monte Carlo pricer, where the "data" can be generated without limit), and text (Lesson 7).

## Examples

### Example 1: The hand-computed network in numpy

The Step 5 calculation, line by line in code.

```python
import numpy as np

x = np.array([1.0, 2.0])                 # [momentum z-score, volume z-score]
W1 = np.array([[0.5, -0.4],
               [0.3,  0.2]])             # 2 hidden neurons x 2 inputs
b1 = np.array([0.1, -0.1])
w2 = np.array([0.7, -0.5])
b2 = 0.05

z1 = W1 @ x + b1                         # pre-activations
h = np.maximum(z1, 0.0)                  # ReLU
z2 = w2 @ h + b2                         # output score
p = 1.0 / (1.0 + np.exp(-z2))            # sigmoid -> probability of "up"
print(np.round(z1, 4), np.round(h, 4))
print(round(z2, 4), round(p, 4))
```

Output:

```
[-0.2  0.6] [0.  0.6]
-0.25 0.4378
```

Every number matches the hand calculation. Each row of `W1` is one neuron's weight vector, so `W1 @ x` computes both neurons' weighted sums at once.

### Example 2: A batch of stocks through one network

In practice you push many inputs through at once. Put one stock per row of a matrix $X$ (shape $5 \times 3$: 5 stocks, 3 features). Then $XW_1$ computes every neuron for every stock in one matrix product. Note the convention flip: with inputs as rows, the weight matrix is $n_{\text{in}} \times n_{\text{out}}$ and multiplies on the right.

```python
import numpy as np

rng = np.random.default_rng(0)
X = rng.standard_normal((5, 3))          # 5 stocks (rows), 3 features each

W1 = rng.standard_normal((3, 4)) * 0.5   # 3 inputs -> 4 hidden
b1 = np.zeros(4)
W2 = rng.standard_normal((4, 1)) * 0.5   # 4 hidden -> 1 output
b2 = np.zeros(1)

H = np.tanh(X @ W1 + b1)                 # (5, 4): one hidden vector per stock
scores = (H @ W2 + b2).ravel()           # (5,): one score per stock
print(H.shape, scores.shape)
print(np.round(scores, 4))
print("params:", W1.size + b1.size + W2.size + b2.size)
```

Output:

```
(5, 4) (5,)
[ 0.0175  0.0048  0.1281 -0.1439 -0.2502]
params: 21
```

The weights are random (untrained), so these scores mean nothing yet; Lesson 2 is about choosing them. But the mechanics are the real thing: a cross-sectional stock-ranking model is this code with bigger matrices, and a desk would go long the top-scored names and short the bottom ones. Parameter count: $3 \times 4 + 4 + 4 \times 1 + 1 = 21$.

### Example 3: Why depth without activations is useless

Take $W_1 = \begin{pmatrix} 1 & 2 \\ 0 & -1 \end{pmatrix}$, $b_1 = (1, 0)$, $W_2 = (3, -1)$, $b_2 = 2$, and no activation. The two-layer "network" equals

$$W_2 W_1 = (3 \cdot 1 + (-1) \cdot 0,\; 3 \cdot 2 + (-1)(-1)) = (3, 7), \qquad W_2 b_1 + b_2 = 3 + 2 = 5$$

so $f(x) = 3x_1 + 7x_2 + 5$, one linear function. For $x = (2, 1)$ both routes give $18$. Adding a ReLU between the layers breaks this collapse: with ReLU, the hidden values are $(\max(2 + 2 + 1, 0), \max(-1, 0)) = (5, 0)$ and the output is $3 \cdot 5 - 0 + 2 = 17$, a different (and now nonlinear) function.

## Problems

**Problem 1.** A single neuron has weights $w = (0.4, -0.2, 0.1)$, bias $b = -0.05$, and input $x = (1, 0.5, 2)$. Compute its pre-activation $z$ and its output under ReLU, sigmoid, and tanh.

**Problem 2.** Feed the input $x = (-1, 1)$ through the network from Step 5 (same weights). What are the hidden values and the output probability? What is special about this input?

**Problem 3.** A network has 20 inputs, hidden layers of 64 and 32 ReLU neurons, and one linear output. Count its parameters layer by layer. You plan to train it on 10 years of daily data for a single stock. Comment.

**Problem 4.** For forecasting (a) tomorrow's return, (b) whether tomorrow's return is positive, (c) which of three volatility regimes (low / normal / high) next month falls into, what output layer and activation would you use, and why?

**Problem 5.** Show that composing two layers that use the identity activation, $f(x) = W_2(W_1 x + b_1) + b_2$, is a linear function of $x$. Then explain in one or two sentences why a ReLU network is "piecewise linear".

## Solutions

**Solution 1.** $z = 0.4(1) - 0.2(0.5) + 0.1(2) - 0.05 = 0.4 - 0.1 + 0.2 - 0.05 = 0.45$. ReLU: $\max(0.45, 0) = 0.45$. Sigmoid: $1/(1 + e^{-0.45}) \approx 1/1.6376 \approx 0.6106$. Tanh: $\tanh(0.45) \approx 0.4219$.

**Solution 2.** Neuron 1: $z_1 = 0.5(-1) - 0.4(1) + 0.1 = -0.8$, so $h_1 = 0$. Neuron 2: $z_2 = 0.3(-1) + 0.2(1) - 0.1 = -0.2$, so $h_2 = 0$. Output: $z_{\text{out}} = 0 + 0 + 0.05 = 0.05$, and $p = \sigma(0.05) \approx 0.5125$. Both hidden neurons are off, so the output is just the output bias: the network has "nothing to say" about this input, and small changes to $x$ near here don't move the output at all (the gradient through the hidden layer is zero). In a trained network, large regions of input space where every ReLU is off are a warning sign; Lesson 2 calls neurons that are off for *every* input "dead".

**Solution 3.** Layer 1: $20 \times 64 + 64 = 1344$. Layer 2: $64 \times 32 + 32 = 2080$. Output: $32 \times 1 + 1 = 33$. Total $3457$. Ten years of daily data is about 2,520 observations, fewer than the parameter count, and daily returns are overwhelmingly noise. The network can fit the training data almost perfectly while learning nothing that generalises. Options: use far fewer parameters (or a linear model), pool data across many stocks, use heavy regularisation (Lesson 2), or predict something with more signal (e.g. volatility rather than returns).

**Solution 4.** (a) A linear output (no activation), since returns can be any real number; trained with squared-error loss. (b) A single sigmoid output giving $P(\text{up})$; trained with binary cross-entropy (Lesson 2). (c) A 3-way softmax output giving probabilities for the three regimes that sum to 1; trained with categorical cross-entropy. The rule: the output layer's range must match the target's range.

**Solution 5.** $f(x) = W_2 W_1 x + W_2 b_1 + b_2 = A x + c$ with $A = W_2 W_1$ and $c = W_2 b_1 + b_2$: a single matrix times $x$ plus a constant, i.e. linear. By induction any stack of identity-activation layers is linear. With ReLU, each hidden neuron is either on (passing $z$ through unchanged) or off (outputting 0). For inputs where the on/off pattern is fixed, the network is again a composition of linear maps, hence linear; the pattern changes only when some $z$ crosses zero, i.e. across hyperplanes. So the input space is carved into regions, and the network is linear on each one: piecewise linear.

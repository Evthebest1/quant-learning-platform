---
title: "Training: Backpropagation, Optimisers and Overfitting"
order: 2
est_minutes: 35
---

## Theory

Lesson 1 built a network with hand-picked weights. Here we choose the weights from data. Training has three ingredients: a number that measures how wrong the network is (the loss), a way to find which direction to nudge every weight (backpropagation), and a rule for taking the nudge (the optimiser). Then comes the part that decides whether any of this makes money: overfitting.

### Step 1: The loss — one number for "how wrong"

A **loss function** turns predictions and true targets into a single number to minimise. Two cover most cases:

- **Mean squared error** (MSE) for regression: $L = \frac{1}{n}\sum_i (\hat{y}_i - y_i)^2$. If you predict a return of 0.6% and the truth is 1.0%, that observation contributes $(0.6 - 1.0)^2 = 0.16$ (in squared percent).
- **Binary cross-entropy** for up/down classification with a predicted probability $p_i$: $L = -\frac{1}{n}\sum_i \left[y_i \ln p_i + (1 - y_i)\ln(1 - p_i)\right]$, where $y_i$ is 1 for up, 0 for down. Predicting $p = 0.9$ for a day that goes up costs $-\ln 0.9 \approx 0.105$; predicting $0.9$ for a day that goes down costs $-\ln 0.1 \approx 2.303$. Confident mistakes are punished hard.

The loss is a function of every weight in the network. Training means finding weights that make it small.

### Step 2: Gradient descent — walk downhill

Picture the loss as a landscape over the weights. The **gradient** $\nabla L$ is the vector of partial derivatives $\partial L/\partial w$ for every weight; it points uphill. **Gradient descent** repeatedly steps the other way:

$$w \leftarrow w - \eta \, \frac{\partial L}{\partial w}$$

The step size $\eta$ is the **learning rate**. A one-weight example: $L(w) = (w - 3)^2$, starting at $w = 0$ with $\eta = 0.1$. The derivative is $2(w - 3) = -6$, so $w$ moves to $0 + 0.6 = 0.6$. Next derivative $-4.8$, $w \to 1.08$, and so on toward 3. Too small an $\eta$ crawls; too large overshoots and can diverge.

### Step 3: Backpropagation by hand

A network is a chain of simple functions, so its derivatives come from the **chain rule**: if $L$ depends on $h$ and $h$ depends on $w$, then $\partial L/\partial w = (\partial L/\partial h)(\partial h/\partial w)$. **Backpropagation** is just the chain rule applied from the output backwards, reusing each intermediate derivative.

Take the smallest possible network: one input, one hidden ReLU neuron, one linear output, squared-error loss on one data point $x = 2$, $y = 1$:

$$z = w_1 x + b_1, \quad h = \text{ReLU}(z), \quad \hat{y} = w_2 h + b_2, \quad L = (\hat{y} - y)^2$$

with $w_1 = 0.5$, $b_1 = 0$, $w_2 = 1.5$, $b_2 = 0.1$.

**Forward pass** (store every intermediate): $z = 1.0$, $h = 1.0$, $\hat{y} = 1.6$, $L = 0.6^2 = 0.36$.

**Backward pass**, one link at a time:

1. $\partial L/\partial \hat{y} = 2(\hat{y} - y) = 1.2$.
2. Output layer: $\hat{y} = w_2 h + b_2$, so $\partial L/\partial w_2 = 1.2 \times h = 1.2$ and $\partial L/\partial b_2 = 1.2 \times 1 = 1.2$.
3. Pass the error back to the hidden value: $\partial L/\partial h = 1.2 \times w_2 = 1.8$.
4. Through the ReLU: its slope is 1 because $z > 0$, so $\partial L/\partial z = 1.8$. (Had $z$ been negative, the slope would be 0 and everything below would get zero gradient.)
5. First layer: $\partial L/\partial w_1 = 1.8 \times x = 3.6$ and $\partial L/\partial b_1 = 1.8$.

A gradient step with $\eta = 0.05$ gives $w_1 = 0.32$, $b_1 = -0.09$, $w_2 = 1.44$, $b_2 = 0.04$. New forward pass: $z = 0.55$, $h = 0.55$, $\hat{y} = 0.832$, $L = 0.168^2 \approx 0.0282$. The loss fell from 0.36 to 0.028 in one step.

The general pattern: each weight's gradient is (error signal arriving at its layer) $\times$ (the input that weight multiplied). In matrix form for a layer $Z = XW$, it's $\partial L/\partial W = X^\top (\partial L/\partial Z)$. A backward pass costs roughly twice a forward pass, whatever the number of weights, which is why networks with billions of parameters are trainable at all.

![Chain of computations from z to the loss: values flow forward, gradients flow backward through each step](/diagrams/stage-5/deep-learning-and-sequence-models/02-backprop-chain.svg)

### Step 4: Stochastic gradient descent and Adam

Computing the gradient on the full dataset every step is slow. **Stochastic gradient descent** (SGD) estimates it from a random **mini-batch** (say 64 observations) each step. The estimate is noisy but cheap, and one pass through all the data is called an **epoch**.

Two improvements are standard:

- **Momentum** keeps a running average of recent gradients and steps along that, smoothing out the mini-batch noise (like a ball rolling downhill that doesn't stop at every bump).
- **Adam** combines momentum with a per-weight step size. It keeps an average of gradients $m$ and of squared gradients $v$, and updates $w \leftarrow w - \eta \, \hat{m}/(\sqrt{\hat{v}} + \epsilon)$, where hats denote a start-up bias correction. Weights with consistently small gradients get relatively bigger steps. Adam with $\eta \approx 10^{-3}$ is the default starting point almost everywhere.

### Step 5: Overfitting and the standard defences

A network with enough parameters can fit its training data perfectly, including the noise. **Overfitting** is when training loss keeps falling while loss on unseen data rises. The discipline is to split data into three parts: **training** (fit the weights), **validation** (choose settings and when to stop), **test** (touched once, at the end). For time series, splits must be chronological: train on the past, validate and test on the future.

Defences:

- **Early stopping**: evaluate validation loss every epoch and keep the weights from the epoch where it was lowest.
- **Weight decay** (L2 penalty): add $\lambda \sum w^2$ to the loss, the neural-network version of ridge regression from the Machine Learning module. It pulls weights toward zero.
- **Dropout**: during training, randomly zero each hidden value with probability $p$ (e.g. 0.5) and scale the survivors by $1/(1-p)$ so the expected value is unchanged. Neurons can't rely on specific partners, so the network learns redundant, more robust features. At prediction time dropout is turned off.
- **Smaller networks** and **more data**, the two most effective defences of all.

### Step 6: Why financial data is the worst case

Everything above was developed for images and text. Financial returns break its assumptions in four ways:

1. **Signal-to-noise is tiny.** A daily-return model with an out-of-sample correlation of 0.05 with the truth is good. So 99%+ of the variance a network sees is noise, and a flexible model will fit that noise first.
2. **Few independent samples.** Twenty years of daily data is about 5,040 rows. If the target is a 21-day forward return, consecutive labels overlap almost entirely, and the number of independent observations is closer to $5040/21 = 240$.
3. **Non-stationarity.** The relationship itself changes (regimes, crowding, rule changes). Old data can mislead, so you can't just use more history.
4. **Adversarial feedback.** Once a pattern is known and traded, it tends to shrink. Images of cats don't do that.

The practical upshot: in finance, validation loss usually bottoms out after very little training, a tiny linear model is a strong competitor, and "the network beat the baseline on the test set" needs a much higher bar of evidence than in other fields. Example 2 makes this concrete.

## Examples

### Example 1: Checking backprop with finite differences

Hand-derived gradients are easy to get wrong, so practitioners check them numerically: nudge each weight by $\pm\epsilon$ and measure the change in loss. The central difference $(L(w + \epsilon) - L(w - \epsilon))/(2\epsilon)$ should match the analytic gradient.

```python
import numpy as np

def loss(p, x=2.0, y=1.0):
    w1, b1, w2, b2 = p
    h = max(w1 * x + b1, 0.0)
    return (w2 * h + b2 - y) ** 2

p = np.array([0.5, 0.0, 1.5, 0.1])       # w1, b1, w2, b2
analytic = np.array([3.6, 1.8, 1.2, 1.2]) # from the chain rule by hand

eps = 1e-6
numeric = np.array([(loss(p + eps * e) - loss(p - eps * e)) / (2 * eps)
                    for e in np.eye(4)])
print(np.round(numeric, 6))
print(round(loss(p), 6), round(loss(p - 0.05 * analytic), 6))
```

Output:

```
[3.6 1.8 1.2 1.2]
0.36 0.028224
```

The numerical gradients match Step 3 exactly, and one gradient step at $\eta = 0.05$ takes the loss from 0.36 to 0.028224. This "gradient check" is how every hand-written backprop gets tested.

### Example 2: Watching a network overfit noisy returns

A synthetic but realistic setup: 10 features, of which only the first carries signal, with target $y = 0.1\,x_1 + \varepsilon$ and $\varepsilon \sim N(0, 1)$. So the best possible model explains about 1% of the variance, typical of return prediction. We train a 64-neuron ReLU network with full-batch Adam, written from scratch, on 200 observations and evaluate it on 5,000 fresh ones.

```python
import numpy as np

rng = np.random.default_rng(1)
n_tr, n_te, d = 200, 5000, 10
def make(n):
    X = rng.standard_normal((n, d))
    y = 0.1 * X[:, 0] + rng.standard_normal(n)   # weak signal, lots of noise
    return X, y
Xtr, ytr = make(n_tr)
Xte, yte = make(n_te)

H = 64
W1 = rng.standard_normal((d, H)) * np.sqrt(2 / d); b1 = np.zeros(H)
w2 = rng.standard_normal(H) * np.sqrt(1 / H);     b2 = 0.0
params = [W1, b1, w2, b2]
m = [np.zeros_like(q) for q in params]; v = [np.zeros_like(q) for q in params]
lr, beta1, beta2 = 0.01, 0.9, 0.999

def forward(X):
    Z = X @ W1 + b1
    A = np.maximum(Z, 0)
    return Z, A, A @ w2 + b2

for t in range(1, 2001):
    Z, A, yhat = forward(Xtr)
    g = 2 * (yhat - ytr) / n_tr               # dL/dyhat for mean squared error
    gw2, gb2 = A.T @ g, g.sum()
    gZ = np.outer(g, w2) * (Z > 0)            # back through ReLU
    gW1, gb1 = Xtr.T @ gZ, gZ.sum(0)
    for i, gr in enumerate([gW1, gb1, gw2, gb2]):   # Adam update
        m[i] = beta1 * m[i] + (1 - beta1) * gr
        v[i] = beta2 * v[i] + (1 - beta2) * gr**2
        step = lr * (m[i] / (1 - beta1**t)) / (np.sqrt(v[i] / (1 - beta2**t)) + 1e-8)
        if i == 3: b2 -= step
        else: params[i] -= step
    if t in (1, 25, 100, 500, 2000):
        tr = np.mean((forward(Xtr)[2] - ytr) ** 2)
        te = np.mean((forward(Xte)[2] - yte) ** 2)
        print(f"step {t:4d}  train MSE {tr:.3f}  test MSE {te:.3f}")

beta = np.linalg.lstsq(np.c_[np.ones(n_tr), Xtr], ytr, rcond=None)[0]
print(f"linear regression test MSE {np.mean((np.c_[np.ones(n_te), Xte] @ beta - yte)**2):.3f}")
print(f"predict-zero test MSE {np.mean(yte**2):.3f}")
```

Output:

```
step    1  train MSE 1.660  test MSE 1.726
step   25  train MSE 0.732  test MSE 1.128
step  100  train MSE 0.335  test MSE 1.510
step  500  train MSE 0.000  test MSE 2.499
step 2000  train MSE 0.000  test MSE 2.483
linear regression test MSE 1.023
predict-zero test MSE 0.995
```

Read it top to bottom. Training error goes to essentially zero: with 64 hidden neurons (769 parameters) and 200 rows, the network memorises every noise draw. Test error is best early (around step 25, at 1.128) and then more than doubles. Even at its best, the network loses to ordinary linear regression (1.023), and both lose to the "model" that always predicts zero (0.995), because with so little data the estimated signal is swamped by estimation noise. This is the everyday reality of return prediction: the naive baseline is hard to beat, and training loss tells you nothing.

![Training error falling to zero while test error bottoms out at step 9 and then climbs above the predict-zero baseline](/diagrams/stage-5/deep-learning-and-sequence-models/02-overfitting-train-vs-test.svg)

### Example 3: Dropout on one hidden vector

A hidden layer outputs $h = (0.4, 1.2, 0.0, 0.8)$ and dropout with $p = 0.5$ draws the keep-mask $(1, 0, 1, 1)$. Survivors are scaled by $1/(1 - 0.5) = 2$:

$$\tilde{h} = (0.8, 0, 0, 1.6)$$

On a different mini-batch a different mask is drawn, so the next layer can never count on neuron 2 being present. Averaged over masks, each value's expectation is unchanged: $0.5 \times 2 \times 1.2 = 1.2$. At prediction time no mask is applied and $h$ is used as is, which is why the training-time scaling is needed.

## Problems

**Problem 1.** Using the network of Step 3 but with $w_1 = 1$, $b_1 = 0.5$, $w_2 = -1$, $b_2 = 0$ and the data point $x = 1$, $y = 0$, do the forward pass and compute all four gradients by hand.

**Problem 2.** In Step 3, repeat the gradient step with learning rate $\eta = 0.1$ instead of 0.05. Compute the new loss. What went wrong?

**Problem 3.** In Step 3's network, suppose $b_1 = -2$ instead of 0 (everything else the same). Which gradients are zero, and what does that mean for training? What is a "dead" ReLU neuron?

**Problem 4.** A model's validation MSE by epoch is: 1.052, 1.031, 1.024, 1.027, 1.035, 1.049, 1.066. The predict-zero baseline on the same validation set scores 1.028. With early stopping, which epoch's weights do you keep? Should you trade this model?

**Problem 5.** A desk trains a network to predict each stock's next 21-day return from daily data covering 20 years (252 trading days a year). Roughly how many rows are there, and roughly how many independent observations per stock? Give two ways to get more effective data.

**Problem 6.** Explain in your own words why Adam, dropout and early stopping help much less in return prediction than in image recognition. What is the one defence that matters most?

## Solutions

**Solution 1.** Forward: $z = 1(1) + 0.5 = 1.5$, $h = 1.5$, $\hat{y} = -1.5$, $L = (-1.5)^2 = 2.25$. Backward: $\partial L/\partial \hat{y} = 2(-1.5 - 0) = -3$. $\partial L/\partial w_2 = -3 \times 1.5 = -4.5$, $\partial L/\partial b_2 = -3$. $\partial L/\partial h = -3 \times (-1) = 3$; ReLU is active ($z > 0$) so $\partial L/\partial z = 3$. $\partial L/\partial w_1 = 3 \times 1 = 3$, $\partial L/\partial b_1 = 3$. Interpretation: the prediction is too low, so $w_2$ and $b_2$ should rise (negative gradients), and since $w_2 < 0$, raising $h$ would push the prediction further down, so $w_1$ and $b_1$ should fall (positive gradients).

**Solution 2.** New weights: $w_1 = 0.5 - 0.36 = 0.14$, $b_1 = -0.18$, $w_2 = 1.5 - 0.12 = 1.38$, $b_2 = 0.1 - 0.12 = -0.02$. Forward: $z = 0.28 - 0.18 = 0.10$, $h = 0.10$, $\hat{y} = 0.138 - 0.02 = 0.118$, $L = (0.118 - 1)^2 \approx 0.778$. The loss more than doubled (0.36 to 0.778): the step overshot the minimum. Every weight moved at once, and their effects compound (both $w_1$ and $w_2$ shrank, so the product fell a lot). Learning rate is the single most important training setting; too large gives oscillation or divergence.

**Solution 3.** $z = 0.5(2) - 2 = -1 < 0$, so $h = 0$ and the ReLU slope is 0. Then $\partial L/\partial z = 0$, giving $\partial L/\partial w_1 = \partial L/\partial b_1 = 0$; and $\partial L/\partial w_2 = (\partial L/\partial \hat{y}) \times h = 0$ too. Only $b_2$ gets a gradient ($\hat{y} = 0.1$, so $\partial L/\partial b_2 = 2(0.1 - 1) = -1.8$). The hidden neuron can't learn from this point. A **dead** ReLU is one whose pre-activation is negative for every input in the data: it outputs zero everywhere, receives zero gradient everywhere, and never recovers. Large learning rates and bad initialisation cause it; remedies include smaller learning rates, careful initialisation, or "leaky" ReLU (a small slope like 0.01 for negative $z$).

**Solution 4.** The minimum validation MSE is 1.024 at epoch 3, so early stopping keeps epoch 3's weights. Its edge over the predict-zero baseline is $1.028 - 1.024 = 0.004$, less than half a percent of the loss, and it was *selected* as the best of seven epochs on this same validation set, so it's biased downward. Before trading: evaluate once on an untouched test period, check whether the improvement is statistically meaningful, and translate it into a backtest with costs (Backtesting & Strategy Evaluation). As it stands, this is not evidence of a tradable signal.

**Solution 5.** $20 \times 252 = 5{,}040$ rows. Consecutive 21-day forward returns share 20 of their 21 days, so they're nearly the same observation; non-overlapping windows give about $5040/21 = 240$ independent observations. Ways to get more: (1) pool many stocks into one cross-sectional model, so each date contributes hundreds of observations (with the caveat that stocks are correlated on the same date); (2) predict a shorter horizon, or a target with more signal such as volatility; (3) augment with synthetic data only when you trust the generating model.

**Solution 6.** Those tools address *optimisation* (Adam) and *variance* (dropout, early stopping) given that there *is* a stable, learnable pattern and enough data to reveal it. Images have a strong, stable signal and millions of examples. Returns have a tiny signal buried in noise, few independent samples, and a relationship that drifts over time; regularisation can stop you from fitting noise, but can't create signal that isn't there. The defence that matters most is honest out-of-sample evaluation against simple baselines (predict zero, linear regression), on chronologically later data, touched once.

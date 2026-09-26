---
title: "CAPM and Beta"
order: 4
est_minutes: 32
---

## Theory

Lesson 2 ended with a claim: markets should pay you only for systematic risk, the part you can't diversify away. The **Capital Asset Pricing Model (CAPM)** turns that claim into a formula for what any asset's expected return *should* be. The model is too simple to be literally true, but its central quantity, **beta**, is one of the most used numbers in finance: it's on every stock's data page, it's how hedge funds hedge market exposure, and it's the yardstick every active manager is judged against.

### Step 1: The market portfolio, before any formula

Recall two-fund separation from Lesson 3: if every investor uses mean-variance thinking with the same inputs, every investor holds the *same* risky portfolio, just in different amounts. But all the stocks in existence have to be held by *someone*. So that common risky portfolio must be the whole market, with each asset weighted by its market value. This is the **market portfolio**, written M. In practice a broad index like the S&P 500 or MSCI World stands in for it. Its expected return is $E[r_m]$ and its volatility $\sigma_m$.

### Step 2: What risk does one stock add to the market portfolio?

Since investors hold M, the question about any single stock $i$ isn't "how volatile is it?" but "how much does it add to the risk of M?" From Lesson 1, the variance of a portfolio is built from covariances. A stock's contribution to the market's variance is driven by its **covariance with the market**, $\text{Cov}(r_i, r_m)$ — not by its own variance. A very volatile stock that moves independently of the market adds almost nothing to the market's risk; its wiggles average out (Lesson 2).

### Step 3: Define beta as a scaled covariance

To make that covariance unit-free, divide by the market's variance. The result is **beta**:

$$\beta_i = \frac{\text{Cov}(r_i, r_m)}{\text{Var}(r_m)} = \frac{\sigma_{im}}{\sigma_m^2}$$

A concrete number: if a stock's covariance with the market is 0.0288 and the market's volatility is 0.15 (variance 0.0225), then $\beta = 0.0288/0.0225 = 1.28$.

Beta reads as a sensitivity, like delta in Stage 2: **when the market moves 1%, this stock tends to move $\beta$%**. With $\beta = 1.28$, a 1% market rally tends to come with a 1.28% gain in the stock, and a 10% market drop with a 12.8% loss. Some reference points:

- $\beta = 1$: moves with the market on average (the market itself has $\beta = 1$ by definition).
- $\beta > 1$: amplifies the market — typical of tech stocks, airlines, small caps.
- $0 < \beta < 1$: dampens it — utilities, consumer staples.
- $\beta < 0$: tends to rise when the market falls — rare for stocks; gold or long-dated government bonds sometimes behave this way.

Using $\text{Cov} = \rho\sigma_i\sigma_m$ gives a second form: $\beta_i = \rho_{im}\,\sigma_i/\sigma_m$. So beta mixes two things: how volatile the stock is relative to the market, and how tightly it's correlated with the market. A stock with 40% volatility but only 0.1 correlation with a 15%-volatility market has $\beta = 0.1 \times 0.40/0.15 \approx 0.27$: wild on its own, but little market risk.

Beta is also the slope of a regression. If you plot a stock's returns against the market's returns and fit a line $r_i = \alpha + \beta r_m + \varepsilon$ by least squares, the slope is exactly $\text{Cov}/\text{Var}$ — the Stage 1 statistics formula for a regression slope. That's how beta is estimated in practice: regress, say, two to five years of the stock's returns on the index's.

### Step 4: Split a stock's risk into systematic and idiosyncratic parts

The regression line splits every return into a market-driven part $\beta r_m$ and a leftover $\varepsilon$, uncorrelated with the market. Variances then add:

$$\sigma_i^2 = \beta_i^2\sigma_m^2 + \sigma_\varepsilon^2$$

The first term is **systematic variance**, the second **idiosyncratic variance** — exactly the two kinds of risk from Lesson 2, now measured stock by stock. Example: a stock with $\sigma_i = 0.40$, $\rho = 0.6$ and $\sigma_m = 0.15$ has $\beta = 0.6(0.40)/0.15 = 1.6$. Systematic variance: $1.6^2(0.0225) = 0.0576$. Total variance: $0.16$. Idiosyncratic variance: $0.16 - 0.0576 = 0.1024$, i.e. idiosyncratic volatility $0.32$. The share of variance explained by the market is $0.0576/0.16 = 0.36 = \rho^2$ — the regression's $R^2$.

### Step 5: The CAPM formula

Put Steps 1–4 together. Only systematic risk should be rewarded, and beta measures systematic risk. The CAPM says expected excess return is proportional to beta:

$$E[r_i] = r_f + \beta_i\,\big(E[r_m] - r_f\big)$$

The bracket is the **market risk premium** — the extra return the market pays over cash, historically somewhere around 4–7% a year for US stocks depending on the period and method. Worked number: with $r_f = 0.03$ and $E[r_m] = 0.08$, a stock with $\beta = 1.28$ should have expected return $0.03 + 1.28(0.05) = 0.094$. A stock with $\beta = 0.5$: $0.03 + 0.5(0.05) = 0.055$. Idiosyncratic volatility appears nowhere in the formula — that's the whole point.

Plotting $E[r_i]$ against $\beta_i$ gives a straight line through $(0, r_f)$ and $(1, E[r_m])$, called the **security market line (SML)**. In CAPM's world, every asset sits exactly on it.

![The security market line rising from cash at β=0 through the market at β=1, with a fund plotted above the line at β=1.5 and a dotted vertical segment down to the line marking its alpha](/diagrams/stage-3/portfolio-theory-and-risk/04-security-market-line.svg)

### Step 6: Alpha — the part CAPM can't explain

Real assets don't sit exactly on the SML. The gap between an asset's actual (or forecast) return and its CAPM return is **alpha**:

$$\alpha_i = r_i - \big[r_f + \beta_i(r_m - r_f)\big]$$

Positive alpha means the asset or fund earned more than its market exposure justifies. This is the most important number in active management. A fund that returned 15% in a year when the market returned 12% sounds good — but if the fund had $\beta = 1.5$ and $r_f = 3\%$, its CAPM benchmark was $0.03 + 1.5(0.09) = 0.165$, so its alpha was $-1.5\%$. It didn't beat the market; it just took more market risk. Hedge funds are paid, in theory, for alpha, not beta — because beta can be bought for a few basis points in an index fund.

### Step 7: Beta in trading — hedging and portfolio beta

Two practical facts follow directly from beta being a covariance scaled by a constant:

**Portfolio beta is a weighted average:** $\beta_p = \sum_i w_i\beta_i$. (Covariance is linear in each argument, so this follows immediately.)

**Beta hedging:** to remove market exposure from a position worth $V$ with beta $\beta$, short $\beta \times V$ of the index (usually via index futures). A 2,000,000 position in a $\beta = 1.28$ stock is hedged by shorting 2,560,000 of index exposure. What's left is roughly $\alpha + \varepsilon$: the stock-specific bet, stripped of market direction. Market-neutral equity funds run exactly this at scale.

**Caveats you'll meet in practice:** estimated betas are noisy and drift over time; betas tend to rise in crises (correlations jump, Lesson 2); and empirically the SML is flatter than CAPM predicts — low-beta stocks have historically earned more than CAPM says, high-beta stocks less (the "low-beta anomaly"). And a single factor misses things like size and value effects. Those failures motivate the next lesson: factor models.

## Examples

**Example 1: Beta, CAPM return and risk split from summary statistics.**
A stock has volatility 30% and correlation 0.5 with the market; the market has volatility 16%. $r_f = 0.02$, $E[r_m] = 0.09$.

- Beta: $\beta = 0.5(0.30)/0.16 = 0.9375$.
- CAPM expected return: $0.02 + 0.9375(0.07) \approx 0.0856$.
- Systematic variance: $0.9375^2(0.0256) = 0.0225$. Total: $0.09$. Idiosyncratic: $0.0675$, so idiosyncratic volatility $\approx 0.2598$.

Three quarters of this stock's variance is idiosyncratic and, per CAPM, earns nothing.

*Why this matters on a desk:* a stock picker's edge lives in that idiosyncratic 75%. A market-neutral fund hedges out the systematic 25% so its P&L depends only on the part it claims to forecast.

**Example 2: Estimating beta from data.**
Simulate five years of daily returns for a stock whose true beta is 1.3, then estimate beta two ways — the covariance formula and a least-squares line fit:

```python
import numpy as np

rng = np.random.default_rng(7)
T = 1260                                   # about 5 years of trading days
r_m = rng.normal(0.0004, 0.01, T)          # market daily returns
eps = rng.normal(0.0, 0.015, T)            # idiosyncratic noise
r_i = 0.0001 + 1.3 * r_m + eps             # true alpha 0.0001, true beta 1.3

beta_cov = np.cov(r_i, r_m)[0, 1] / np.var(r_m, ddof=1)
beta_fit, alpha_fit = np.polyfit(r_m, r_i, 1)
r2 = np.corrcoef(r_i, r_m)[0, 1] ** 2

print(f"beta (cov/var):   {beta_cov:.4f}")
print(f"beta (line fit):  {beta_fit:.4f}")
print(f"daily alpha:      {alpha_fit:.6f}")
print(f"R-squared:        {r2:.4f}")
```

```
beta (cov/var):   1.3654
beta (line fit):  1.3654
daily alpha:      0.000191
R-squared:        0.4204
```

The two beta estimates agree exactly (they are the same formula), and both land at 1.37 rather than the true 1.3: five years of daily data still leaves real estimation error. The estimated daily alpha (0.000191) is almost double the true 0.0001 — alpha is far noisier relative to its size — a preview of why alpha is so hard to prove statistically.

**Example 3: Hedging a small book.**
A \$5,000,000 portfolio holds 40\% in a stock with $\beta = 1.2$, 35\% in one with $\beta = 0.8$, and 25\% in one with $\beta = 1.5$. Portfolio beta: $0.4(1.2) + 0.35(0.8) + 0.25(1.5) = 0.48 + 0.28 + 0.375 = 1.135$. Market exposure: $1.135 \times 5{,}000{,}000 = 5{,}675{,}000$, i.e. the book behaves like 5,675,000 of the index. With index futures whose notional is 200,000 per contract, the hedge is $5{,}675{,}000/200{,}000 = 28.375$, so short about 28 contracts. After the hedge, a 5\% market drop costs the stocks about $1.135 \times 0.05 \times 5{,}000{,}000 = 283{,}750$, i.e. 283,750, while the 28 short contracts gain $28 \times 200{,}000 \times 0.05 = 280{,}000$, i.e. \$280,000; the residual is the unhedged fraction of a contract plus idiosyncratic moves.

## Problems

**Problem 1.** A stock's covariance with the market is 0.018 and the market's volatility is 20%. Compute its beta and its CAPM expected return if $r_f = 2\%$ and the expected market return is 9%.

**Problem 2.** A stock has volatility 40% and correlation 0.1 with the market (market volatility 15%). Another has volatility 18% and correlation 0.9. Compute both betas. Which is "riskier" for a diversified investor, and why does the answer differ from comparing volatilities?

**Problem 3.** A fund returned 14% last year. Its beta is 1.3, the risk-free rate was 3%, and the market returned 10%. Compute the fund's CAPM benchmark return and its alpha. Was the fund's performance impressive?

**Problem 4.** According to CAPM, what is the expected return of an asset with $\beta = -0.3$ if $r_f = 2\%$ and $E[r_m] = 9\%$? Why could a rational investor accept an expected return below the risk-free rate?

**Problem 5.** Show that portfolio beta is the weighted average of individual betas, starting from $\beta_p = \text{Cov}(r_p, r_m)/\text{Var}(r_m)$ with $r_p = \sum_i w_i r_i$.

## Solutions

**Solution 1.** $\beta = 0.018/0.04 = 0.45$. CAPM: $E[r] = 0.02 + 0.45(0.09 - 0.02) = 0.02 + 0.0315 = 0.0515$, about 5.15%.

**Solution 2.** Stock 1: $\beta = 0.1(0.40)/0.15 \approx 0.267$. Stock 2: $\beta = 0.9(0.18)/0.15 = 1.08$. For a diversified investor, stock 2 is riskier: it adds much more to the market portfolio's risk, even though its own volatility is less than half of stock 1's. Stock 1's large volatility is almost all idiosyncratic ($R^2 = 0.01$), which diversifies away in a big portfolio. Standalone volatility answers "how much could this one position swing?"; beta answers "how much does it add to the risk I can't diversify?"

**Solution 3.** Benchmark: $0.03 + 1.3(0.10 - 0.03) = 0.03 + 0.091 = 0.121$, i.e. 12.1%. Alpha: $0.14 - 0.121 = 0.019$, about 1.9%. The fund did beat its risk-adjusted benchmark, but one year of 1.9% alpha is weak evidence: with typical fund tracking error, that could easily be luck. You'd want many years (Lesson 6 on information ratios formalizes this).

**Solution 4.** $E[r] = 0.02 + (-0.3)(0.07) = 0.02 - 0.021 = -0.001$, about −0.1%. An asset with negative beta tends to pay off when the market — and therefore the investor's overall wealth — is falling. It acts like insurance, reducing the risk of the whole portfolio. Investors pay for insurance, so they accept a low (even negative) expected return in exchange for that protection.

**Solution 5.** Covariance is linear in its first argument: $\text{Cov}\big(\sum_i w_i r_i, r_m\big) = \sum_i w_i\,\text{Cov}(r_i, r_m)$. Dividing by $\text{Var}(r_m)$:

$$\beta_p = \frac{\sum_i w_i\,\text{Cov}(r_i, r_m)}{\text{Var}(r_m)} = \sum_i w_i\frac{\text{Cov}(r_i, r_m)}{\text{Var}(r_m)} = \sum_i w_i\beta_i$$

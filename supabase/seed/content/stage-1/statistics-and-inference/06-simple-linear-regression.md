---
title: "Regression I: Simple Linear Regression"
order: 6
est_minutes: 30
---

## Theory

**Step 1: from describing one variable to describing a relationship between two.** Everything up to this point has been about summarizing and testing claims about a single variable — a strategy's returns, a win rate, a difference between two means. Regression is where statistics starts modeling *relationships between* variables, and it's the single most-used tool in quantitative finance: hedge ratios, factor models, beta, pairs-trading spreads, and risk attribution all sit on top of the machinery you're about to build, one piece at a time.

**Step 2: naming the two roles a variable can play.** Start with the simplest possible setup: two variables, and a question about how one moves in relation to the other. Call the thing you want to explain or predict the **dependent variable**, $y$ — for instance, a stock's monthly returns. Call the thing you think might help explain it the **independent variable**, $x$ — for instance, the market index's monthly returns. The whole exercise of regression is to describe, precisely, how $y$ tends to change as $x$ changes.

**Step 3: build the model with a straight line, in words before symbols.** The simplest possible relationship between two variables is a straight line: start at some baseline value, and move up or down by a fixed amount for every unit that $x$ moves. That's the entire model. Formally:

$$
y_i = \beta_0 + \beta_1 x_i + \varepsilon_i
$$

Each piece has a plain-language meaning. $\beta_0$, the **intercept**, is the model's predicted value of $y$ when $x=0$ — the baseline. $\beta_1$, the **slope**, is how much $y$ changes, on average, for a one-unit increase in $x$ — the "fixed amount per unit" from the intuition above. $\varepsilon_i$, the **error term**, is everything about $y_i$ that this simple line doesn't explain: noise, omitted factors, randomness that a straight line through two variables was never going to capture perfectly. No real relationship is perfectly linear, so this term isn't a flaw in the model — it's an honest acknowledgment that the line is an approximation.

**Step 4: from the true (unknown) model to an estimated line.** You never observe $\beta_0$ and $\beta_1$ directly — they describe the true, underlying relationship, which you don't have access to. What you *can* do is use your data to produce estimates, written $\hat{\beta}_0$ and $\hat{\beta}_1$ (the "hat" symbol is the standard notation throughout statistics for "an estimate of"), which define your *fitted* line. The natural next question is: out of all the possible lines you could draw through a scatter of points, which one counts as the "best" line?

**Step 5: defining "best" — minimizing squared distance.** Here's a first attempt at an answer that doesn't quite work: pick the line that makes the sum of all the vertical gaps between the data points and the line as small as possible. The problem is that gaps above the line are positive and gaps below the line are negative, so they can cancel out — a terrible line that's way too high for half the points and way too low for the other half could show a total gap of zero. The fix, just like with variance back in Lesson 1, is to square each gap before adding them up (which also has the same helpful side effect as before: it penalizes large misses much more than small ones). **Ordinary least squares (OLS)** is exactly this: it chooses $\hat{\beta}_0, \hat{\beta}_1$ to minimize the sum of squared residuals — the squared vertical distances between the actual data points and the fitted line:

$$
\min_{\beta_0, \beta_1} \sum_{i=1}^{n} \left(y_i - \beta_0 - \beta_1 x_i\right)^2
$$

**Step 6: the slope formula, and why it's really a ratio you already understand.** This minimization problem has a closed-form solution, and it's worth seeing why it takes the shape it does. The slope answers "how much does $y$ move per unit of $x$," so it makes sense that the formula is built from two pieces: how much $x$ and $y$ move *together* (their covariance), divided by how much $x$ moves *on its own* (its variance):

$$
\hat{\beta}_1 = \frac{\sum_i (x_i - \bar{x})(y_i - \bar{y})}{\sum_i (x_i - \bar{x})^2} = \frac{\text{Cov}(x,y)}{\text{Var}(x)}
$$

and, once you know the slope, the intercept simply forces the line through the "point of averages" — the intercept is whatever value makes the fitted line pass through $(\bar{x}, \bar{y})$:

$$
\hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x}
$$

**Step 7: this formula is a hedge ratio, not just an abstraction.** This slope formula is not just something to memorize — it *is* the hedge ratio you'll compute constantly in practice. If $y$ is a stock's returns and $x$ is the market's returns, $\hat{\beta}_1$ is literally the stock's **beta**: how many percent the stock tends to move for every one percent move in the market. If you're constructing a pairs trade between two correlated stocks, $\hat{\beta}_1$ tells you the ratio in which to size the two legs so the combined position is approximately market-neutral with respect to the common driver.

**Step 8: what's left over — residuals.** Once you have a fitted line, every single observation has a **residual**, $e_i = y_i - \hat{y}_i$ — the gap between what actually happened and what the model predicted for that observation. Residuals are the raw material for the entire next lesson on diagnostics: if the model is well-specified, residuals should look like patternless noise scattered around zero. If they show a trend, a curve, or increasing spread as $x$ changes, that's the model telling you it's missing something.

**Step 9: measuring overall fit — building R-squared from a baseline comparison.** How good is the fit, overall, across every point at once? Start with a baseline: if you knew nothing about $x$, your best guess for any $y$ value would just be $\bar{y}$, the overall average. The question R-squared answers is: how much better does knowing $x$ (via the fitted line) make your predictions, compared to that baseline of just guessing $\bar{y}$ every time? Formally, **R-squared** ($R^2$) is the proportion of the total variation in $y$ that's "explained" by the linear relationship with $x$:

$$
R^2 = 1 - \frac{\sum_i (y_i - \hat{y}_i)^2}{\sum_i (y_i - \bar{y})^2} = 1 - \frac{\text{SS}_{\text{residual}}}{\text{SS}_{\text{total}}}
$$

$R^2$ ranges from 0 (the line explains none of the variation — you'd do just as well predicting $\bar{y}$ for every observation, meaning $x$ bought you nothing) to 1 (the line explains all of it — every point sits exactly on the fitted line).

**Step 10: calibrating what a "good" R-squared looks like in finance.** Don't import intuitions about $R^2$ from other fields. In finance, a single-stock-versus-market regression often has an $R^2$ in the range of 0.2 to 0.4, meaning the market only explains 20-40% of that stock's return variance and the rest is idiosyncratic — that's normal, not disappointing. A very high $R^2$ (say, above 0.9) in a financial context should make you suspicious rather than pleased — it often signals you're regressing something on a near-duplicate of itself (a stock against a very tight sector ETF it's a large constituent of, say) rather than discovering genuine economic structure.

**Step 11: is the slope even real? — testing $\hat{\beta}_1$ against zero.** A good fit and a nonzero slope estimate don't automatically mean the true relationship is real — the same "could this just be noise?" question from Lessons 4 and 5 applies here too. Is the slope you estimated statistically distinguishable from zero, or could it have arisen from an uncorrelated $x$ and $y$ purely by chance? This is structurally identical to the t-tests you already know:

$$
t = \frac{\hat{\beta}_1 - 0}{SE(\hat{\beta}_1)}, \quad df = n - 2
$$

(degrees of freedom drop by 2 here, rather than 1, because two parameters — $\beta_0$ and $\beta_1$ — were estimated from the data, echoing the same logic from Lesson 5's degrees-of-freedom discussion). The formula for $SE(\hat{\beta}_1)$ is more involved than the one-sample case — it depends on the residual variance and the spread of $x$ — but it answers the same question as always: how much would this slope estimate wobble if you re-ran the regression on a different sample? A hedge ratio estimated from 20 days of data comes with a much wider confidence interval than one estimated from 5 years of data, for exactly the same $\sqrt{n}$ reason from Lesson 2 — which matters enormously if you're about to size a hedge based on that estimated ratio.

**Step 12: the assumptions holding this all together.** OLS relies on several assumptions worth naming now, even though the next lesson goes deeper into detecting when they fail: **linearity** (the true relationship is approximately a straight line, or has been transformed to be one), **independence** of the error terms (violated by autocorrelated time series — a chronic issue in daily financial data), **homoscedasticity** (the spread of residuals is roughly constant across the range of $x$ — often violated in finance, where volatility clusters and error variance can be much larger during turbulent periods), and **normality of errors** (mainly needed for the validity of small-sample hypothesis tests and confidence intervals, less critical with large $n$ thanks to the CLT). When these assumptions are stretched, your point estimate of $\hat{\beta}_1$ often remains reasonable, but the standard errors — and therefore your confidence intervals and p-values — can become unreliable, sometimes badly so.

**Step 13: one relationship this lesson cannot tell you about.** One last, critical caveat, previewed here and expanded fully in the final lesson of this unit: a statistically strong linear relationship between $x$ and $y$ tells you they move together in your sample. It does not, on its own, tell you that changing $x$ *causes* a change in $y$. A high, significant $R^2$ between two assets' returns might reflect a genuine economic linkage, a shared underlying driver, or pure coincidence over the sample period — regression describes association, and establishing causation requires additional reasoning about mechanism, timing, and what else could explain the pattern.

## Examples

**Example 1: Estimating a stock's beta via regression.**
You regress a stock's monthly returns ($y$) on the market index's monthly returns ($x$) over 24 months. Suppose the sample covariance between $x$ and $y$ is $\text{Cov}(x,y) = 0.0018$ and the sample variance of the market returns is $\text{Var}(x) = 0.0012$. The chart below shows what this looks like in practice — 24 months of scatter, the fitted OLS line running through them, and a few of the residuals (the vertical gaps from Step 8) marked explicitly:

![Scatter of stock vs market monthly returns with a fitted OLS line of slope about 1.5 and three residual gaps marked](/diagrams/stage-1/statistics-and-inference/06-regression-scatter-and-residuals.svg)

$$
\hat{\beta}_1 = \frac{0.0018}{0.0012} = 1.5
$$

If $\bar{y} = 0.010$ (1.0% average monthly return) and $\bar{x} = 0.007$ (0.7% average monthly market return):

$$
\hat{\beta}_0 = 0.010 - 1.5 \times 0.007 = 0.010 - 0.0105 = -0.0005
$$

*Why this matters on a desk*: a beta of 1.5 means this stock tends to move 1.5% for every 1% market move — it's a high-beta name. If you wanted a market-neutral position long this stock, you'd need to short approximately 1.5x the dollar amount in the index to hedge out the market-driven component of its return.

**Example 2: Computing R-squared for a factor regression.**
Suppose the total sum of squares of a stock's monthly returns around its mean is $\text{SS}_{\text{total}} = 0.020$, and after fitting the regression against the market, the residual sum of squares is $\text{SS}_{\text{residual}} = 0.014$.

$$
R^2 = 1 - \frac{0.014}{0.020} = 1 - 0.7 = 0.3
$$

*Why this matters on a desk*: the market explains 30% of this stock's return variance; the other 70% is idiosyncratic (company-specific news, sector effects, noise). This is a fairly typical single-stock $R^2$ — it tells a risk manager that hedging out market beta alone leaves the majority of this position's risk untouched.

**Example 3: Testing significance of a hedge ratio with limited data.**
A pairs-trading desk estimates a hedge ratio $\hat{\beta}_1 = 0.85$ between two related stocks using only 15 days of data, and computes $SE(\hat{\beta}_1) = 0.50$.

$$
t = \frac{0.85 - 0}{0.50} = 1.70, \quad df = 15 - 2 = 13
$$

With $df=13$, the two-sided 5% critical value is around 2.16 — since $1.70 < 2.16$, the estimated hedge ratio is not statistically distinguishable from zero at conventional significance, despite a seemingly reasonable point estimate.

*Why this matters on a desk*: with only 15 data points, you don't have enough evidence to be confident this hedge ratio reflects a real, stable relationship rather than noise — sizing a hedge on it would be premature; more data (or a shorter, higher-frequency window with more observations) is needed before trusting this number.

## Problems

**Problem 1.** Given $\text{Cov}(x,y) = 0.0009$ and $\text{Var}(x) = 0.0006$, compute the OLS slope estimate $\hat{\beta}_1$.

**Problem 2.** Using the slope from Problem 1, and given $\bar{x} = 0.01$ and $\bar{y} = 0.02$, compute the intercept $\hat{\beta}_0$.

**Problem 3.** A regression has $\text{SS}_{\text{total}} = 500$ and $\text{SS}_{\text{residual}} = 150$. Compute $R^2$ and interpret it in one sentence.

**Problem 4.** Explain why a very high $R^2$ (e.g., 0.97) in a regression of one individual stock's daily returns on another individual stock's daily returns should raise suspicion rather than excitement, in a typical equities context.

**Problem 5 (finance-flavored).** A quant regresses a small-cap stock's weekly returns on a broad market index's weekly returns using 30 weeks of data and obtains $\hat{\beta}_1 = 1.1$ with $SE(\hat{\beta}_1) = 0.60$. Compute the t-statistic (df = 28), and using a two-sided 5% critical value of approximately 2.05 for this df, determine whether the estimated beta is statistically distinguishable from zero. What does your conclusion imply about using this beta estimate to hedge the position right now?

**Problem 6 (harder, finance-flavored).** A desk is comparing two hedge ratio estimates for the same pair of stocks: Estimate A comes from a regression using 20 days of 5-minute intraday returns (a large number of observations, but over a short calendar window of just 4 trading days). Estimate B comes from a regression using 500 days of daily returns (2 years). Both produce a similar point estimate of $\hat{\beta}_1 \approx 0.9$. Discuss at least two reasons why Estimate B might still be more trustworthy for a hedge that will be held over weeks to months, despite Estimate A technically having more raw data points.

## Solutions

**Solution 1.**
$\hat{\beta}_1 = \text{Cov}(x,y)/\text{Var}(x) = 0.0009/0.0006 = 1.5$.

**Solution 2.**
$\hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x} = 0.02 - 1.5 \times 0.01 = 0.02 - 0.015 = 0.005$.

**Solution 3.**
$R^2 = 1 - 150/500 = 1 - 0.3 = 0.7$.
Interpretation: 70% of the total variation in the dependent variable is explained by the linear relationship with the independent variable in this regression.

**Solution 4.**
Individual stocks' returns are driven by many largely idiosyncratic factors (company-specific news, earnings, sector-specific events) in addition to any shared driver, so under normal circumstances you'd expect a meaningful chunk of unexplained (idiosyncratic) variance, keeping $R^2$ well below 1 — single-stock-to-single-stock or single-stock-to-index regressions typically land in the 0.1-0.5 range. An $R^2$ as high as 0.97 usually indicates that the two variables aren't really economically distinct in the way you think — for instance, one stock might be an extremely dominant, heavily-weighted constituent of an index used as the other variable, two tickers might represent related share classes of the same company, or there could be a data error (e.g., accidentally using overlapping or duplicated price series) rather than a genuine, informative economic relationship.

**Solution 5.**
$t = 1.1/0.60 \approx 1.83$. Since $1.83 < 2.05$, the estimated beta is not statistically significant at the 5% level — the data doesn't let you confidently rule out a true beta of zero. This means the point estimate of 1.1 comes with substantial uncertainty; hedging the position using this beta estimate as if it were precisely known would be risky, since the true beta could plausibly be quite different (including much lower, or even near zero) than the 1.1 point estimate suggests. More data, or corroborating evidence (e.g., a similar beta from other estimation windows or from a fundamentals-based comparison), would be prudent before committing to a hedge sized on this number alone.

**Solution 6.**
Two reasons Estimate B may be more trustworthy for a multi-week-to-month hedge: (1) Autocorrelation and microstructure noise are severe at 5-minute intraday frequency — bid-ask bounce, order-flow clustering, and very short-term mean reversion can distort a hedge ratio estimated from ultra high-frequency data, and the "effective" independent sample size in Estimate A's 20-day window of 5-minute bars is likely much smaller than the raw observation count suggests (echoing the independence caveat from Lessons 2 and 5). (2) Estimate A only spans 4 calendar days, meaning it captures the relationship between these two stocks under whatever narrow, possibly unusual market conditions prevailed during that brief window — it may not generalize to the different regimes (varying volatility, sector rotations, macro conditions) the hedge will actually be held through over the coming weeks or months. Estimate B, spanning 2 years of daily data, averages over many different market regimes and is far more likely to reflect a stable, persistent relationship between the two stocks rather than a short-lived, regime-specific artifact — even though it has fewer raw data points than Estimate A.

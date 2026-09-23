---
title: "Regression II: Multiple Regression and Interpreting Coefficients"
order: 7
est_minutes: 30
---

## Theory

**Step 1: one predictor was never going to be enough.** A single stock's returns aren't driven by just one thing. The market matters, but so does the stock's sector, its size, its valuation profile, its momentum, and a dozen other factors that quant researchers have spent decades cataloguing. The simple linear regression from the last lesson only lets you isolate the relationship with one predictor at a time — if you regress a stock's returns on the market alone, and small stocks in your sample happen to also move more than large stocks for reasons that have nothing to do with the market, your market coefficient has no way to separate the two effects; it just absorbs both into one number. Multiple regression fixes this by including several predictors simultaneously.

**Step 2: extending the line to more than one dimension.** The model generalizes in the most direct way possible — just keep adding predictor terms to the equation from Lesson 6:

$$
y_i = \beta_0 + \beta_1 x_{1i} + \beta_2 x_{2i} + \cdots + \beta_k x_{ki} + \varepsilon_i
$$

**Step 3: what a coefficient means once it's no longer alone — "holding constant," built from an example.** Here's the idea that makes multiple regression worth the extra complexity, explained before the formal name for it. Imagine comparing two stocks that have the exact same market exposure but different sizes — one large-cap, one small-cap — and asking whether size, by itself, predicts a return difference between them. That's a genuinely different question from "does size predict returns in general," because in the second version, size differences might just be dragging along market-exposure differences too, and you'd never know how much of the observed effect belongs to which factor. Each coefficient $\beta_j$ in a multiple regression, called a **partial regression coefficient**, answers exactly the first, cleaner version of the question: it's the expected change in $y$ for a one-unit increase in $x_j$, *holding all other predictors in the model constant* — mathematically comparing observations that are identical on every other included variable and differ only in $x_j$. Put both a market factor and a size factor into one regression, and each coefficient now represents that factor's contribution *net of* the other, which is a fundamentally more useful question than either simple regression could answer alone.

**Step 4: the workhorse example — a multi-factor model.** This is the essence of a **multi-factor model**, the backbone of quantitative equity investing. The famous Fama-French three-factor model, for instance, is nothing more than a multiple regression of a stock's (or portfolio's) excess returns on the market factor, a size factor (small-minus-big), and a value factor (high-minus-low book-to-market):

$$
R_i - R_f = \alpha_i + \beta_1 (R_m - R_f) + \beta_2 \cdot SMB + \beta_3 \cdot HML + \varepsilon_i
$$

Here, the intercept $\alpha_i$ takes on special meaning: it's the average return *left over* after accounting for the stock's exposure to all three factors — the famous "alpha" that every active manager claims to generate, and that a rigorous multi-factor regression is precisely designed to test for.

**Step 5: a problem that only shows up once you have more than one predictor.** OLS still estimates the coefficients by minimizing the sum of squared residuals, exactly as before, and $R^2$ still measures overall explained variance. But here's a thought experiment that reveals a new problem: take any regression, and add one completely random, meaningless column of numbers as an extra predictor. What happens to $R^2$? It goes up, or at worst stays exactly the same — never down. This isn't a coincidence; it's mechanical. OLS always has slightly more flexibility to fit the noise in your specific sample with one more predictor available, even a useless one, so raw $R^2$ can never tell you whether a new predictor actually helped or just gave the model more room to chase noise.

**Step 6: fixing the problem — adjusted R-squared.** The fix is **adjusted $R^2$**, which explicitly penalizes for the number of predictors $k$, canceling out the mechanical inflation from Step 5:

$$
R^2_{\text{adj}} = 1 - (1 - R^2)\frac{n-1}{n-k-1}
$$

Because of that penalty, adjusted $R^2$ can actually *decrease* when you add a predictor that doesn't pull its weight — which is exactly the behavior you want from an honest metric. Use adjusted $R^2$, not raw $R^2$, whenever you're deciding whether a new factor genuinely belongs in your model.

**Step 7: testing one coefficient at a time — and the problem that creates.** Each individual coefficient $\hat{\beta}_j$ comes with its own standard error and its own t-test ($H_0: \beta_j = 0$), exactly as in simple regression, letting you ask "is this specific factor's contribution statistically distinguishable from zero, once the others are accounted for?" But a problem specific to multiple regression lurks here. Picture two predictors that are themselves highly correlated with each other — say a "value" factor and a "quality" factor that happen to move together in your sample. The regression is now being asked to split credit between two variables that barely differ from each other in the data, and it genuinely struggles: both coefficients' standard errors inflate (sometimes dramatically), the estimates become unstable (small changes in the data can swing the coefficients wildly, even flipping their sign), and you can end up with a model that has a great overall $R^2$ and jointly significant predictors, yet no single coefficient looks individually significant. This is **multicollinearity**, and that exact pattern — strong joint significance, weak individual significance, unstable coefficients — is its fingerprint. A common diagnostic is the **variance inflation factor (VIF)**; VIFs above roughly 5 to 10 are generally treated as a warning sign worth investigating, for instance by dropping or combining the redundant factors, or by accepting wider uncertainty on individual coefficients while still trusting the model's overall fit.

**Step 8: two opposite ways to build a bad model.** Building a multi-factor regression well requires judgment about which variables to include, and there are two opposite failure modes worth naming separately, because they call for opposite fixes.

**Omitted variable bias** happens when you leave out a factor that both affects $y$ and is correlated with a factor you did include — the coefficient on the included factor then absorbs some of the omitted factor's true effect, biasing your estimate. This is precisely the mechanism from Step 1: a naive market-only beta can be distorted by an unmodeled size or momentum effect that's silently riding along with the market exposure in your sample.

**Overfitting** sits at the opposite extreme: throwing in so many predictors — especially ones chosen because they happened to correlate with $y$ in your specific historical sample — that the model fits the noise in your sample beautifully but fails to generalize out of sample. This failure mode is endemic in quant research, precisely because it's tempting (and computationally trivial) to test dozens of candidate factors and keep whichever ones show significant coefficients. That's the multiple-comparisons problem from Lesson 4, reappearing here in a new costume, now applied to factor selection instead of strategy selection: a model built this way can show an impressively high in-sample $R^2$ and statistically "significant" coefficients that are almost entirely artifacts of having searched over many candidate predictors, and will typically perform much worse on new, out-of-sample data.

**Step 9: significant is not the same as important — again, but now per-factor.** A related and easily missed error, echoing Lesson 4's statistical-versus-practical-significance distinction, is confusing statistical significance of a coefficient with its practical importance for a hedge or portfolio-construction decision. A factor loading might be highly statistically significant (a very confident estimate that it's nonzero) while being economically tiny (contributing very little to actual return variance), or the reverse — an economically large but noisy factor loading. Always look at a coefficient's magnitude and its confidence interval together, not just its p-value.

**Step 10: a snapshot, not a law of nature.** Finally, when interpreting any multi-factor regression for trading purposes — using factor loadings to construct a hedge, or attributing a portfolio's historical performance to specific risk factors — remember that all of these coefficients are estimated over one specific historical sample and are subject both to sampling uncertainty and to the assumption that the estimated relationships remain stable going forward. A factor model is a snapshot of average historical relationships, not an immutable law; the diagnostics in the next lesson exist precisely to stress-test how much you should trust that snapshot.

## Examples

**Example 1: Isolating a size effect from a market effect.**
A researcher regresses a small-cap stock's monthly returns on the market factor alone and gets $\hat{\beta}_{\text{mkt}} = 1.3$ (simple regression). Adding a size factor (SMB) to a multiple regression, the market coefficient drops to $\hat{\beta}_{\text{mkt}} = 1.05$, and the size coefficient comes out $\hat{\beta}_{\text{SMB}} = 0.6$ (both statistically significant).

*Why this matters on a desk*: the simple regression's beta of 1.3 was partly capturing the stock's size exposure (small stocks tend to have both higher market beta and positive SMB loading in many periods), not purely its sensitivity to the market. If you hedged using the naive beta of 1.3, you'd be over-hedging the market component and completely ignoring a real, separate size exposure that a market-only hedge wouldn't touch.

**Example 2: Adjusted R-squared catching a useless factor.**
A three-factor model (market, size, value) on a portfolio's returns has $R^2 = 0.62$ with $n=60$ months, $k=3$. Adding a fourth, essentially random/irrelevant factor bumps $R^2$ up trivially to $0.625$.

Adjusted $R^2$ before: $1 - (1-0.62)\frac{59}{56} = 1 - 0.38 \times 1.0536 \approx 1 - 0.4004 = 0.5996$.
Adjusted $R^2$ after (k=4, so denominator $n-k-1=55$): $1 - (1-0.625)\frac{59}{55} = 1 - 0.375 \times 1.0727 \approx 1 - 0.4023 = 0.5977$.

*Why this matters on a desk*: raw $R^2$ went up (0.620 → 0.625), which could mislead someone into thinking the new factor helped. Adjusted $R^2$ actually went down slightly (0.5996 → 0.5977), correctly flagging that the fourth factor isn't earning its place in the model — a useful automatic check against factor bloat.

**Example 3: Multicollinearity between two related factors.**
A quant includes both a "value" factor and a "quality" factor in a regression, and these two factors have a sample correlation of 0.85 with each other over the estimation window. The regression produces a high overall $R^2$ and a significant F-test (jointly, the factors matter), but the individual t-statistics for value and quality are both small (e.g., $t = 0.9$ and $t=1.1$), and their coefficient signs flip when a few months of data are dropped and the regression is re-run.

*Why this matters on a desk*: this pattern — strong joint significance, weak individual significance, unstable coefficients — is the classic fingerprint of multicollinearity. Reporting either coefficient individually as "the effect of value" or "the effect of quality" would be misleading; the honest conclusion is that this data can't cleanly separate the two effects, and a portfolio manager should treat the two factor loadings as jointly uncertain rather than trusting either number in isolation.

## Problems

**Problem 1.** A multiple regression has $R^2 = 0.55$, $n=48$, $k=2$ predictors. Compute the adjusted $R^2$.

**Problem 2.** The same regression from Problem 1 adds a third predictor and $R^2$ rises to 0.56. Recompute adjusted $R^2$ with $k=3$ and state whether the new predictor appears to be earning its place in the model.

**Problem 3.** Explain, using your own simple example (not one from this lesson), what "holding other variables constant" means for interpreting a single coefficient in a multiple regression.

**Problem 4.** A regression of a stock's returns on both a "momentum" factor and a "short-term reversal" factor (which are, by construction, often negatively correlated with each other in real data) yields a strong overall $R^2$ but neither individual coefficient is statistically significant on its own. What phenomenon is likely at play, and what would you check to confirm it?

**Problem 5 (finance-flavored).** A quant builds a return-attribution model for a fund by regressing its monthly excess returns on five factors: market, size, value, momentum, and a "low-volatility" factor. All five factors were chosen after testing 25 candidate factors and keeping the five with the best individual t-statistics from that search. Explain the statistical concern with this factor-selection process and what you'd want to see before trusting the resulting alpha estimate.

**Problem 6 (harder, finance-flavored).** A quant wants to determine whether a newly proposed "quality" factor adds real explanatory power to an existing four-factor model (market, size, value, momentum) that already has an adjusted $R^2$ of 0.71 on a fund's monthly returns over 5 years of data. After adding the quality factor, adjusted $R^2$ rises to 0.735, and the quality factor's own coefficient has $t=2.4$ (statistically significant at 5%). Walk through why this combination of evidence (a rise in adjusted $R^2$ plus an individually significant new coefficient) is meaningfully stronger support for including the factor than either piece of evidence alone, and name one thing you'd still want to check before adopting this five-factor model going forward.

## Solutions

**Solution 1.**
$R^2_{\text{adj}} = 1 - (1-0.55)\frac{n-1}{n-k-1} = 1 - 0.45 \times \frac{47}{45} = 1 - 0.45 \times 1.0444 \approx 1 - 0.470 = 0.530$.

**Solution 2.**
With $k=3$: $R^2_{\text{adj}} = 1 - (1-0.56)\frac{47}{44} = 1 - 0.44 \times 1.0682 \approx 1 - 0.470 = 0.530$.
Adjusted $R^2$ stayed essentially flat (0.530 → 0.530, i.e., no real improvement) even though raw $R^2$ rose slightly from 0.55 to 0.56. This suggests the third predictor is not meaningfully earning its place in the model — the small rise in raw $R^2$ is roughly what you'd expect just from adding one more degree of freedom to fit noise, not genuine additional explanatory power.

**Solution 3.**
Example: suppose you regress a person's salary on both years of education and years of work experience. The coefficient on "years of education" represents the expected change in salary for one additional year of education, *assuming years of work experience is the same* — i.e., comparing two people with identical work experience but differing by one year of education. This isolates the specific contribution of education from the separate contribution of experience, even though in the real world people with more education might also tend to have different amounts of experience; the regression coefficient mathematically adjusts for that by "netting out" the experience-related component before measuring education's effect.

**Solution 4.**
This is a classic multicollinearity pattern. When two predictors are strongly (here, negatively) correlated with each other, the regression has difficulty statistically distinguishing their individual, separate contributions to the outcome — the standard errors of both coefficients inflate, even though jointly (combined) they explain a good amount of variance in $y$ (reflected in the strong overall $R^2$). To confirm, you'd check the correlation between the two factors directly, compute variance inflation factors (VIFs) for each predictor, and see if dropping one of the two correlated factors leaves the overall model fit ($R^2$) roughly unchanged while making the remaining factor's coefficient more precisely estimated (smaller standard error, more stable across sub-samples).

**Solution 5.**
The concern is a factor-selection version of the multiple-comparisons problem from Lesson 4: by testing 25 candidate factors and retaining only the 5 with the best individual t-statistics, the selection process is essentially designed to find impressive-looking coefficients purely by chance, even if some or all of the true underlying relationships are weak or nonexistent. The resulting "significant" t-statistics on the chosen 5 factors are optimistically biased because they've already been filtered for significance rather than chosen independently of the outcome. Before trusting the resulting alpha estimate, you'd want to see the model validated on a genuinely fresh out-of-sample period (data not used in the original 25-factor search), ideally with the same 5 factors re-tested without further cherry-picking, and/or a multiple-comparisons-adjusted significance threshold applied retroactively to the original search.

**Solution 6.**
A rise in adjusted $R^2$ alone could, in principle, be a modest, possibly noise-driven improvement, and an individually significant coefficient alone doesn't guarantee the factor meaningfully improves the model's overall explanatory power (a coefficient can be "significant" — distinguishable from zero — while still contributing little to overall fit, especially if its variance is tiny). Seeing both signals agree — a genuine (not just cosmetic) increase in adjusted $R^2$, which specifically penalizes for adding a parameter, *combined with* a t-statistic well above the ~2.0 threshold for the new coefficient — is stronger, more mutually corroborating evidence that the quality factor is capturing real, distinct explanatory information beyond what market, size, value, and momentum already provide, rather than being an artifact of one particular statistical test. Before adopting the five-factor model, you'd still want to check the new factor's stability out-of-sample (does the quality factor's coefficient and its contribution to adjusted $R^2$ hold up on more recent data not used in this estimation?) and check for multicollinearity between the quality factor and the existing four factors, since a factor correlated with, say, low-volatility-adjacent components of the value or momentum factors could still be partially redundant even while showing a significant coefficient.

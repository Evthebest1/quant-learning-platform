---
title: "Competitions and Public Research"
order: 3
est_minutes: 30
---

## Theory

Portfolio projects (Lesson 2) are graded by you. Competitions and public research are graded, at least partly, by someone else — which is exactly what makes them credible (Lesson 1, Step 2). This lesson covers the main types, what a ranking really tells a reader, the statistical traps inside leaderboards, and how to turn your work into public research people actually read.

### Step 1: The three kinds of external scoring

1. **Data-science competitions.** A host releases training data and scores your predictions on hidden test data. Kaggle is the best-known platform, and trading firms have hosted finance-themed competitions there (Jane Street, Optiver and Two Sigma have each run at least one). Scoring is mechanical and fair, and a good finish is widely recognized.
2. **Trading competitions and challenges.** Simulated markets where you trade against other participants or a scripted environment — university trading competitions, and firm-run online challenges such as IMC's Prosperity. They test decision-making, speed and risk management rather than pure prediction.
3. **Puzzles and public research.** Monthly puzzles published by some firms (Jane Street runs a well-known one), and your own blog posts, research notes or paper replications. Nobody gives you a rank, but the work is public, dated and judged by readers.

### Step 2: What a ranking actually means

A rank is a sample of one. Before reading too much into it, ask three questions:

- **How many competitors?** Top 10 of 40 is different from top 10 of 4,000.
- **How much data was the score based on?** A score measured on a small test set is noisy.
- **Did the format reward skill or risk-taking?** (Step 4.)

Recruiters know this. A strong finish is a great conversation starter, but they'll ask *how* you got there — so the write-up of your approach often matters as much as the rank.

### Step 3: The leaderboard trap

Most data competitions show a **public leaderboard**, scored on a small part of the test data, while the final ranking uses a separate **private leaderboard** on the rest. Why? Because if you submit many times and keep whatever scores best on the public board, you are fitting to noise in that small sample.

Here is the size of the effect. Suppose a public test set has 1,000 rows and a model with zero skill has true accuracy 50%. Its public score has standard error

$$\sqrt{\frac{0.5 \times 0.5}{1000}} \approx 0.0158,$$

about 1.6 percentage points. Submit 200 different zero-skill models and the best public score will typically be around 54% — about 2.7 standard errors above 50% — purely by luck. On the private leaderboard it falls back to about 50%. The big drop in rank when the private board is revealed is called a **shake-up**, and it punishes exactly the people who chased the public board.

The lesson carries straight over to research: choosing among many backtests by their in-sample Sharpe is the same mistake (see Overfitting and Multiple Testing in Backtesting & Strategy Evaluation). Trust your own **cross-validation** (scoring on held-out folds of the training data), not the public board.

![Public vs private leaderboard accuracy for 200 zero-skill models: the public winner at 54.6% scores 48.0% privately](/diagrams/stage-7/building-your-track-record/03-leaderboard-shake-up.svg)

### Step 4: Winner-take-all formats reward variance

In many trading competitions, only the top few finishers matter. That changes the optimal strategy. A **convex payoff** — one where you gain a lot from finishing first and lose nothing extra from finishing last instead of middle — rewards taking *more* risk than you'd ever take with real money.

Simple numbers: 49 competitors all play safely, each ending with a return drawn from a normal distribution with mean 2% and standard deviation 1%. The best of them typically ends around 4.2%. If you play safely too, you win about 1 time in 50. If you instead take a huge gamble — mean 0%, standard deviation 20% — you beat the best safe player about 41% of the time. Your expected return is *lower*, yet your chance of winning is roughly twenty times higher.

Two consequences:

- A winning result in a short winner-take-all competition says more about the risk the winner took than about their skill.
- If you win this way, say so in an interview. "I recognized the payoff was convex and sized up accordingly — I wouldn't trade real capital like that" shows understanding. Pretending it was pure skill shows the opposite.

![Return distributions: a narrow safe player vs a wide gamble that beats the best of 49 safe players about 41% of the time](/diagrams/stage-7/building-your-track-record/03-winner-take-all-gamble.svg)

### Step 5: Public research — replicate before you innovate

The most reliable way to produce good public research as a student is **replication**: take a published result (a well-known academic anomaly, a factor, a volatility-forecasting method), rebuild it from scratch on data you can get, and report what you find — especially on a more recent period the original authors didn't see.

Replication is valuable because:

- You learn the real mechanics (data cleaning, costs, timing) that papers gloss over.
- The answer is interesting either way: "it still works" or "it decayed after publication".
- Readers can compare your numbers to the original, which makes your work checkable.

### Step 6: Writing a post people read

A research blog post follows the same structure as a README (Lesson 2): question, answer first, method, one or two charts, limitations. Keep it to what one reader can absorb in ten minutes. Date it, link the code, and post it where your target audience reads — a personal site, LinkedIn, or a relevant forum. Over a year, a handful of careful posts become a timestamped public track record of how you think — rung 3–4 of the credibility ladder from Lesson 1.

## Examples

### Example 1: Is a leaderboard gap real?

Two of your models score 52.4% and 51.8% accuracy on a 1,000-row public leaderboard. The standard error of a single score near 52% is $\sqrt{0.52 \times 0.48 / 1000} \approx 0.0158$. The 0.6-point gap is under half of one standard error. You can't tell these models apart on this board; choose using cross-validation on your much larger training set instead.

### Example 2: The value of a gamble in a winner-take-all contest

Using the setup of Step 4 (49 safe players with returns from a normal distribution with mean 2% and standard deviation 1%), a simulation of 200,000 contests gives: the best safe player averages about 4.24%, and a player choosing a normal distribution with mean 0% and standard deviation 20% finishes first in about 41% of contests. Playing safely wins about $1/50 = 2\%$ of the time. The contest structure, not skill, drives the result.

### Example 3: Framing a replication post

Title: "Does the 12-1 momentum factor still work in European equities? A replication, 2000–2024." Opening lines: "**Answer:** Mostly no after 2010. Before costs the long/short portfolio earns a Sharpe of about 0.6 over the full period, but only about 0.1 since 2010, and it suffered a sharp drawdown in 2009." (Numbers here are illustrative placeholders for the format — your own results go in their place.) Then data sources, method, a cumulative-return chart split by period, limitations and a link to the code.

## Problems

**Problem 1.** A public leaderboard is scored on 2,000 rows. Your model scores 52.0% accuracy. Compute the standard error of that score. A teammate's model scores 52.5%. Should you switch to it based on this?

**Problem 2.** Explain in three or four sentences why submitting 200 variations and choosing the one with the best public leaderboard score tends to produce a worse *private* rank than choosing by cross-validation.

**Problem 3.** In a one-week trading simulation, the single prize goes to the highest return, and there is no penalty for losing money. You believe you have a small real edge. Describe how you'd size risk and why. Then say how you'd describe the result in an interview if you win.

**Problem 4.** A classmate finished 3rd out of 400 in a one-week winner-take-all trading simulation and claims it proves they're a skilled trader. Give two reasons the result is weak evidence of skill and one piece of additional information that would make it stronger.

**Problem 5.** You replicate a well-known published anomaly on data from after the paper's publication and find the effect is about one third of the original size and not statistically significant. Is this worth publishing? Write the "Answer" sentence for the top of your post.

**Problem 6.** Suppose the zero-skill public score in Step 3 is approximately normal with mean 50% and standard deviation 1.58 percentage points. What is the probability that a *single* zero-skill model scores at least 53.2% on the public board? (Use $P(Z > 2.03) \approx 0.021$.) Using this, roughly how many of 200 zero-skill submissions would you expect to score that high?

## Solutions

**Solution 1.** $\text{SE} = \sqrt{0.52 \times 0.48 / 2000} \approx 0.0112$, about 1.1 percentage points. The 0.5-point difference is less than half a standard error (and because the two models are scored on the same rows, the *difference* has its own, typically smaller, standard error that depends on how often they disagree). Either way, this gap alone is not evidence. Compare them with cross-validation on the full training set and pick the one that's better there.

**Solution 2.** Each public score equals the model's true skill plus noise from the small public sample. When you pick the maximum of 200 noisy scores, you systematically pick models whose noise happened to be large and positive — you're selecting on luck. That luck doesn't carry over to the private set, so the chosen model's private score regresses toward its (possibly mediocre) true skill. Cross-validation uses more data and isn't the metric being maximized over hundreds of tries, so it's a less biased guide.

**Solution 3.** Because the payoff is convex (only first place pays and losses cost nothing extra), increasing variance increases the probability of finishing first, even at the cost of some expected return. So you'd take much larger positions than you'd ever use with real money, concentrating risk where your edge is. If you win, say so honestly: "The contest paid only first place, so I deliberately took far more risk than I would with real capital; my edge was X, but the win was also partly the variance I chose." That shows you understand payoff structure and risk, which is more impressive than claiming pure skill.

**Solution 4.** (1) A single one-week result is extremely noisy — a few trades can decide it. (2) The winner-take-all format rewards taking large risks, so top finishers are disproportionately high-variance players, skilled or not. Stronger evidence would be, for example: consistent top-decile finishes across several independent competitions, or a trade log showing a positive average edge per trade with risk controlled, rather than one large winning bet.

**Solution 5.** Yes — a careful out-of-sample replication is valuable either way, and "the effect decayed after publication" is an interesting, well-known type of finding that practitioners care about. Model sentence: "**Answer:** After publication the anomaly's return fell to about a third of the original estimate and is no longer statistically significant, consistent with the effect being arbitraged away or partly a product of the original sample."

**Solution 6.** $53.2\%$ is $(53.2 - 50)/1.58 \approx 2.03$ standard deviations above the mean, so the probability is about 0.021 for one model. Among 200 independent zero-skill submissions you'd expect about $200 \times 0.021 \approx 4$ to score at least 53.2% — with no skill at all. That's why a best-of-200 public score of 53–54% is unremarkable.

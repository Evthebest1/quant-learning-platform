---
title: "Portfolio Projects That Impress"
order: 2
est_minutes: 30
---

## Theory

Lesson 1 argued that a student's best evidence is **process evidence**: work that shows you think like a quant. The most flexible form of process evidence is a **portfolio project** — a self-directed piece of research or software, published so others can inspect it. This lesson covers how to pick one, how to build it so it can be trusted, and how to write it up so a busy reviewer is impressed in three minutes.

### Step 1: Know how a reviewer actually reads your project

A recruiter or engineer looking at your GitHub link will typically spend a few minutes, not an hour. In that time they will:

1. Read the top of the **README** (the front-page description file of a repository).
2. Look for a clear result: a table, a chart, a one-line conclusion.
3. Open one or two code files to judge quality.
4. Look for red flags: impossible results, missing costs, no tests.

So the project has to communicate its question, method and result *immediately*, and survive a skeptical glance at the code. Everything below is in service of those three minutes.

### Step 2: Start from a question, not a tool

Weak projects are built around a tool: "Stock prediction with LSTM." Strong projects are built around a question with a checkable answer: "Does the short-term reversal effect in European large caps survive realistic trading costs?"

A good question is:

- **Specific**: one market, one effect, one time period.
- **Falsifiable**: the answer could be "no", and you'd publish that.
- **Connected to real practice**: it touches something a desk cares about — costs, risk, execution, data quality.

A negative result, carefully shown, is still a strong project. "The effect is real before costs and disappears after them" is exactly the kind of conclusion working quants reach every week.

### Step 3: Make it reproducible

**Reproducible** means someone else can run your code and get your numbers. That requires:

- **Pinned environment**: a `requirements.txt` (or similar) listing package versions, so the code runs the same next year.
- **Documented data**: where the data comes from and a script that downloads or prepares it. Never just "I had a CSV".
- **Fixed random seeds**: any simulation or model training uses a set seed, so results don't change between runs.
- **One entry point**: a single command that goes from raw data to the final table or chart.

A reviewer who can clone your repo and reproduce your headline number in five minutes will trust everything else you wrote.

### Step 4: Avoid the classic red flags

Experienced reviewers scan for mistakes you've already met in Backtesting & Strategy Evaluation:

- **Lookahead bias**: using information not available at decision time — for example, normalizing features using the mean of the *whole* dataset, including the future.
- **Survivorship bias**: testing only on companies that still exist today.
- **No costs**: any trading result without spreads and fees.
- **Accuracy without a baseline**: "58% directional accuracy" means nothing until you compare it to always predicting the most common outcome.
- **Too-good results**: a backtested Sharpe of 5 on daily equity data almost always means a bug. Say so yourself before the reviewer does.

### Step 5: Write it up like a research note

Your README should read like a short research note, in this order:

1. **Question** — one or two sentences.
2. **Answer** — the headline result, with the key number, stated first.
3. **Data and method** — what, from where, which period, how you split in-sample and out-of-sample.
4. **Results** — one table or chart, including costs and out-of-sample performance.
5. **Limitations** — what could be wrong, what you'd do next.
6. **How to reproduce** — the exact commands.

Leading with the answer respects the reader's time. Writing limitations yourself signals maturity — you're showing that you know where your own work is weak.

### Step 6: Show engineering quality, briefly

You don't need a huge codebase. You need clean code: functions with clear names, a few **unit tests** (small automated checks that a function gives the right answer on a known input) for the critical calculations like returns or drawdown, and no 2,000-line notebook as the only artifact. A notebook is fine for exploration; the final logic should live in plain `.py` files that the notebook imports.

### Step 7: Match the project to the role

Different roles want different signals:

- **Quant researcher**: a careful statistical study — an effect tested out-of-sample, with multiple-testing awareness.
- **Quant trader**: something about decisions under uncertainty — a market-making simulator, an options pricing and hedging P&L study, a betting-strategy analysis.
- **Quant developer**: a well-engineered tool — a fast backtester, an order book simulator, a clean data pipeline with tests.

Two or three solid projects beat ten half-finished ones. Pin the best ones at the top of your GitHub profile.

## Examples

### Example 1: Rewriting a weak README

**Weak:** "This project uses machine learning to predict stock prices. I used XGBoost and got 61% accuracy. Run main.ipynb."

**Strong:** "**Question:** Can a gradient-boosted model forecast next-day direction for 50 US large caps better than a naive baseline? **Answer:** Barely. Out-of-sample accuracy is 52.1% vs. a 51.4% always-up baseline (2019–2023 test period), and a long/short strategy built on it has a Sharpe of 0.3 after 2 bp costs — not significant over the test window. **Reproduce:** `pip install -r requirements.txt && python run.py`."

The strong version has a lower headline number and is far more impressive, because every claim is checkable and correctly framed.

### Example 2: Catching a baseline problem

A project reports 55% accuracy predicting whether the next day's index return is positive. Over the test period, 54% of days were up. A model that always says "up" scores 54%. The real improvement is 1 percentage point, not 5 — and on roughly 1,000 test days, the standard error of an accuracy near 55% is about $\sqrt{0.55 \times 0.45 / 1000} \approx 0.016$, so a 1-point gap is well within noise.

### Example 3: Making a simulation reproducible

A Monte Carlo option pricer gives 10.43 on one run and 10.47 on the next. Is something broken? Not necessarily: Monte Carlo estimates have standard error $\sigma / \sqrt{n}$ (see Simulating Price Paths with Monte Carlo in Stochastic Processes). Fixing the seed, for example with `rng = np.random.default_rng(42)`, makes every run produce the same number, and reporting the standard error alongside the price shows the reader how precise it is.

## Problems

**Problem 1.** A direction-forecasting project reports 54% accuracy on 2,000 test days. In the test period, 55% of days were up. Evaluate the claim in two or three sentences, including the relevant baseline.

**Problem 2.** A project standardizes each feature as $(x - \bar{x}) / s$ using the mean $\bar{x}$ and standard deviation $s$ computed over the entire 2010–2024 dataset, then trains on 2010–2019 and tests on 2020–2024. Name the bias, explain why it inflates test results, and describe the fix.

**Problem 3.** Rank these three project ideas for someone targeting a quant researcher internship, and justify briefly: (a) "Crypto price predictor with a transformer"; (b) "Does the post-earnings drift effect survive costs in mid-cap stocks, 2010–2024?"; (c) "A personal finance budgeting app".

**Problem 4.** A backtest shows an in-sample Sharpe of 2.1 (2015–2021) and an out-of-sample Sharpe of 0.4 over 2 years (2022–2023). Compute the approximate out-of-sample t-statistic using $t \approx \text{SR}\sqrt{T}$, and write the one-sentence "Answer" line you would put at the top of the README.

**Problem 5.** A Monte Carlo estimate uses $n = 10{,}000$ paths, and the payoff has standard deviation 0.2. What is the standard error of the estimate? Two unseeded runs differ by 0.003. Is that evidence of a bug? (Hint: the difference of two independent estimates has standard error $\sqrt{2}$ times that of one.)

**Problem 6.** List the six sections of a strong project README in order, and for each say in one short phrase what it contains.

## Solutions

**Solution 1.** The baseline of always predicting "up" scores 55%, so 54% accuracy is actually *worse* than the naive rule. With 2,000 days, the standard error is about $\sqrt{0.55 \times 0.45 / 2000} \approx 0.011$, so the model is roughly one standard error below the baseline — no evidence of any predictive skill. The write-up should report the baseline next to the model's accuracy.

**Solution 2.** This is **lookahead bias** (a form of data leakage). The mean and standard deviation used to scale 2010–2019 training data include information from 2020–2024, so the model implicitly "knows" something about the future level and spread of each feature. The fix: compute scaling parameters only on the training window (or, for a rolling setup, only on data available up to each date), then apply those fixed parameters to the test data.

**Solution 3.** Best: (b). It's a specific, falsifiable research question with a real-world constraint (costs), exactly what researchers do. Second: (a) — it can be made good only if reframed around a question and a proper baseline; as stated it's a tool-driven red flag. Last: (c) — it may show software skills, but it doesn't demonstrate any quantitative research ability, so it's weak evidence for this role.

**Solution 4.** $t \approx 0.4 \times \sqrt{2} \approx 0.57$, far below 2. Model answer line: "**Answer:** No reliable edge — the strategy's Sharpe fell from 2.1 in-sample to 0.4 out-of-sample (t ≈ 0.6), consistent with overfitting." Reporting this honestly is much stronger than hiding the out-of-sample result.

**Solution 5.** Standard error: $0.2 / \sqrt{10000} = 0.2 / 100 = 0.002$. The difference of two independent runs has standard error $\sqrt{2} \times 0.002 \approx 0.00283$. A difference of 0.003 is about $0.003 / 0.00283 \approx 1.06$ standard errors — completely normal noise, not a bug. Fixing the seed makes runs identical; reporting the standard error explains the precision.

**Solution 6.** (1) **Question**: the specific thing you're testing. (2) **Answer**: the headline result and key number, first. (3) **Data and method**: sources, period, in-sample/out-of-sample split. (4) **Results**: one table or chart including costs and out-of-sample numbers. (5) **Limitations**: what might be wrong and next steps. (6) **How to reproduce**: the exact commands to regenerate the results.

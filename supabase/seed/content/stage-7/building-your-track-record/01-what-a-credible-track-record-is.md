---
title: "What a Credible Track Record Is"
order: 1
est_minutes: 30
---

## Theory

Everyone who wants a quant job says they are good with markets. Almost nobody can prove it. A **track record** is the proof: a history of decisions and results that someone else can check. This lesson explains what makes a track record believable, why "I made 40% paper trading last summer" convinces nobody, and what you can build instead while you're still a student.

### Step 1: A track record is evidence, and evidence has a reader

Start with who reads it. A recruiter at a trading firm, a portfolio manager hiring a junior researcher, or (later) an investor deciding whether to give you money. Each of them is asking one question: **"Is this person's success likely to repeat, or was it luck, selection or fiction?"**

So a track record isn't judged by how impressive the headline number is. It's judged by how hard it would be to fake, cherry-pick or get by chance. A modest, honest, verifiable record beats a spectacular unverifiable one every time.

### Step 2: Verifiability — could a stranger check it?

**Verifiable** means someone other than you can confirm the record exists and wasn't edited after the fact. Some ways records become verifiable:

- **Third-party statements**: a broker's account statement for real trades. You can't backdate a fill.
- **Timestamps you don't control**: a Git commit history on GitHub, a blog post dated before the outcome, a prediction logged on a public forecasting platform.
- **Public rankings**: a competition leaderboard run by someone else (see Lesson 3).
- **Reproducible code**: a project anyone can re-run and get the same numbers (see Lesson 2).

A spreadsheet of returns you typed yourself fails all four tests. It might be completely honest, but the reader cannot tell.

### Step 3: Why paper-trading claims aren't credible

**Paper trading** means pretending to trade: recording hypothetical buys and sells without real money. It is a great learning tool. As *evidence*, it has four problems:

1. **Selection.** You can run five paper accounts and show the best one. Nobody sees the other four.
2. **Hindsight.** Unless each trade was timestamped before the price moved, it's easy — even unconsciously — to log trades "as of this morning" after seeing the afternoon.
3. **Fill realism.** Paper platforms usually fill you at the last price or the mid-price, instantly, in any size. Real trading pays the bid-ask spread, fees and market impact (see Modelling Transaction Costs and Fills in Backtesting & Strategy Evaluation). A strategy trading many times a day can look profitable on paper and lose money live.
4. **No stakes.** Holding a losing position with real money is psychologically different. Paper records say nothing about discipline under pressure.

A simple number shows how bad selection can be. Imagine someone who emails 6,400 people a stock "call" each week: half are told the market goes up, half that it goes down. Each week they keep only the people who got a correct call. After 6 weeks, $6400 / 2^6 = 100$ people have seen six perfect predictions in a row — from a process with zero skill. Anyone showing you a flawless short record should make you ask: how many records didn't I see?

### Step 4: The statistics problem — short records are mostly noise

Even a perfectly honest, verified record has a second problem: it's usually too short. Recall the **Sharpe ratio** (see Sharpe Ratio and Performance Metrics in Portfolio Theory & Risk): average excess return divided by volatility, annualized.

The Sharpe ratio you *measure* from a record is an estimate of the *true* Sharpe of your process. How noisy is that estimate? For daily or monthly returns, a good rule of thumb is:

$$\text{SE}(\widehat{\text{SR}}) \approx \frac{1}{\sqrt{T}}$$

where $T$ is the length of the record in **years** and SE is the **standard error** — the typical size of the estimation error. With one year of data, the standard error is about 1. So a measured Sharpe of 1.5 from one year is consistent with a true Sharpe anywhere from roughly $-0.5$ to $3.5$.

That gives a quick significance test. The **t-statistic** — how many standard errors the estimate sits above zero — is

$$t \approx \widehat{\text{SR}} \times \sqrt{T}$$

and a t-statistic of about 2 is the usual bar for "probably not luck". A true Sharpe of 1 (good for a real fund) needs $T = (2/1)^2 = 4$ years to reach it. This is why nobody is impressed by three good months — and why Lesson 4 is about measuring yourself honestly rather than proving yourself quickly.

![Band of likely measured Sharpe around a true Sharpe of 1: from âˆ’1 to 3 after one year, clearing zero only after 4 years](/diagrams/stage-7/building-your-track-record/01-sharpe-noise-vs-record-length.svg)

### Step 5: What a student *can* credibly show

If returns can't prove skill quickly, what can? The answer is to shift from **results evidence** to **process evidence** — proof that you think and work the way good quants do. Readers trust:

- **Pre-registration**: writing down your hypothesis, rules and test *before* you see the result, somewhere timestamped. A dated research note saying "I expect X; here's how I'll test it" followed by an honest "it didn't work" is more credible than any backtest.
- **Complete logs**: every trade or prediction, including the losers, with the reasoning at the time.
- **Reproducible work**: code and data steps that a reviewer can re-run (Lesson 2).
- **Externally scored results**: competitions and public challenges where someone else keeps score (Lesson 3).
- **Small real-money records**: modest live trading with broker statements, presented with honest statistics (Lesson 4).

### Step 6: The credibility ladder

Put it together as a ladder, weakest to strongest:

1. Claims with no evidence ("I'm up a lot this year").
2. Self-reported paper trading or backtests with no code.
3. Timestamped predictions or trades, complete, including losses.
4. Reproducible research: public code, clear write-up, out-of-sample tests.
5. Externally scored results (competition ranks) or real-money broker records, with honest statistics about how much they prove.

Your goal as a student isn't to reach a statistically significant P&L — that takes years. It's to climb to rungs 3–5 and show that you understand exactly how much your evidence does and doesn't prove. Interviewers notice that honesty immediately, because it's the same honesty they need from you when you evaluate a strategy with real money on the line.

## Examples

### Example 1: Evaluating a claimed Sharpe ratio

A candidate says: "My strategy had a Sharpe of 3 over the last 3 months of live trading." How much does that prove?

$T = 0.25$ years, so $\text{SE} \approx 1/\sqrt{0.25} = 2$. The t-statistic is about $3 \times \sqrt{0.25} = 1.5$ — below 2. Even taking the record at face value, a true Sharpe of zero is not ruled out. A good response in an interview would be: "Encouraging but not significant; with a true Sharpe near 3 I'd expect to reach $t = 2$ after about $(2/3)^2 \approx 0.44$ years, so I'm continuing to log it."

### Example 2: Spotting selection

A student shows a paper-trading account up 35% in six months. You ask how many accounts or strategies they ran. Answer: "I tried a few ideas, this was the one that worked." That single sentence tells you the displayed record was selected *after* seeing results. Its true expected return could easily be zero: if you run enough zero-skill accounts, one of them will be up 35%.

### Example 3: Upgrading a weak record into a credible one

The same student could instead publish, on GitHub, a repository whose first commit (dated) contains a file `hypothesis.md` describing the rule to be tested and the evaluation period, followed by weekly commits of logged signals and a final report including all five strategies tried and their results. The P&L is no more impressive, but now a reader can see exactly what was tested, when, and how many things were tried. That moves the record from rung 2 to rung 3–4.

## Problems

**Problem 1.** A newsletter scam starts with 12,800 recipients and sends "up/down" predictions, each week keeping only those who received correct calls. After how many weeks are there exactly 200 people who have seen a perfect record? How many perfect predictions have they seen?

**Problem 2.** Using $\text{SE} \approx 1/\sqrt{T}$, how many months of live returns does a strategy with true Sharpe 1.5 need before its expected t-statistic reaches 2? What about a true Sharpe of 0.7?

**Problem 3.** A student tests 20 different paper strategies for one year each. Suppose none has any skill (true Sharpe 0) and each measured Sharpe is approximately normal with standard error 1. What is the probability that at least one of them shows a measured Sharpe above 2? (Use $P(Z > 2) \approx 0.0228$ and assume independence.)

**Problem 4.** A paper-trading record shows an average gross profit of 5 basis points (bp) per day from 3 round trips per day, with every trade filled at the mid-price. In reality each round trip costs the full bid-ask spread of 2 bp plus 0.5 bp in fees. What is the realistic average daily profit?

**Problem 5.** Rank these four pieces of evidence from least to most credible and give one sentence of justification each: (a) a screenshot of a brokerage app showing +22% this year; (b) a GitHub repo with a dated hypothesis file, full signal logs and a final report; (c) "I traded crypto profitably for two years"; (d) a top-3% finish out of 3,000 teams in a forecasting competition scored on hidden data.

**Problem 6.** An interviewer asks: "Your paper portfolio returned 18% with a Sharpe of 2.2 over 7 months. Why should I believe you're skilled?" Write a model answer (4–6 sentences) that is honest and still makes a strong impression.

## Solutions

**Solution 1.** After $k$ weeks the number of remaining people is $12800 / 2^k$. Setting this to 200: $2^k = 64$, so $k = 6$ weeks. Those 200 people have each seen 6 correct predictions in a row, produced by a process with no skill at all.

**Solution 2.** Expected t-statistic is $\text{SR}\sqrt{T}$. Setting it to 2 gives $T = (2/\text{SR})^2$ years. For $\text{SR} = 1.5$: $T = (2/1.5)^2 \approx 1.78$ years $\approx 21.3$ months. For $\text{SR} = 0.7$: $T = (2/0.7)^2 \approx 8.16$ years $\approx 98$ months. Even genuinely skilled but moderate strategies take many years to prove.

**Solution 3.** Each strategy has probability 0.0228 of exceeding 2 by luck. The probability none does is $(1 - 0.0228)^{20} \approx 0.631$, so the probability at least one does is about $1 - 0.631 = 0.369$, or roughly 37%. Showing only "the one that worked" hides this — which is why you must report how many strategies you tried (see Overfitting and Multiple Testing in Backtesting & Strategy Evaluation).

**Solution 4.** Realistic cost per day: $3 \times (2 + 0.5) = 7.5$ bp. Net daily profit: $5 - 7.5 = -2.5$ bp. The strategy that looks profitable on paper loses money live. High-turnover strategies are exactly the ones where paper fills mislead most.

**Solution 5.** Least to most: (c), (a), (b), (d). (c) is a pure claim with no evidence. (a) shows one real account but could be selected from several, gives no risk information, and one good year is mostly noise. (b) is timestamped, complete and reproducible, so the reader can see what was tested and how many things were tried. (d) is scored by a third party on data you couldn't see, against many competitors — though a single finish still has luck in it, so it's strongest when combined with a write-up like (b). (Arguing that (b) beats (d) is reasonable if the competition was short or noisy; what matters is the reasoning.)

**Solution 6.** Model answer: "Honestly, seven months doesn't prove skill. With a Sharpe estimate that noisy, the standard error is about $1/\sqrt{0.58} \approx 1.3$, so the t-statistic is roughly 1.7, and it's paper trading, so fills were optimistic and there's no real-money pressure. What I'd point to instead is the process: I wrote down the hypothesis and rules before starting, logged every trade with a timestamp, and re-ran the numbers with realistic costs, which cut the Sharpe to about 1.4. I also tried two other variants that didn't work, and I can show you those too. I'm treating the result as a reason to keep testing, not as proof." This answer shows statistical literacy, honesty about limitations, and a professional process — which is what the interviewer is actually testing.

---
title: "How Quant Interviews Work"
order: 1
est_minutes: 30
---

## Theory

Quant interviews look strange from the outside. A firm that trades billions asks you to multiply two-digit numbers in your head, flip imaginary coins and guess how many piano tuners live in Paris. None of this is random. Every question type maps to a skill the job uses every day. This lesson explains who hires, what the rounds look like, and what each round is really measuring, so the other eleven lessons in this module land in context.

### Step 1: The three kinds of employer

"Quant" covers three quite different businesses. Knowing which one you are talking to tells you what they will test.

- **Proprietary trading firms and market makers.** They trade their own capital and make money by quoting prices and managing risk, often at high speed. Well-known names include Jane Street, Optiver, Susquehanna (SIG), IMC, Citadel Securities, Hudson River Trading and Jump Trading. These firms hire **traders**, **researchers** and **developers**. Their interviews lean heavily on mental math, probability, expected value and live trading games, because a trader must price uncertain things quickly and correctly.
- **Quantitative hedge funds and asset managers.** They run systematic strategies over days to months: think Two Sigma, D. E. Shaw, Renaissance Technologies, or the quant arms of multi-strategy funds. They mostly hire **quant researchers** and **quant developers**. Interviews lean towards statistics, regression, machine learning, coding and research judgment (the ideas in Stage 4's Backtesting & Strategy Evaluation module come up constantly).
- **Banks.** Investment banks hire **quants** or **strats** who build pricing models for derivatives, risk systems and trading tools. Interviews lean towards stochastic calculus, derivatives pricing and programming, closer to the material in Stage 2 and Stage 3.

The boundaries blur, but the rule of thumb holds: the shorter the holding period, the more the interview tests speed and probability; the longer the holding period, the more it tests statistics and research judgment.

### Step 2: The three kinds of role

Inside those firms, roles differ in what they reward:

- A **trader** decides what to buy and sell and at what price, often under time pressure. Tested on: mental math, probability, expected value, betting and market making games, composure.
- A **quant researcher (QR)** finds and validates predictive signals and builds models. Tested on: probability, statistics, regression, coding, and the ability to talk through a research project honestly.
- A **quant developer (QD)** or **software engineer** builds the trading systems. Tested on: data structures, algorithms, complexity, systems design, and usually some probability.

As an undergraduate you will most often apply to trader and researcher internships. The good news is that the core toolkit (probability, expected value, clear thinking out loud) is shared by all of them.

### Step 3: The typical sequence of rounds

Processes vary by firm and year, but most follow a funnel like this:

1. **Application and CV screen.** Grades, competitions, projects, prior internships. A project you can explain end to end beats a long list of buzzwords.
2. **Online assessment (OA).** Often a timed arithmetic test (many questions in a few minutes), a numerical sequences test, a probability quiz or a coding test on a platform. Some firms use short games. This round is pure filtering: it is scored automatically.
3. **Phone or video screen.** 30 to 60 minutes with an employee. Expect probability puzzles, expected value questions, mental math and a few questions about your background.
4. **Final round or "superday".** Several back-to-back interviews, often in the office. Expect harder probability, a market making or betting game, a coding or research case (for QR/QD), and a behavioural conversation.
5. **Offer.** Often with a deadline, sometimes short. Lesson 12 covers how to handle offers and timing.

Each stage filters out most candidates. That compounds: if you pass the OA with probability 0.3, the phone screen with probability 0.4 and the final with probability 0.3, your chance of an offer from one firm is $0.3 \times 0.4 \times 0.3 = 0.036$, under 4%. This is why serious candidates apply to many firms and why improving any single stage matters so much.

### Step 4: What they are actually measuring

Interviewers are not checking whether you have memorised a puzzle book. They score a handful of underlying traits:

- **Numeracy under time pressure.** Can you compute accurately and fast enough to trade? (Lesson 2.)
- **Probabilistic reasoning.** Can you set up a problem correctly: define the sample space, condition on the right information, use symmetry and linearity? (Lessons 3 to 6.)
- **Decision-making under uncertainty.** Do you size bets by expected value and risk, and do you update when new information arrives? (Lessons 4 and 8.)
- **Structured thinking and communication.** Can the interviewer follow your reasoning? A correct answer with no visible reasoning scores worse than a nearly correct answer with a clear method and a quick self-correction.
- **Coachability.** When the interviewer drops a hint, do you pick it up, or do you defend your first idea?
- **Honesty about uncertainty.** "I'm not sure, but here's my estimate and how I'd check it" beats bluffing every time. Trading firms are allergic to people who hide mistakes.

### Step 5: Thinking out loud, the single most important habit

In almost every live round, the interviewer wants to hear your process. A simple script works:

1. **Restate the question** in your own words and confirm any ambiguity ("Are the dice fair? Is the draw with replacement?").
2. **Give a quick sanity estimate** before solving ("It should be a bit below one half, since...").
3. **Choose a method out loud** ("I'll condition on the first roll", "I'll use linearity of expectation").
4. **Compute step by step**, saying intermediate numbers.
5. **Check the answer** against the estimate, an extreme case, or a symmetry argument.

The check in point 5 is where strong candidates separate themselves. Catching your own error before the interviewer does is a positive signal, not a negative one.

### Step 6: How to prepare, and in what order

The rest of this module follows the order in which skills compound:

- Lessons 2 to 7 build the core: mental math, conditioning and symmetry, expected value, Markov chains and recursion, counting, and brainteasers.
- Lesson 8 turns that core into trading: making markets and betting.
- Lessons 9 to 11 cover role-specific depth: statistics, coding, and finance and options.
- Lesson 12 covers behavioural questions and overall strategy.

A sensible routine is daily: 10 minutes of timed arithmetic, a few probability problems solved out loud (record yourself or practise with a friend), and one mock interview per week once you are comfortable. The Daily Practice Bank module in this stage feeds exactly that routine.

## Examples

### Example 1: Reading a job posting

A posting says: "Quantitative Trader Intern. Strong mental arithmetic, probability and game theory. No finance knowledge required."

**Model thought process.** "Trader" plus "no finance knowledge required" tells you this is almost certainly a prop firm or market maker. Expect a timed arithmetic OA, a probability-heavy phone screen, and a market making or betting game in the final round. Do not spend your preparation time on stochastic calculus. Spend it on Lessons 2, 3, 4 and 8.

### Example 2: Answering a question you cannot fully solve

Interviewer: "You roll a die until the running total exceeds 20. What's the expected final total?"

**Model thought process, said out loud.** "I don't know the exact answer offhand, so let me bound it. The total just before the last roll is somewhere from 15 to 20, and the last roll adds 1 to 6. So the final total lies between 21 and 26. Overshoot tends to be small, so my first guess is around 22 or 23. To get it exactly I'd set up a recursion on the running total, working backwards from 20." Then start the recursion (Lesson 5 shows how).

This scores well even if you run out of time, because the interviewer sees a correct bound, a sensible estimate and a correct method. (For reference, the exact answer is about 22.7.)

### Example 3: Why the funnel matters

You plan to apply to 15 firms, each with the per-firm offer probability of 0.036 from Step 3, and assume outcomes are independent.

$P(\text{no offers}) = (1 - 0.036)^{15} = 0.964^{15} \approx 0.577$, so $P(\text{at least one offer}) \approx 0.423$.

A 4% chance per firm becomes a 42% chance overall. Now suppose deliberate practice raises your phone-screen pass rate from 0.4 to 0.6. The per-firm probability becomes $0.3 \times 0.6 \times 0.3 = 0.054$ and $P(\text{at least one}) = 1 - 0.946^{15} \approx 0.565$. Improving one stage is worth more than 14 percentage points overall. The lesson: practice is high-leverage, and so is the number of applications.

## Problems

**Problem 1.** Using the per-firm offer probability $0.036$ from the lesson and assuming independence across firms, how many firms must you apply to for at least a 70% chance of one or more offers?

**Problem 2.** An online assessment has multiple-choice questions with 5 options each, scoring +1 for a correct answer and -1 for a wrong answer, 0 for blank. (a) What is the expected score from a pure guess? (b) If you can eliminate some options, how many must you eliminate before guessing among the rest has non-negative expected value?

**Problem 3.** An arithmetic test scores +1 per correct answer and -1 per wrong answer. Strategy A answers 50 questions at 96% accuracy; Strategy B answers 70 questions at 85% accuracy. (a) Which scores higher on average? (b) Repeat if a wrong answer costs -2.

**Problem 4.** Classify each question by the lesson category it belongs to and by the type of firm most likely to ask it: (i) "What's 37 times 43?"; (ii) "Regress $y$ on $x$ and $x$ on $y$; how do the slopes relate?"; (iii) "Make me a market on the number of countries in Africa"; (iv) "Implement a function that returns the maximum drawdown of a price series"; (v) "Why would a call option's value rise when volatility rises?"

**Problem 5.** Mid-interview you realise the answer you gave two minutes ago was wrong. Write out, in two or three sentences, what you say next, and explain why this is the right move.

## Solutions

**Solution 1.** We need $1 - 0.964^n \ge 0.7$, that is $0.964^n \le 0.3$. Taking logs: $n \ge \ln(0.3) / \ln(0.964) = (-1.204) / (-0.0367) \approx 32.8$. So 33 firms. In practice the lever is not only the count: raising your per-stage pass rates (Example 3) reduces the number needed sharply.

**Solution 2.** (a) A pure guess is right with probability $1/5$: $E = \frac{1}{5}(1) + \frac{4}{5}(-1) = -\frac{3}{5} = -0.6$. Leave it blank. (b) With $k$ options remaining, $E = \frac{1}{k} - \frac{k-1}{k} = \frac{2-k}{k}$. This is non-negative only when $k \le 2$, so you must eliminate at least 3 of the 5 options. At exactly 2 remaining, $E = 0$: guessing is break-even.

**Solution 3.** (a) A: $50 \times 0.96 = 48$ correct, 2 wrong, score $48 - 2 = 46$. B: $70 \times 0.85 = 59.5$ correct, $10.5$ wrong, score $59.5 - 10.5 = 49$. B wins. (b) With -2 per wrong answer: A scores $48 - 4 = 44$; B scores $59.5 - 21 = 38.5$. Now A wins. The general lesson: read the scoring rule before the test, because it decides whether speed or accuracy matters more.

**Solution 4.** (i) Mental math (Lesson 2); every firm, most heavily prop trading and market makers, often in the OA. (ii) Statistics and regression (Lesson 9); quant hedge funds and researcher roles. (iii) Market making (Lesson 8); prop trading firms, trader roles. (iv) Coding (Lesson 10); developer and researcher roles everywhere, especially hedge funds and HFT firms. (v) Finance and options (Lesson 11); banks and options market makers.

**Solution 5.** Something like: "Actually, I want to go back to the previous question. I conditioned on the wrong event; the answer should be 1/3, not 1/2, because... ." It is the right move because interviewers score your reasoning and your honesty. Correcting yourself shows you check your work, which is exactly what a firm wants from someone who will manage risk. Silently hoping they didn't notice is worse: they almost always did.

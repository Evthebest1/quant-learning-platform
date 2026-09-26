---
title: "Networking, Applications and Landing the First Role"
order: 5
est_minutes: 30
---

## Theory

The first four lessons built the evidence. This one is about getting it in front of the right people and converting it into an offer. Quant recruiting is competitive, but it's also unusually systematic: roles are well defined, the process follows a predictable sequence, and small improvements at each stage multiply. Treat it like any other quantitative problem.

### Step 1: Know the roles you're applying for

Firms use different names, but most entry-level quant jobs fall into four groups:

- **Quant trader**: makes trading decisions in real time, often market making or arbitrage; heavily tested on mental math, probability and betting decisions.
- **Quant researcher**: finds and tests trading signals and models; tested on statistics, probability, coding and research judgment.
- **Quant developer**: builds the trading systems, data pipelines and research tools; tested mostly on software engineering.
- **Strats / risk / desk quant** (common at banks): builds pricing and risk models supporting a trading desk.

Pick one or two targets. Your projects (Lesson 2), your CV and your interview preparation should all point the same way.

### Step 2: Understand the pipeline and its timing

For students, the main entry route is an **internship** that converts into a full-time offer. The typical sequence is: online application → CV screen → online test (math, probability, coding, or mental arithmetic under time pressure) → one or more phone or video interviews → a final round (often a full day) → offer.

Timing matters more than most students expect. Large firms often open internship applications many months before the internship itself — frequently the summer or autumn of the previous year — and fill places on a rolling basis. Check each target firm's careers page early and apply as soon as applications open. Many firms also run short insight or "discovery" programs for first- and second-year students, which are a good first step.

### Step 3: Think of it as a funnel

Each stage lets through only a fraction of candidates. If your pass rates are $p_1, p_2, \dots, p_k$ for the $k$ stages, the chance one application becomes an offer is their product:

$$p_{\text{offer}} = p_1 \times p_2 \times \cdots \times p_k.$$

With 60 applications and pass rates of 30% (CV), 50% (online test), 40% (first interview) and 30% (final), each application converts with probability $0.3 \times 0.5 \times 0.4 \times 0.3 = 0.018$, and the expected number of offers is $60 \times 0.018 = 1.08$.

Two lessons follow. First, **volume matters**: with low per-application odds you need many applications. Second, **improvements multiply**: raising your online-test pass rate from 50% to 75% raises the expected number of offers by 50%, as much as applying to 30 more firms. Practising tests and interviews (see Quant Interview Mastery and the drills in Daily Practice Bank) is usually the highest-return activity.

![Application funnel: 60 applications, 18 pass CV screen, 9 pass test, 3.6 pass first interview, about 1 offer](/diagrams/stage-7/building-your-track-record/05-application-funnel.svg)

### Step 4: A one-page CV built on evidence

Your CV is screened in well under a minute. Rules:

- **One page.** Education, projects, experience, skills, a short line of interests.
- **Numbers in every bullet where possible.** "Built a backtester in Python" is weak; "Built an event-driven backtester in Python (2,000 lines, 40 unit tests) and used it to show a published reversal effect disappears after 3 bp costs" is strong.
- **Link your evidence**: GitHub, a personal site or blog with your research write-ups (Lessons 2–3), competition results with the number of participants.
- **Relevant signals first**: math-heavy courses, grades if strong, competitions, programming languages you really know.

### Step 5: Networking that actually works

**Networking** simply means building real relationships with people in the industry. Referrals and warm introductions can move an application past the CV screen, and conversations teach you what firms actually do. What works:

- **Start where you have a connection**: alumni of your school, speakers at events you attended, people who wrote something you read.
- **Ask for advice, not jobs.** "Could I ask you three questions about how you prepared for quant research interviews?" gets far more replies than "Can you refer me?"
- **Keep it short and specific.** A cold message should be five sentences at most: who you are, why them specifically, one concrete piece of your work, a small clear request, thanks.
- **Show your work.** A link to a good research post gives them a reason to reply and something to talk about.
- **Follow up and give back.** Thank people, tell them how their advice helped, share things they'd find useful. Relationships compound over years.

Also go where people are: university finance and trading societies, firm events on campus, competition award sessions, conferences with student tickets.

### Step 6: Interviews and offers

Interviews test the same things this platform teaches: probability, mental math, statistics, coding and market intuition — and how you think out loud. Two habits make a big difference: always **state your reasoning** as you go, and when you're unsure, **give a structured estimate** instead of freezing. For preparation, work through Quant Interview Mastery and keep a daily routine from Daily Practice Bank.

When an offer comes, think beyond the salary. For a first role, the best predictors of long-term success are **how much you'll learn, who you'll learn from, and how quickly you'll be given real responsibility**. A first job is also a strong track-record entry in itself — the start of the evidence you'll need for everything that follows.

## Examples

### Example 1: Rewriting a cold message

**Weak:** "Hi, I'm a student interested in quant finance. Do you have any openings? I'd love to connect."

**Strong:** "Hi Claire — I'm a first-year Business, Data and AI student and read your talk summary on volatility forecasting at [event]. I recently replicated a HAR volatility model on European index data and found it still beats a GARCH baseline out-of-sample (write-up: [link]). Would you have 15 minutes in the next few weeks for three questions about how you moved into quant research? Thank you either way."

The strong version is specific, shows real work, makes a small request and is easy to say yes to.

### Example 2: Funnel improvement

Using Step 3's funnel, compare two plans for the next month: (a) apply to 30 more firms at the same pass rates, or (b) practise online tests daily and raise that stage's pass rate from 50% to 75%. Plan (a): $90 \times 0.018 = 1.62$ expected offers. Plan (b): per-application rate $0.3 \times 0.75 \times 0.4 \times 0.3 = 0.027$, and $60 \times 0.027 = 1.62$ expected offers. Equal — and plan (b)'s improvement also carries forward to every future application.

### Example 3: Upgrading a CV bullet

**Before:** "Participated in a data science competition."
**After:** "Finished top 5% (112th of about 2,400 teams) in a Kaggle volatility-forecasting competition; model and write-up on GitHub."

## Problems

**Problem 1.** Suppose each application independently leads to an offer with probability 3%. With 40 applications, what is the probability of at least one offer?

**Problem 2.** With the same 3% rate, how many applications are needed for at least a 90% chance of at least one offer?

**Problem 3.** Your funnel has pass rates 25% (CV), 60% (online test), 40% (interviews), 35% (final). Compute the per-application offer probability. Which single improvement gives more expected offers: raising the CV pass rate to 35%, or raising the final-round rate to 50%?

**Problem 4.** Rewrite this CV bullet to be strong: "Worked on a trading project using Python and machine learning."

**Problem 5.** Critique this cold message and list three concrete improvements: "Dear Sir/Madam, I am very passionate about finance and would love to work at your prestigious firm. Please find my CV attached. I look forward to hearing from you about opportunities."

**Problem 6.** A first-year student has two summer options: (a) a research assistant role with a professor doing empirical asset pricing, with a published working paper likely; (b) a generic sales internship at a bank with no quantitative content. They want a quant researcher internship the following year. Which do you recommend and why? What should they do during the summer to maximize the value of that choice?

## Solutions

**Solution 1.** $P(\text{no offers}) = 0.97^{40} \approx 0.296$, so $P(\text{at least one}) \approx 1 - 0.296 = 0.704$, about 70%.

**Solution 2.** Need $1 - 0.97^n \ge 0.9$, i.e. $0.97^n \le 0.1$, so $n \ge \ln(0.1)/\ln(0.97) \approx 75.6$. At least 76 applications.

**Solution 3.** Per-application rate: $0.25 \times 0.6 \times 0.4 \times 0.35 = 0.021$. Raising CV to 35%: $0.35 \times 0.6 \times 0.4 \times 0.35 = 0.0294$ (a 40% increase, since $0.35/0.25 = 1.4$). Raising the final to 50%: $0.25 \times 0.6 \times 0.4 \times 0.5 = 0.030$ (a 43% increase, since $0.5/0.35 \approx 1.43$). The final-round improvement is very slightly better. Because the rate is a product, what matters is each stage's *proportional* improvement, not which stage it is.

**Solution 4.** Model rewrite: "Built a Python pipeline predicting next-day returns for 100 US stocks with gradient boosting; tested out-of-sample 2020–2024 against a naive baseline and showed the edge (0.4 Sharpe) vanishes after 2 bp costs — code and write-up on GitHub." Key features: specific scope, a method, an honest quantified result, and a link to verify. (Use your real numbers.)

**Solution 5.** Problems: generic greeting (no name), vague passion claims with no evidence, no specific reason for choosing this firm or person, a request that's hard to act on ("opportunities"), and an unsolicited attachment instead of a link. Improvements: (1) address a specific person, found through alumni or an event, and say why them; (2) include one concrete piece of work with a link; (3) make a small, specific request — for example 15 minutes for three questions — rather than asking for a job. Keep it to about five sentences.

**Solution 6.** Recommend (a). It produces exactly the evidence a quant research interviewer values: real empirical research, data handling, statistics, and possibly a public working paper — a strong rung on the credibility ladder. (b) is a recognizable brand but gives no quantitative signal for this target. During the summer they should: ask for a clearly defined piece of the project they own; write clean, reproducible code; keep notes of methods and results they can discuss in interviews; ask the professor for a reference letter; and write a short public summary of what they learned (if the professor agrees), which doubles as a portfolio project. They should also start applying for the following year's internships as soon as those open, often during that same summer or autumn.

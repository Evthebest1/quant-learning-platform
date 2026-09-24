---
title: "Behavioural, Fit and Interview Strategy"
order: 12
est_minutes: 30
---

## Theory

Candidates who reach the final round are all good at probability. What separates them is often the part they prepared least: the behavioural conversation, the questions they ask, and how they managed the whole process. Firms that trade their own capital care intensely about judgment, honesty and how you behave when you're wrong, because those traits decide how you'll handle real risk. This lesson covers the behavioural interview and the strategy around the whole process, from applications to offers.

### Step 1: What "fit" really means at a trading firm

**Fit** is not about being charming. At quant firms it usually means four things:

- **Intellectual honesty**: you say "I don't know" when you don't, and you correct your own mistakes quickly.
- **Genuine curiosity**: you've done things, on your own initiative, because a problem interested you.
- **Collaboration**: trading and research are team sports; people who hoard information or blame others are expensive.
- **Composure under pressure**: you keep thinking clearly when you're losing a market making game (Lesson 8) or stuck on a puzzle.

Every behavioural question is a probe for one of these. When you prepare an answer, ask which trait it demonstrates.

### Step 2: The questions you'll almost certainly get

Prepare for these by name:

1. "Tell me about yourself." (A 60 to 90 second story, not a CV readout.)
2. "Why trading / research? Why this firm?"
3. "Walk me through a project on your CV." (Expect deep follow-ups.)
4. "Tell me about a time you failed or made a mistake."
5. "Tell me about a time you disagreed with someone on a team."
6. "Tell me about a risk you took. How did it turn out?"
7. "What do you do outside of your studies?" (Games, sports, competitions and side projects all count; poker, chess and competitive sport are common talking points because they involve decisions under uncertainty.)

### Step 3: Structure answers with STAR

**STAR** stands for **Situation, Task, Action, Result**:

- **Situation**: one or two sentences of context.
- **Task**: what you had to achieve.
- **Action**: what **you** did, in specific steps. This is the longest part.
- **Result**: what happened, with a number if possible, plus what you learned.

Number first. A good STAR answer takes 90 seconds to 2 minutes. Roughly 15 seconds of situation and task, 60 seconds of action, 20 seconds of result and lesson. If you're still describing the situation after 45 seconds, you're losing the interviewer.

Two rules make STAR answers credible. Say "I", not "we", for the actions (the interviewer is hiring you, not your team). And for failure questions, pick a real failure with a real cost, then show what you changed afterwards. "I work too hard" is an instant negative.

### Step 4: Build a story bank

You can't script every question, but you can prepare 5 or 6 stories that each cover several questions. For each story, write a few bullet points (not a script) covering STAR, then list which questions it can answer.

For example, a student project building a trading backtest could answer "walk me through a project", "a mistake" (you found lookahead bias in your own results, see Stage 4's Lookahead and Survivorship Bias) and "a time you changed your mind". A startup or club you ran could answer "a risk you took", "a disagreement" and "leadership".

### Step 5: Know your CV to the bottom

Anything on your CV is fair game, and interviewers dig until they reach the edge of your knowledge. If you list "machine learning", expect "explain how a random forest reduces variance". If you list a project, expect "why that model and not a simpler one?" and "how did you know it wasn't overfit?". Rule: don't put anything on the CV you can't discuss for five minutes. If you only touched a topic briefly, say so accurately when asked.

### Step 6: Questions to ask the interviewer

At the end you'll hear "Do you have any questions for me?". Good questions show curiosity and help you decide whether you want the job. Ask about things only an insider can answer:

- "What does a trader's (or researcher's) day look like in the first six months?"
- "How is feedback given to interns, and how are they evaluated?"
- "What's something that surprised you when you joined?"
- "How do traders and researchers work together here?"

Avoid questions answered on the firm's website, and leave salary for later conversations with recruiters.

### Step 7: Strategy for the whole process

Treat the process like a portfolio (Lesson 1's funnel):

- **Apply broadly and early.** Many firms fill internship classes on a rolling basis, so early applications have more slots available.
- **Sequence your interviews.** If possible, do a couple of lower-priority firms first as practice before your top choices.
- **Practise out loud.** Mock interviews with friends, recorded self-practice, and daily timed arithmetic. Written practice alone doesn't train the thinking-aloud skill.
- **Keep a log.** After each interview, write down the question types and where you struggled, then drill those. (Don't share specific questions publicly; many firms ask candidates to keep them confidential, and honesty is the trait being assessed.)
- **Look after the basics.** Sleep before superdays, test your video setup, and have water and paper ready.

### Step 8: Offers, deadlines and decisions

Offers often come with deadlines. Sometimes other processes are still running. Three principles:

- **Ask politely for more time** if you need it; firms often allow some extension, and asking is normal.
- **Tell other firms** you have an offer with a deadline; they may accelerate your process.
- **Decide with expected value, then judgment.** Put rough values on the outcomes, compute the expected value of waiting versus accepting, then check the answer against what you'd actually be happy with.

Never accept an offer and then renege on it lightly. The industry is small, and reneging damages relationships between your university and the firm, and your own reputation.

## Examples

### Example 1: "Why trading?"

**Weak answer.** "I've always been passionate about finance and I love working in a fast-paced environment."

**Model answer.** "Two things pulled me in. First, I've played competitive tennis for years, and what I liked most wasn't the physical side but the constant decisions under uncertainty: where to serve against this opponent, when to take risk on a second serve. Second, when I started learning probability I built a small simulation of a dice betting game and was surprised how much sizing mattered compared with picking the right side. Trading combines both: quick decisions under uncertainty with a tight feedback loop. Your firm in particular appeals because traders here also write their own models, and I want to grow on both sides."

Why it works: it's specific, it points to things the candidate actually did, and it connects them to what the job involves. It shows curiosity and self-knowledge, not enthusiasm adjectives.

### Example 2: A failure answer with STAR

"**Situation**: in a university data project, my team built a model predicting daily stock moves that showed a 58% hit rate. **Task**: I was responsible for the backtest. **Action**: before we presented, I re-checked the data pipeline and found that I'd used closing prices to compute a feature that was supposed to be known before the open: lookahead bias. I told the team immediately, fixed the timestamps, and reran everything. **Result**: the hit rate fell to about 50%, basically nothing. It was embarrassing, but we presented the corrected result and explained the bug. Since then I write a check for timestamp alignment before I look at any performance number."

Why it works: a real mistake, owned in the first person, with a concrete fix and a lasting change in process. That's exactly the trait trading firms want.

### Example 3: Using expected value on an offer

You have an offer from Firm A with a 3-day deadline. Firm B, your top choice, has a final round next week, and you estimate a 30% chance of an offer. Score the outcomes on a rough 0 to 10 scale: A is a 7, B is a 10, and ending up with nothing (searching again later) is a 3.

Accept A: value 7. Decline A and wait: $0.3 \times 10 + 0.7 \times 3 = 3 + 2.1 = 5.1$. Accept A, unless you can get an extension or B accelerates its process. Waiting would only be worth it if $10p + 3(1 - p) \ge 7$, that is $p \ge 4/7 \approx 0.57$. The numbers are subjective, but writing them down stops you from making a big decision on a feeling.

## Problems

**Problem 1.** Write a 60 to 90 second "Tell me about yourself" answer for a first-year business, data and AI student applying for a quant trading internship. Then list the three points you want the interviewer to remember.

**Problem 2.** Rewrite this answer using STAR, keeping it truthful: "We did a group project on predicting house prices. It went well, we got a good grade. I did a lot of the coding."

**Problem 3.** Write four questions to ask at the end of a quant researcher interview at a systematic hedge fund. For each, explain what you'd learn from the answer.

**Problem 4.** In Example 3, suppose Firm A agrees to extend the deadline by a week, so you can learn B's result before deciding. What's the value of the extension on the same scale? What does this tell you about asking for extensions?

**Problem 5.** An interviewer asks detailed questions about gradient boosting because your CV lists "machine learning (XGBoost)", but you only ran it once in a tutorial. What do you say?

**Problem 6.** Design a 10-week preparation plan for quant trading internship interviews, starting from this module, with a weekly structure and a way to measure progress.

## Solutions

**Solution 1.** A model answer: "I'm a first-year student in a Business, Data and AI programme in Paris. I got into quantitative thinking through competitive tennis, where I realised I enjoyed the decision-making under pressure as much as the sport. Since then I've been building that side deliberately: I've worked through probability, statistics and Python, and I've built small projects such as a backtest of a simple momentum strategy, where the most useful thing I learned was how easily a backtest fools you. I'm also a co-founder of a small consumer startup, which taught me to make decisions with incomplete information and to own mistakes quickly. I'm applying to trading because it combines fast quantitative decisions with a direct feedback loop, and I'd like to learn it at a firm that takes training seriously." Three points to remember: (1) genuine, self-driven quantitative interest; (2) honest about what projects taught him, including failure; (3) comfort with decisions under uncertainty. Adjust every detail to what is actually true for you.

**Solution 2.** "**Situation**: in a second-term data course, four of us had three weeks to predict house prices from a public dataset. **Task**: I owned the data cleaning and the modelling code. **Action**: I found that about 5% of rows had impossible values (zero-bedroom houses with large living areas), so I wrote rules to flag and remove them, then compared a linear model with a gradient-boosted model using cross-validation rather than one train/test split. **Result**: the boosted model cut the validation error by roughly a fifth, and we received one of the top grades. What I'd do differently: I'd have spent a day early on agreeing on the validation method as a team, because we lost time comparing numbers computed in different ways." Every number must be true for you; if you don't remember the exact figure, say "roughly".

**Solution 3.** (1) "How do you decide when a signal is ready to go into production?" Shows how rigorous their research process is (compare with Stage 4's Backtesting & Strategy Evaluation). (2) "How are research ideas shared across teams?" Tells you whether the culture is collaborative or siloed. (3) "What do successful first-year researchers do differently?" Gives you a concrete bar to aim for. (4) "What's the split between data engineering and modelling in a typical week?" Tells you what the job actually involves day to day.

**Solution 4.** With the extension you wait for B's result, then choose. With probability 0.3 you get B (worth 10); with probability 0.7 you don't, and you still accept A (worth 7). Value: $0.3 \times 10 + 0.7 \times 7 = 3 + 4.9 = 7.9$, compared with 7 for accepting immediately. The extension is worth $7.9 - 7 = 0.9$ points: it's an option to decide later with more information, and options have value (Lesson 4). Lesson: asking politely for an extension costs little and is often worth a lot.

**Solution 5.** Be honest and precise: "To be accurate, I've only used XGBoost once, in a tutorial, so my knowledge is basic. What I understand is that it builds trees sequentially, each one fitting the errors of the ones before, with regularisation to limit overfitting. I'd be happy to talk through a project where I went deeper, such as my backtest." Then fix the CV afterwards. Bluffing is the worst option: interviewers probe until they find the edge, and being caught overclaiming is often an immediate rejection at trading firms, where honesty about uncertainty is the core skill.

**Solution 6.** A sample plan. **Every day**: 10 minutes of timed arithmetic (track your score), 3 to 5 probability problems solved out loud. **Weeks 1 to 2**: Lessons 2 to 4, mental math and core probability and expected value. **Weeks 3 to 4**: Lessons 5 to 7, Markov chains, counting and brainteasers. **Weeks 5 to 6**: Lesson 8, market making games with a friend twice a week; Lesson 11 on options. **Week 7**: Lessons 9 and 10, statistics and coding (daily coding problem). **Week 8**: Lesson 12, write your story bank, rehearse "tell me about yourself". **Weeks 9 to 10**: two to three full mock interviews per week, reviewing a recording each time. Measure progress with three numbers: arithmetic test score, fraction of problems solved correctly within 5 minutes, and mock interview ratings from your practice partner. If a number plateaus, shift time towards that area.

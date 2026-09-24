---
title: "Building a Public Research Portfolio"
topic_tag: "career"
---

If you do not have a famous university, a relevant internship or a quant-adjacent degree on your CV yet, you need another way to prove you can do the work. A public research portfolio is that proof. Done well, it shows a firm exactly how you think, gives interviewers something concrete to ask about, and forces you to learn far more than passive study ever would. Done badly, it is a GitHub graveyard of half-finished notebooks that nobody reads. This article is about doing it well. The Stage 7 module on Building Your Track Record goes deeper on specific project ideas; here the focus is on principles.

## What a portfolio is for

Be clear about the audience. A portfolio is read by busy people, often for a few minutes, usually because your application or a conversation made them curious. They want to answer a few questions quickly:

- Can this person frame a sensible question?
- Do they handle data carefully?
- Do they know the ways a backtest can lie, and did they guard against them?
- Can they write clearly and draw honest conclusions?
- Is their code readable?

Notice what is not on the list: "Did they find a strategy that makes a lot of money?" Nobody expects a student to find a durable edge with public data, and a project that claims one is more likely to raise suspicion than admiration. A spectacular backtest usually signals a bug or overfitting. A modest result, carefully tested and honestly reported, signals competence.

## Quality over quantity

Three excellent projects beat fifteen mediocre ones. Each project should be finished, documented and defensible in an interview. A good structure for each write-up:

1. **Question.** One or two sentences. "Does short-term reversal in large-cap stocks survive realistic transaction costs?"
2. **Data.** Where it came from, what period, what cleaning you did, and known limitations such as survivorship bias.
3. **Method.** What you tested and why, in plain language first, then with detail.
4. **Results.** Tables and charts, with out-of-sample results clearly separated from in-sample ones.
5. **Robustness.** What happens with different parameters, periods, cost assumptions? Where does it break?
6. **Conclusion and limitations.** What you believe, how confident you are, and what you would test next.

The robustness and limitations sections are where you stand out. Most amateur projects skip them. Professionals read them first.

## Choosing projects that signal the right things

Aim for variety across your projects so they collectively show a range of skills. For example:

- **A replication.** Take a well-known published result and reproduce it with your own code and data, then extend it to a different period or market. This shows you can read research, implement it faithfully, and think critically about whether it still holds.
- **A tool.** Build something useful and reusable: a small event-driven backtester, an order-book simulator, an options pricer with Greeks, a clean data pipeline. This shows engineering ability.
- **An original question.** Pick something you are genuinely curious about and investigate it properly. The originality does not need to be groundbreaking; it just needs to be your own question, rigorously tested.

Match the mix to your target role. A future developer should lean toward tools; a future researcher toward replications and original questions; a future trader might include a project on market-making simulation or a careful analysis of execution costs.

## Writing is half the work

Many technically strong students undersell themselves because their write-ups are unreadable. Clear writing is a core skill in quant research: your conclusions have to persuade skeptical colleagues. Treat each write-up as a short research note:

- Lead with the conclusion, then support it.
- Define every term and variable once.
- Label axes and units on every chart.
- Separate what you found from what you speculate.
- Cut anything that does not serve the argument.

A reader should be able to understand your project from the write-up alone, without opening the code.

## Code that someone else can run

Your repository should let a reader reproduce your results. That means a short README explaining how to run it, pinned dependencies, a clear folder structure, and no hard-coded paths to your own laptop. Notebooks are fine for exploration, but move core logic into functions or modules, and keep the final notebook as a clean narrative. Add a few tests for the parts that must be correct, such as return calculations and the logic that prevents look-ahead bias.

## Make it findable, then use it

A portfolio nobody sees does not help you. Put the projects in one place, such as a simple personal site or a pinned section of your profile, with a one-paragraph summary of each. Link it from your CV and your professional profiles. When you contact people for advice or referrals, a specific project gives you something concrete to talk about: "I tried to replicate this effect and found it mostly disappears after costs; I would be curious how practitioners think about that" is a much stronger opener than a generic request.

Posting short summaries of your projects publicly can also build a modest reputation over time. Keep the tone modest and factual. Overclaiming results publicly is a quick way to lose credibility with exactly the people you want to impress.

## Avoid these mistakes

- **Look-ahead bias:** using information that would not have been available at the time of the trade.
- **Ignoring costs:** many short-horizon strategies look great before transaction costs and vanish after.
- **Overfitting:** testing hundreds of variations and reporting the best one as if it were the only one.
- **Unfinished work:** an abandoned project hurts more than no project.
- **Hype:** words like "guaranteed" or "insane returns" undermine everything else.

## Takeaways

- A portfolio proves you can do the work when your CV cannot yet.
- Readers care about framing, data care, robustness and honest conclusions, not headline returns.
- Build a few finished projects: a replication, a tool and an original question.
- Write each project as a clear research note; make the code reproducible.
- Put it somewhere visible and use specific projects to start conversations.

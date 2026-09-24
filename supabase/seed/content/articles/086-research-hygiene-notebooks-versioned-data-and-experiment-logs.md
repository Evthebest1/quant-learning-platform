---
title: "Research Hygiene: Notebooks, Versioned Data, and Experiment Logs"
topic_tag: "research"
---

Six months from now, someone will ask you why your strategy uses a 40-day lookback. If your honest answer is "I think it worked best in some notebook I can't find," you have a hygiene problem. Research hygiene is the unglamorous set of habits that make results reproducible, auditable, and honest. It does not make you smarter, but it stops you from fooling yourself, and it is often the difference between a result you can defend to a portfolio manager and one you cannot.

Three pillars carry most of the weight: how you use notebooks, how you version data, and how you log experiments.

## Pillar 1: Notebooks are for exploring, not for truth

Jupyter-style notebooks are wonderful for exploration. You load data, plot it, try something, see the result immediately. The Python for Quants module leans on them heavily for that reason.

They are also dangerous, because a notebook lets you run cells out of order. You define a variable in cell 12, change it in cell 4, rerun cell 9, and the output you are looking at now depends on a sequence of actions nobody recorded. It is common for a notebook to show a result that it cannot reproduce when run from top to bottom.

Habits that fix this:

- **Restart and run all before trusting any result.** If a number matters, it must survive a clean top-to-bottom run.
- **Move reusable logic into plain code files.** Functions that compute signals, returns, or costs belong in a module that notebooks import. Then there is one definition of "the signal," not five slightly different copies in five notebooks.
- **Keep notebooks short and dated.** One question per notebook, with a first cell that states the question and a last cell that states the answer.
- **Put everything in version control.** Git records what code produced what result. Commit before running anything you might want to reference later.

A simple rule of thumb: exploration can be messy, but anything you would put in a presentation must come from code that runs cleanly from scratch.

## Pillar 2: Data changes under your feet

Most people think of historical data as fixed. It is not. Vendors correct errors, fill gaps, restate fundamentals, change how they adjust prices for splits and dividends, and add or remove securities. Your own cleaning code also changes over time.

Here is a hypothetical but realistic story. In March you backtest a strategy and get a Sharpe of 1.3. In September you rerun the same code and get 0.9. Nothing in your code changed. After two days of hunting, you find the vendor revised its corporate-actions file, and 40 stocks now have different split adjustments. Which result is right? Without a saved copy of the March data, you cannot even investigate properly.

Habits that fix this:

- **Snapshot your inputs.** Save the exact dataset each important result used, or at least a fingerprint of it (a hash, which is a short code that changes if any byte of the file changes).
- **Never overwrite raw data.** Keep raw vendor files untouched, and build cleaned versions from them with code. If the cleaning is wrong, you can rebuild.
- **Record the data version with every result.** "Sharpe 1.3, data snapshot 2024-03-15, code commit a1b2c3" is reproducible. "Sharpe 1.3" is not.
- **Use point-in-time data where it matters.** Versioning your own copies is different from the data being point-in-time; there is a separate article on that distinction.

The Financial Data Engineering module goes deeper into pipelines and storage. The research habit is simply: treat data as something that has versions, just like code.

## Pillar 3: The experiment log

The experiment log is the most underrated tool in quant research. It is a simple record of every test you run, whether it worked or not. A spreadsheet is fine. Each row captures:

| Field | Example |
|---|---|
| Date | 2025-02-10 |
| Hypothesis | Earnings drift stronger in low-analyst stocks |
| Variant | SUE signal, 60-day horizon, bottom tercile analyst coverage |
| Code commit / data snapshot | a1b2c3 / 2025-02-01 |
| Result | IC 0.028, t = 2.4, net Sharpe 0.6 |
| Decision | Keep exploring / kill / promote |
| Notes | Weak in 2015–2017 subperiod |

Why is this so valuable?

**It counts your trials.** The deflated Sharpe ratio and every other multiple-testing correction needs to know how many things you tried. If your log has 40 rows for a line of research, you know your effective search was large. With 40 independent no-edge trials on 5 years of data, the expected best Sharpe from luck alone is about 0.97. Knowing that number keeps your reaction to a "1.0 Sharpe winner" appropriately calm.

**It records failures.** Failed experiments are information. Without a log, you will rerun the same dead idea a year later, or a teammate will. A log turns failures into a map of where not to dig.

**It stops the story from rewriting itself.** Memory is biased toward the path that led to success. The log shows that you actually tried eight lookbacks before settling on 40 days, which is exactly what a reviewer needs to know.

**It enables review.** A colleague reading your log can spot problems quickly: "You changed the universe between row 12 and row 13, and that is when the results improved."

## A minimal hygiene setup

You do not need heavy tools. A minimal setup for a student or a small team:

1. A git repository with a `signals/` folder of plain Python functions and a `notebooks/` folder of dated exploration notebooks.
2. A `data/raw/` folder that is never edited, and a script that builds `data/clean/` from it.
3. A spreadsheet experiment log with the columns above, one row per test.
4. A rule: nothing goes in a report unless it has a log row with a commit and a data version.

This takes maybe ten minutes a day to maintain. It saves days of confusion later, and it forces the most important honesty in research: remembering how many times you tried.

## Takeaways

- Notebooks are for exploring; any result that matters must survive a clean top-to-bottom run from version-controlled code.
- Historical data changes; snapshot inputs, never overwrite raw files, and record the data version with every result.
- An experiment log counts your trials, records failures, and prevents memory from rewriting the story.
- With 40 logged no-edge trials over 5 years, luck alone produces an expected best Sharpe near 1.0.
- A minimal setup (git, raw vs. clean data, a spreadsheet log) is enough to start.

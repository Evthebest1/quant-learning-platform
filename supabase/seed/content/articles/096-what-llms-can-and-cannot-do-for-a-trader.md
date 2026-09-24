---
title: "What LLMs Can and Cannot Do for a Trader"
topic_tag: "ai-ml"
---

Large language models have changed how many people work, and trading is no exception. It is tempting to jump from "this model can write an essay and pass exams" to "this model can tell me which stocks will go up." That leap is where people lose money. LLMs are powerful tools for a quant, but their strengths are in research, text, and code, not in forecasting prices from thin air. This article separates the realistic uses from the fantasies.

## What an LLM actually is

A large language model is trained to predict the next piece of text given the text before it, on an enormous corpus. Through that training it absorbs a great deal of knowledge about language, facts, reasoning patterns, and code. The "Attention and Transformers" lesson covers the architecture.

Three properties matter most for a trader:

- **It has a knowledge cutoff.** It knows what was in its training data, which ends at some date. It does not know today's prices unless you give them to it.
- **It generates plausible text, not verified truth.** It can state a wrong number or cite a nonexistent paper with total confidence. This is often called hallucination.
- **It was not trained to forecast returns.** Nothing in its objective rewards it for predicting next week's price moves. Any market opinion it gives is a synthesis of what people wrote, not a statistical forecast.

## Where LLMs genuinely help

**Research assistance.** An LLM is an excellent tutor and thinking partner. Ask it to explain the intuition behind purged cross-validation, walk through the derivation of an option Greek, or compare two risk models. It can summarize a long paper, suggest related ideas, and point out assumptions you missed. Treat its answers as a strong first draft that you verify against primary sources.

**Writing and debugging code.** This is arguably the biggest productivity gain. LLMs can write data-cleaning scripts, backtesting scaffolding, plotting code, and unit tests quickly. They are good at spotting bugs and explaining error messages. The danger is subtle errors that run without crashing: an off-by-one in a rolling window, a forward-looking join, a return computed on the wrong column. In trading code, a silent bug looks exactly like alpha. Always read and test what it produces, especially anything touching timestamps.

**Turning text into structured data.** Much valuable information is locked in unstructured text: earnings call transcripts, regulatory filings, news, central bank statements. LLMs can extract specific facts (guidance numbers, mentions of supply issues, changes in tone) and turn them into features a model can use. This is a large, real application, discussed in more detail in the article on NLP signals.

**Classifying and tagging at scale.** You can ask a model to label thousands of headlines by topic, or to flag which company a news item is really about. Work that used to require human annotators can be done cheaply, though you should still check a sample by hand.

**Checking your reasoning.** Describe a strategy and ask the model to find flaws: look-ahead bias, survivorship, unrealistic fills, missing costs. It will not catch everything, but it is a useful second pair of eyes.

## Where they fall short

**Direct price prediction.** Asking a chat model "will this stock go up next month?" gets you a well-written paragraph that reflects the average opinion in its training data. The market has already priced average opinion. There is no reason to expect an edge.

**Backtesting their own opinions.** This is a subtle trap. If you ask a model trained on data through some date to make "predictions" about events before that date, it may already know what happened. Its apparent foresight is memory. Any backtest of LLM-based signals must ensure the model could not have seen the future, which is hard to guarantee for a model trained on the internet. Researchers use models with known cutoffs and test only on later periods, or they use point-in-time models built for this purpose.

**Numerical precision.** LLMs can make arithmetic slips, especially with long calculations. Have them write code that computes the answer rather than computing it in text.

**Speed and cost at the margin.** For high-frequency decisions, running a large model on every tick is too slow and expensive. LLMs fit better in slower pipelines: overnight processing of filings, daily news summarization, research workflows.

**Accountability.** A model cannot explain why a trade lost money in a way you can audit. If an LLM is part of your signal, you need logging of inputs and outputs, version control of prompts, and a way to reproduce past decisions.

## A practical way to use them

Think of an LLM as three separate tools rather than one oracle:

1. **A tutor and editor** for learning and writing. Use it freely, verify key facts.
2. **A coding assistant** for building research infrastructure faster. Review everything, test with synthetic data where you know the right answer.
3. **A text-processing engine** inside a proper research pipeline. Its outputs become features that go through the same validation as any other signal: point-in-time data, purged cross-validation, cost-aware backtests, and live monitoring.

The third use is where edges might exist, and it is also where discipline matters most. An LLM-derived sentiment feature is still just a feature. It needs to beat simpler alternatives, survive out-of-sample testing, and not rely on the model knowing the future.

## Your advantage as a beginner

If you are learning quant trading now, fluency with these tools is a real advantage. You can build and test ideas faster than someone a few years ago could. But speed cuts both ways: you can also generate a hundred flawed backtests in an afternoon. The skills in the rest of this curriculum, validation, skepticism, and understanding the economics of a signal, are what turn that speed into something useful.

## Takeaways

- LLMs are strong at research help, coding, and extracting structure from text.
- They are not price forecasters; their market opinions reflect what is already priced.
- Backtests of LLM signals risk look-ahead bias because the model may have memorized the outcomes.
- Verify facts, test generated code, and have the model compute numbers via code.
- Treat LLM-derived features like any other signal: point-in-time, validated, cost-aware, and monitored.

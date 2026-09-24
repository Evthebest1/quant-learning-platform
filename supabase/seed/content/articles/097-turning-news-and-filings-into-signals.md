---
title: "Turning News and Filings into Signals"
topic_tag: "ai-ml"
---

Prices react to information, and a large share of that information arrives as text: news stories, company filings, earnings call transcripts, analyst reports, central bank statements. Natural language processing (NLP) is the set of techniques for turning that text into numbers a trading model can use. It is one of the areas where modern AI has genuinely expanded what a small team can do. It is also full of traps that make backtests look better than reality. This article covers how text signals are built, where the edge tends to come from, and what goes wrong. The "Text and NLP Signals" lesson goes deeper on the modelling.

## From words to numbers

There are roughly three generations of approaches, and all are still in use.

**Dictionary methods.** Count words from a list of positive and negative terms, then compute a score such as (positive − negative) divided by total words. These are simple, fast, and transparent. A key lesson from research is that general-purpose sentiment dictionaries work poorly on financial text: words like "liability," "tax," or "cost" are neutral in a filing but negative in everyday language. Finance-specific word lists perform much better.

**Statistical text models.** Represent a document as word counts or weighted counts (TF-IDF), then train a classifier to predict something useful, such as the next-day return or whether a filing is followed by a downgrade. This learns which words matter from data rather than assuming it.

**Embeddings and language models.** Modern transformer models turn text into dense vectors that capture meaning and context. "Revenue fell short of expectations" and "the company missed on sales" end up close together even though they share few words. These models can also be fine-tuned for specific tasks, or prompted directly to extract facts or classify tone.

Better representations help, but the choice of what to predict and how to align it in time matters just as much.

## Where the signal tends to come from

Not all text is equally useful. Some rough patterns:

- **Surprise, not level.** A glowing earnings release from a company that always writes glowing releases carries little information. What matters is the change: tone relative to the company's own past, or relative to what analysts expected.
- **Hard-to-process documents.** Short headlines are read by everyone within seconds. Long filings with dense risk-factor sections or subtle changes in wording are processed more slowly, which leaves more room for a systematic reader to add value.
- **Changes between documents.** Comparing this year's annual report to last year's and measuring how much the text changed has been studied as a signal. Companies that substantially rewrite sections, especially risk disclosures, can be signalling something.
- **Aggregation across many items.** A single article rarely moves a model. Averaging sentiment across hundreds of articles about a company, weighting by source quality and novelty, is more robust.
- **Uncertainty and specificity.** Vague language, hedging words, and a shift away from concrete numbers on a call can carry information about management confidence.

## Timestamps are everything

The most common way text signals fail is not the model; it is time.

Suppose a filing is dated March 31, but it was actually published after the market closed on April 2. If your backtest uses it on March 31, you are trading on information that did not exist yet. Similar problems arise with:

- **Time zones.** A news item stamped in one zone and prices stamped in another can shift a signal by hours, which is enough to capture the price reaction you are trying to predict.
- **Revised articles.** Stories are updated after publication. A dataset that stores only the final version shows you a more complete picture than traders saw at the time.
- **Vendor processing delays.** If a data provider takes 30 seconds to tag and score an article, your signal is available 30 seconds after the headline, not at the headline time.

For short-horizon text signals, most of the price reaction can happen within minutes. A backtest that is off by even a few minutes can turn a worthless signal into a spectacular one. Always use the time the information was actually available to you, and add a realistic delay on top.

## The look-ahead problem with language models

Large language models add a new version of this issue. A model trained on internet text through some date may have read articles about how events played out. If you ask it to score a 2019 news story, it might "know" what happened to the company afterward, and its scores can leak that knowledge. The result is a backtest that looks prescient and a live signal that is not.

Mitigations include testing only on periods after the model's training cutoff, using smaller models trained on carefully dated corpora, or using the language model only to extract factual content that does not require judgement about outcomes.

## Costs and capacity

Text signals often predict short-term moves, which means high turnover. A signal that predicts a 10 basis point drift over the next day is worthless if trading in and out costs 15 basis points. Before celebrating a strong correlation, run the backtest with realistic costs and a delay between signal time and trade time.

Also consider coverage. News-driven signals concentrate on large, widely covered companies, where competition is fiercest. Smaller companies have less text, which means both less signal and less competition.

## A simple pipeline

A reasonable first project might look like this:

1. Collect a set of documents with reliable publication timestamps.
2. Map each document to the companies it is about, carefully (many articles mention several firms).
3. Score each document with a finance-specific dictionary as a baseline, then with an embedding-based classifier.
4. Aggregate scores per company per day, using only documents available before your trading time.
5. Measure the relationship between the aggregated score and next-period returns, net of market and sector moves.
6. Check whether the more complex model beats the dictionary baseline out of sample. Often the improvement is smaller than expected.

## Takeaways

- Text signals range from simple word counts to transformer embeddings; finance-specific tools beat generic ones.
- Edges tend to come from surprise, changes between documents, and hard-to-read long text.
- Precise, point-in-time timestamps matter more than the choice of model.
- Language models may have memorized outcomes, so test only on periods after their training data.
- Short-horizon text signals must survive realistic delays and transaction costs.

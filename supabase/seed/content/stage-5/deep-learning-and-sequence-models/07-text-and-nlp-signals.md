---
title: "Text and NLP Signals: Embeddings, Sentiment and LLMs"
order: 7
est_minutes: 35
---

## Theory

A great deal of market-moving information arrives as words before it shows up in prices or accounting numbers: earnings press releases, regulatory filings, earnings-call transcripts, central-bank statements, news wires, analyst reports, social media. **Natural language processing (NLP)** is the toolkit for turning that text into numbers a model can use. It is also the area where deep learning has most clearly changed what quant desks can do, because language is exactly the kind of raw input that is hard to summarise by hand (Lesson 6, Step 3).

This lesson goes from the simplest method, counting words, to embeddings and large language models, and ends with how a text score becomes a tradable signal.

### Step 1: The job — text in, number out

Whatever the method, the pipeline is the same:

1. **Collect** documents with an exact timestamp and the company (or asset) they refer to.
2. **Score** each document: a sentiment number, a topic, a probability of "guidance raised", and so on.
3. **Aggregate** scores into one value per stock per decision time.
4. **Test** that value like any other signal: correlation with future returns, decay, costs.

Steps 3 and 4 are the same as for any signal (Statistical Arbitrage & Signals). What's new is Step 2, so that is where most of this lesson goes.

### Step 2: Bag of words and dictionaries

The simplest scoring method ignores word order completely. **Tokenise** the document (split it into words), then count how many words appear in a list of positive words and how many in a list of negative words. This is a **bag-of-words** representation: the document is treated as an unordered bag of word counts. A common score is

$$S = \frac{P - N}{P + N}$$

where $P$ and $N$ are the positive and negative counts. $S$ runs from $-1$ (all negative) to $+1$ (all positive). A headline with 3 positive words and 1 negative word scores $(3 - 1)/(3 + 1) = 0.5$.

The catch is the dictionary. General-purpose sentiment dictionaries were built for everyday English, where "liability", "tax", "cost" and "capital" sound negative. In a company filing they are neutral accounting vocabulary. Loughran and McDonald (2011) showed that most words flagged negative by a widely used general dictionary are not negative in a financial context, and built finance-specific word lists that became the standard for this approach. Lesson: **domain matters**. A model built on generic text misreads financial text.

Dictionaries are transparent, fast and free of training-data leakage, which is why they remain a baseline. Their weakness is that they ignore context: "not strong" counts as positive, and "beat" means one thing in "beat estimates" and another in "beaten-down shares".

### Step 3: Embeddings — words as vectors

An **embedding** represents each word as a vector of numbers (typically 100 to a few thousand of them), chosen so that words with similar meanings get similar vectors. Similarity is measured by **cosine similarity**:

$$\cos(a, b) = \frac{a \cdot b}{\|a\|\,\|b\|}$$

which is $+1$ for vectors pointing the same way, 0 for unrelated (perpendicular) ones and $-1$ for opposite ones. For $a = (1, 2, 2)$ and $b = (2, 1, 2)$: $a \cdot b = 8$, both lengths are 3, so the cosine is $8/9 = 0.889$.

Where the vectors come from: a model is trained to predict a word from the words around it (the idea behind word2vec, published by Google researchers in 2013). Words that appear in similar contexts, like "beat" and "exceeded", end up with similar vectors, with no human labelling at all. Embeddings are learned exactly like the weights in Lesson 2; they are just the first layer of a network.

To embed a whole document, the simplest method is to **average its word vectors**. Then any model from this module can sit on top. A logistic regression on the document embedding, which is just the single neuron of Lesson 1 with a sigmoid, is a perfectly good sentiment classifier once you have a few thousand labelled examples.

![Toy 2D word embeddings: beat and exceeded point the same way, missed the opposite way, with cosine similarities shown](/diagrams/stage-5/deep-learning-and-sequence-models/07-word-embeddings.svg)

### Step 4: Contextual embeddings from transformers

A plain word embedding gives "beat" the same vector in every sentence. A **transformer** (Lesson 5) fixes this: each word's output vector is built by attending to all the other words, so "beat" in "beat estimates" and in "beaten-down shares" get different vectors. Text is first split into **tokens** (words or pieces of words), each token gets an input embedding plus a positional encoding, and several transformer blocks mix them.

Two ways to use such a model:

- **Pretrain, then fine-tune.** A model like BERT (Google, 2018) is pretrained on huge amounts of general text by predicting masked-out words. You then add a small classification head and train on labelled financial examples. **FinBERT**, a BERT model adapted to financial text, is a well-known example. BERT-base has about 110 million parameters and produces 768-number vectors.
- **Frozen embeddings plus a small head.** Keep the pretrained model fixed, extract one 768-number vector per document, and fit only a logistic regression on top: $768 + 1 = 769$ parameters. With a few thousand labelled headlines this is often the safer choice, for the overfitting reasons of Lesson 2.

### Step 5: Large language models

A **large language model (LLM)** is a much bigger transformer (billions of parameters or more), trained to predict the next token on a very large amount of text, then tuned to follow instructions. Instead of training a classifier, you can simply **prompt** it: "Classify this headline's effect on the company's stock as positive, negative or neutral, and answer with one word." Uses on desks include classification with no labelled data, summarising long filings and call transcripts, and extracting structured fields (for example the new revenue guidance range from a press release) at scale.

The pitfalls are specific and serious:

- **Look-ahead bias baked into the model.** An LLM whose training data runs to, say, the end of 2023 has read news about what happened *after* your 2019 headline. When it scores that headline, it may "know" the stock later collapsed. A backtest over its own training period is contaminated in a way no timestamp check can catch. Evaluate on text published after the model's training cutoff, anonymise company names in historical tests, or use models trained only on data up to each point in time.
- **Non-determinism and version drift.** The same prompt can give different answers, and a hosted model can change under you. Fix settings, log every prompt and output, and pin model versions.
- **Hallucination.** An LLM can confidently invent a number that isn't in the document. Extracted figures must be checked against the source text.
- **Cost and latency.** Scoring millions of documents is expensive, and an LLM call takes far longer than a dictionary lookup, which matters when news moves prices within seconds.

### Step 6: From scores to a tradable signal

A document score becomes a signal only after careful plumbing:

1. **Timestamp alignment.** A signal for a trade at the close may only use text published before the order cutoff. A press release at 16:30 after a 16:00 close can only be traded the next day. News feeds stamp in UTC while exchanges run on local time (see Financial Data Engineering, Point-in-Time Data and Security Identifiers).
2. **Entity mapping.** Map each document to the right security identifiers, and only use documents mainly *about* that company, not ones that mention it in passing.
3. **Aggregation and novelty.** Average the scores of a stock's documents in the window. The same story syndicated by twenty outlets is one piece of news, not twenty, so desks down-weight repeats.
4. **Normalisation.** Some companies always sound upbeat. Compare each score with that stock's own history, or z-score it across stocks on each day (Statistical Arbitrage & Signals, Building and Normalizing Signals).
5. **Speed versus drift.** Much of the reaction to clear news happens within seconds to minutes, captured by the fastest firms. The part most desks can realistically trade is the slower drift afterwards, plus the information in long documents (filings, transcripts) that markets digest more gradually.

## Examples

![Headlines per stock by time of day: only those before the 15:45 cutoff enter today's signal, later ones roll to tomorrow](/diagrams/stage-5/deep-learning-and-sequence-models/07-news-timestamp-window.svg)

### Example 1: Why a finance-specific dictionary matters

We score three headlines with a toy "general English" dictionary and a toy finance dictionary. The word lists are tiny for illustration; real ones hold thousands of words.

```python
import re

general_neg = {"liability", "liabilities", "tax", "cost", "costs", "decline", "loss", "risk"}
general_pos = {"growth", "strong", "beat", "record"}
finance_neg = {"decline", "loss", "impairment", "weak", "missed", "lawsuit"}
finance_pos = {"growth", "strong", "beat", "record", "exceeded"}

headlines = [
    "Company beat estimates on record revenue and strong growth",
    "Tax costs rise as company refinances liabilities",
    "Impairment charge and weak demand drive quarterly loss",
]

def score(text, pos, neg):
    words = re.findall(r"[a-z]+", text.lower())
    p = sum(w in pos for w in words)
    n = sum(w in neg for w in words)
    return p, n, (p - n) / (p + n) if p + n else 0.0

for h in headlines:
    print(h)
    print("   general dictionary (pos, neg, score):", score(h, general_pos, general_neg))
    print("   finance dictionary (pos, neg, score):", score(h, finance_pos, finance_neg))
```

Output:

```
Company beat estimates on record revenue and strong growth
   general dictionary (pos, neg, score): (4, 0, 1.0)
   finance dictionary (pos, neg, score): (4, 0, 1.0)
Tax costs rise as company refinances liabilities
   general dictionary (pos, neg, score): (0, 3, -1.0)
   finance dictionary (pos, neg, score): (0, 0, 0.0)
Impairment charge and weak demand drive quarterly loss
   general dictionary (pos, neg, score): (0, 1, -1.0)
   finance dictionary (pos, neg, score): (0, 3, -1.0)
```

The first headline is easy for both. On the second, the general dictionary sees "tax", "costs" and "liabilities" and scores it maximally negative, while a routine refinancing is at worst neutral; the finance dictionary correctly finds nothing. On the third, both reach $-1$, but the general dictionary does so from one word, while the finance dictionary recognises "impairment" and "weak" as well. Across thousands of filings full of accounting vocabulary, the general dictionary's errors are systematic, not random: companies that simply discuss taxes and liabilities more would look permanently gloomy.

### Example 2: Embeddings, cosine similarity and a sentiment head

Toy 3-number embeddings stand in for real 768-number ones. The first coordinate loosely encodes "good vs bad outcome", the second "about revenue and guidance".

```python
import numpy as np

emb = {                                   # toy 3-dimensional word embeddings
    "beat":     np.array([ 0.9, 0.1, 0.2]),
    "exceeded": np.array([ 0.8, 0.2, 0.1]),
    "missed":   np.array([-0.8, 0.1, 0.2]),
    "revenue":  np.array([ 0.0, 0.9, 0.1]),
    "guidance": np.array([ 0.1, 0.7, 0.3]),
}

def cos(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))

for w in ("exceeded", "missed", "revenue"):
    print(f"cos(beat, {w:8s}) = {cos(emb['beat'], emb[w]):+.3f}")

def doc(text):                            # document embedding = average of word vectors
    return np.mean([emb[w] for w in text.split()], axis=0)

w, b = np.array([3.0, 0.0, 0.0]), 0.0     # a trained logistic "sentiment head"
for text in ("revenue beat guidance", "revenue missed guidance"):
    z = doc(text) @ w + b
    print(f"{text:25s} embedding {np.round(doc(text), 3)}  P(positive) = {1 / (1 + np.exp(-z)):.3f}")
```

Output:

```
cos(beat, exceeded) = +0.987
cos(beat, missed  ) = -0.870
cos(beat, revenue ) = +0.131
revenue beat guidance     embedding [0.333 0.567 0.2  ]  P(positive) = 0.731
revenue missed guidance   embedding [-0.233  0.567  0.2  ]  P(positive) = 0.332
```

"Beat" and "exceeded" are near-synonyms (cosine 0.987) even though they share no letters, which a dictionary could only know if someone listed both. "Missed" points the opposite way, and "revenue" is roughly unrelated. The two documents differ in one word, so their averaged embeddings differ only in the first coordinate, and the logistic head, which has learned to weight that coordinate, gives 73% versus 33% probability of positive. In a real system the head's weights are fitted on labelled examples, and the embeddings come from a transformer, so word order and negation are taken into account too.

### Example 3: Turning scores into a daily cross-sectional signal

A desk trades at the close and must compute its signal by 15:45 local time. Each stock's score for day $t$ is the average of all its headline scores published between 15:45 on day $t-1$ and 15:45 on day $t$.

- Stock A: +0.8 at 09:10 and +0.4 at 13:20. Average: $0.6$.
- Stock B: +0.1 at 11:05. Score $0.1$.
- Stock C: −0.2 at 08:30. Score $-0.2$. (A −0.9 headline at 16:10 falls into tomorrow's window.)
- Stock D: −0.5 at 14:55. Score $-0.5$.

The cross-sectional mean is $(0.6 + 0.1 - 0.2 - 0.5)/4 = 0$. The standard deviation is $\sqrt{(0.36 + 0.01 + 0.04 + 0.25)/4} = \sqrt{0.165} = 0.406$. The z-scores are $0.6/0.406 = 1.48$, $0.25$, $-0.49$ and $-1.23$. A long-short book would lean long A and short D. Notice what did *not* happen: Stock C's 16:10 headline, the strongest piece of news of the day, was not used. Including it would give a backtest that trades on news before it was published, the most common and most flattering bug in text-signal research.

## Problems

**Problem 1.** An earnings-call transcript contains 200 words, of which 2 are in the positive list and 5 in the negative list. Compute the score $S = (P - N)/(P + N)$ and the alternative score $(P - N)/\text{total words}$. Why might a desk prefer the second for comparing long and short documents?

**Problem 2.** Compute the cosine similarity between $a = (1, 2, 2)$ and $b = (2, 1, 2)$, and between $a$ and $c = (-2, -1, -2)$. Interpret both in terms of word meaning.

**Problem 3.** You have 4,000 hand-labelled headlines. Option A: fit a logistic regression on frozen 768-number document embeddings from a pretrained model. Option B: fine-tune every weight of a BERT-base model (about 110 million parameters). How many parameters does Option A fit? Which option would you try first, and how would you decide between them?

**Problem 4.** Your strategy trades at the next day's open. For each item, state the first price at which you could act, and whether using the same-day close-to-close return as the label for day $t$ is correct: (a) a press release at 07:00 before the 09:30 open on day $t$; (b) a news story at 12:15 on day $t$; (c) an 8-K filing at 17:30 on day $t$, after the close.

**Problem 5.** You prompt an LLM whose training data ends in December 2023 to score headlines from 2015 to 2024. The long-short strategy built on its scores has a Sharpe ratio of 2.8 for 2015–2023 and 0.4 for 2024. Give the most likely explanation and describe two ways to test the approach more honestly.

**Problem 6.** Consider the sentence "Margins were not as strong as analysts had hoped, although revenue did not decline." How does a bag-of-words dictionary score it (use $P$ = {strong}, $N$ = {decline})? What is the sentence actually saying, and why does a transformer have a chance of getting it right?

## Solutions

**Solution 1.** $S = (2 - 5)/(2 + 5) = -3/7 = -0.429$. The alternative: $(2 - 5)/200 = -0.015$. The first score only uses the 7 sentiment words, so one extra word swings it a lot, and a two-sentence snippet with one negative word scores $-1$, as extreme as a long, relentlessly negative call. Scaling by total length measures the *density* of sentiment language, so a long transcript with a few negative words isn't treated like a short, entirely negative one. Desks often use both, and compare each with the company's own history.

**Solution 2.** $a \cdot b = 2 + 2 + 4 = 8$, $\|a\| = \|b\| = 3$, so $\cos(a, b) = 8/9 = 0.889$: the two words are used in very similar contexts, close to synonyms. $c = -b$, so $a \cdot c = -8$ and $\cos(a, c) = -0.889$: $c$ points almost opposite to $a$. In a sentiment-bearing direction, that means words like "beat" versus "missed". (Real embeddings are messier: antonyms often share contexts and can be surprisingly similar, which is why a trained head is needed on top.)

**Solution 3.** Option A fits $768 + 1 = 769$ parameters. With 4,000 labelled examples that is a comfortable ratio. Option B adjusts about 110 million parameters from the same 4,000 examples; the pretrained starting point makes this workable, but it is easy to overfit and needs careful early stopping. Try A first as the baseline. Decide with a held-out set split *by time* (Lesson 6): if fine-tuning beats the frozen head clearly on later, unseen headlines, it earns its cost; otherwise keep the simpler model.

**Solution 4.** (a) The first price is the day-$t$ open. Close-to-close return for day $t$ (close $t-1$ to close $t$) is wrong: it includes the overnight jump from the news, which you could not capture. The right label runs from the day-$t$ open. (b) Trading at the open, the first chance is the day $t+1$ open, and the label should run from that open. Using day $t$'s close-to-close return credits you with the move right after 12:15 that you never traded. (c) The first price is the day-$t+1$ open. Day $t$'s return is entirely before the filing and must not be the label; the label runs from the day-$t+1$ open onwards. In every case, the label starts at the first price you could actually trade.

**Solution 5.** Look-ahead bias inside the model. For 2015–2023 the LLM had read the subsequent news: when it scored a headline, it may have known how the story ended (a later scandal, a takeover, a collapse), so its scores partly encode the future. 2024 is after its training cutoff, and the Sharpe drops to a far more ordinary 0.4, which is the only honest number in the backtest. Better tests: (1) evaluate only on text published after the training cutoff, and keep running it live going forward; (2) anonymise historical headlines (replace company names, tickers and identifiable details with placeholders) and check whether performance survives; (3) if available, use models trained only on data up to each backtest date. Also compare against a dictionary or small-model baseline (Lesson 6).

**Solution 6.** The dictionary finds "strong" ($P = 1$) and "decline" ($N = 1$), so $S = 0$: neutral. The actual message is mixed but different: margins disappointed (negative, because "not as strong" reverses "strong"), and revenue held up (mildly positive, because "did not decline" reverses "decline"). The dictionary scores each word in isolation and gets both halves backwards, landing on neutral by accident. A transformer builds each word's representation by attending to the others (Lesson 5), so "strong" can be read together with "not as ... as hoped" and "decline" together with "did not". It has a chance of getting the negations right and, if fine-tuned on financial text, of learning that margin misses usually matter more to investors than stable revenue.

---
title: "Point-in-Time Data: What Did You Know, and When?"
topic_tag: "research"
---

Every historical dataset answers a question, and most of them answer the wrong one. A typical database tells you what a number *is* according to everything known today. A backtest needs something different: what the number *looked like* to someone standing on a specific date in the past. Data built to answer that second question is called point-in-time data. It sounds like a technicality, but it is one of the main reasons some research teams find real edges while others find mirages.

This article explains what goes wrong without it, how point-in-time data is stored, and how to fake it reasonably well when you cannot get the real thing.

## Three ways today's data lies about yesterday

**Late publication.** A company's fiscal year ends on December 31, but the annual report comes out on, say, February 25. A standard fundamentals table stamps the earnings figure with December 31. If your backtest forms a portfolio on January 2 using that figure, it is trading on numbers that did not exist yet. Eight weeks of foresight about earnings is an enormous, fake advantage.

**Revisions and restatements.** Suppose a company first reports earnings per share of \$2.10. Six months later it restates to \$1.95 after an accounting correction. Most databases overwrite the old value, so history now shows \$1.95 from the start. But the market traded on \$2.10 for six months. A value signal computed from \$1.95 would have rated the stock as more expensive than any investor actually saw it, and if the restatement came with a price drop, your backtest gets to "avoid" a stock for a reason that was invisible at the time. Economic data is worse: first releases of figures like employment or output are routinely revised, sometimes by large amounts, and the revision is often correlated with what the market did next.

**Changing identities.** Tickers get reused, companies merge, index memberships change. If you ask "which stocks were in the large-cap index on this date?" and the database answers with today's membership list, you have survivorship bias baked in. If you join two datasets on ticker symbol and one of them has recycled a ticker, you may silently glue one company's prices to another company's fundamentals.

All three have the same structure: the value attached to a past date was not the value available on that date.

## How point-in-time data is stored

The fix is to record two dates for every value instead of one:

- **The as-of date** (or period date): what the number describes, for example the fiscal year ending December 31.
- **The knowledge date** (sometimes called the vintage or availability timestamp): when that version of the number became known.

A point-in-time table never overwrites. A restatement adds a new row:

| Company | Period | Knowledge date | EPS |
|---|---|---|---|
| ABC | FY ending Dec 31 | Feb 25 | 2.10 |
| ABC | FY ending Dec 31 | Aug 20 | 1.95 |

To ask "what did we know on June 1?", you filter to rows with a knowledge date on or before June 1 and take the latest one for each period. The answer is \$2.10. On September 1 the same query returns \$1.95. Your backtest runs this query for each simulated date, so every decision sees exactly the history that was visible then.

The same pattern works for index membership (a row per addition and removal with effective dates), for company identifiers (a permanent internal ID mapped to tickers over date ranges), and for anything else that changes.

## How big the distortion can be

Consider a simple value strategy: buy stocks with high earnings yield, $E/P$. Take a stock priced at \$50.

- With the first-reported EPS of \$2.10, the earnings yield is $2.10 / 50 = 4.2\%$.
- With the restated EPS of \$1.95, it is $1.95 / 50 = 3.9\%$.

A 0.3 percentage point difference sounds small, but ranking strategies live on small differences. If the cutoff for the top quintile sits at 4.0%, this stock is in the portfolio in reality and out of it in the backtest. Multiply that by every restatement in a universe of thousands of stocks, and note which way the error leans: restatements are disproportionately downward, and downward restatements tend to come with bad price performance. The contaminated backtest systematically avoids future losers. That is not noise; it is a bias in your favour, which is the worst kind.

Publication lags produce even bigger effects. Earnings surprises move prices around the announcement date. A backtest that knows the full-year figure on January 2 gets to position ahead of an announcement it could not have seen. A "fundamental momentum" signal tested this way can show a Sharpe ratio two or three times what it would really have achieved.

## Faking it when you cannot buy it

Clean point-in-time databases are expensive and a student usually will not have one. You can still get most of the protection with conservative rules:

1. **Lag everything by a safe margin.** Assume annual figures become available 90 days after period end and quarterly figures 45 days after, unless you have the real filing date. Being late by a few weeks costs you a little signal; being early invents signal.
2. **Use first releases for macro data** when a vintage archive exists, and treat any backtest on fully revised macro data as optimistic.
3. **Build the universe from historical membership**, not today's list, and keep the delisted names.
4. **Join on permanent identifiers**, not tickers, whenever the data allows it.
5. **Stamp your own data on arrival.** For anything you collect yourself, such as scraped prices, news, or alternative data, record the time *you* received it. That timestamp is the only one you can fully trust.

A useful habit is to write down, for each input to a signal, the answer to a single question: "At 4pm on the decision date, where exactly would this number have come from?" If you cannot answer precisely, you have a potential leak.

## A quick test for your own backtests

Add an extra delay to your fundamental inputs, say 30 more days, and rerun. A signal based on a real, slow-moving effect should barely change, because a month-old earnings yield is almost as informative as a fresh one. If performance drops sharply, your original result was probably feeding on information that arrived after the trade date. This is the fundamental-data cousin of the "lag the signal one more bar" check for price-based strategies.

## Why this matters more for AI-driven research

Machine learning models are extremely good at finding whatever information leaks into their inputs. A human researcher might not notice that restated earnings subtly anticipate price drops; a gradient-boosted tree trained on a thousand features will find it within minutes and report an impressive validation score. The more powerful your modelling tools, the more important it is that the data feeding them respects the arrow of time. Point-in-time discipline is not a data engineering detail you can hand off. It is part of the research.

## Takeaways

- Most databases show what a number is today; a backtest needs what it looked like on each past date.
- Point-in-time data stores a knowledge date alongside every value and never overwrites; revisions become new rows.
- Publication lags, restatements, and identity changes all leak future information, and the leak usually flatters the strategy.
- Without a true point-in-time source, lag fundamentals conservatively (90 days for annual, 45 for quarterly), use historical universes, and join on permanent IDs.
- Adding an extra 30-day delay is a cheap test: real slow signals barely notice, leaky ones collapse.

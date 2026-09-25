---
title: "Alternative Data: Promise and Pitfalls"
topic_tag: "research"
---

"Alternative data" means anything outside the traditional trio of prices, company filings, and economic releases. Card-transaction panels, satellite images of parking lots, shipping records, web traffic, app downloads, job postings, product reviews, weather. The pitch is attractive: if everyone reads the same filings, the edge must come from seeing something they do not. Sometimes that is true. More often, alternative data turns out to be expensive, short, messy, and already priced in. This article walks through both sides with concrete numbers so you can judge a dataset like a researcher rather than a buyer.

## The promise

The genuine case for alternative data rests on **timing** and **coverage**.

Timing: a retailer reports quarterly revenue weeks after the quarter ends. A panel of card transactions can estimate that revenue while the quarter is still running. If the estimate is good, you know something the market will learn later.

Coverage: some things simply are not in filings. How many people are applying for jobs at a company, how its app ratings are trending, whether its factories' shipping volumes are rising. These can proxy for business health in ways the official numbers only confirm months later.

The best alternative-data signals share a pattern: they measure something **directly tied to a number the market cares about** (usually revenue or earnings), and they arrive **before** that number is published.

## Pitfall 1: The history is short

Many datasets begin only a few years back. Suppose a card panel has 4 years of history and you want to predict quarterly revenue surprises. That is 16 quarters per company.

The standard error of a correlation estimated from $n$ independent observations is roughly $1/\sqrt{n}$. With $n = 16$, that is $1/4 = 0.25$. A correlation of 0.4 between your estimate and the actual surprise sounds strong, but it is less than two standard errors from zero for any single company.

Pooling across 50 companies gives 800 observations, and a naive standard error of $1/\sqrt{800} \approx 0.035$. That looks much better, but it assumes the 800 observations are independent. They are not: the same 16 quarters are shared by all 50 companies, and if consumer spending as a whole surprised in some quarter, many of your data points move together. The effective sample is somewhere between 16 and 800, often much closer to the bottom.

Short history also means few market regimes. A dataset that starts in a calm expansion has never seen a recession, and you do not know how its signal behaves in one.

## Pitfall 2: The panel is not the population

Alternative datasets are usually samples, and the sample changes over time.

A card panel might cover 2% of consumers, drawn from users of particular banks or apps. Those users skew younger, or more urban, or higher income than the actual customer base. And the panel grows: providers add partners, lose partners, and change methodology.

Worked example: raw spending at a retailer in the panel is up 40% year over year. Impressive, until you learn the number of active panel users grew 30% in the same period. Spending per active user grew by

$$\frac{1.40}{1.30} - 1 \approx 7.7\%$$

which may be entirely unremarkable. If you had traded the raw 40%, you would have been trading the provider's customer acquisition, not the retailer's sales. Normalizing for panel size and composition is most of the work, and it is where most errors hide.

## Pitfall 3: Point-in-time problems, again

Vendors often deliver a cleaned, backfilled history when you first buy the data. That history may have been built with today's panel, today's mapping from merchants to companies, and today's corrections. It is not what a subscriber would have received at the time.

Ask the vendor two questions: when was each historical value actually available to a customer, and has the methodology changed? If they cannot answer, treat the backtest as optimistic. A common safe approach is to trust only the period since the data was live and delivered in its current form, which makes the short-history problem even shorter.

## Pitfall 4: The economics

Datasets can cost from tens of thousands to hundreds of thousands of dollars a year. Suppose a dataset costs \$300,000 a year and you plan to trade it with \$50 million of capital. Before any trading costs or salaries, the strategy needs to earn

$$\frac{300{,}000}{50{,}000{,}000} = 0.6\%$$

a year just to pay for the data. For a signal that fires a few times a year around earnings, that is a real hurdle. Alternative data tends to favour larger firms that can spread the cost across a lot of capital, which also means the most obvious datasets are widely owned.

## Pitfall 5: Crowding and decay

When a dataset is new and rare, its signal can be strong. When it is sold to many funds, the information gets into prices faster, and the edge shrinks. If a vendor's sales pitch includes a list of how many firms already subscribe, that list is also a list of your competitors. Expect any alternative-data signal to decay, and budget for it: a dataset that looks marginal today will likely look worse in two years.

## Pitfall 6: Legal and ethical risk

Some data should not be used, regardless of whether it works. Information that includes personal details, was collected without proper consent, was scraped against a site's terms, or could amount to material non-public information from a company insider can create serious legal exposure. Serious firms run every dataset through a compliance review before anyone touches it. As a student building projects, the same principle applies: know where your data came from and whether you are allowed to use it.

## How to evaluate a dataset

A short, practical sequence:

1. **Name the target.** What reported number does this data proxy for? If you cannot name one, the signal is speculative.
2. **Check timing.** How far ahead of the official number does it arrive, and was that true historically?
3. **Normalize.** Adjust for panel size, composition, and methodology changes before measuring anything.
4. **Measure the proxy first.** Does the data predict the reported number (revenue, for instance)? Only then check whether it predicts the price reaction.
5. **Estimate effective sample size** honestly, accounting for shared time periods.
6. **Do the cost arithmetic** against the capital you will actually trade.

Step 4 matters. A dataset can predict revenue well and still not predict returns, because the market already expects that revenue from other sources. Predicting the fundamental is necessary, not sufficient.

## Where AI fits

Much alternative data is unstructured: images, text, audio, web pages. Modern machine learning is genuinely good at turning that into numbers: counting cars in images, scoring the tone of reviews, classifying job postings. That lowers the cost of processing unusual data, which is a real opportunity. It does not fix any of the pitfalls above. A beautifully extracted feature from a four-year, drifting, crowded panel is still a four-year, drifting, crowded panel.

## Takeaways

- Alternative data works best when it measures something tied to a reported number and arrives before that number.
- Short histories mean tiny effective samples: with 16 quarters, the standard error of a correlation is about 0.25.
- Normalize for panel changes; in the example, 40% raw growth was 7.7% per active user.
- Backfilled vendor history is rarely point-in-time, and data costs set a hurdle (0.6% a year in the example).
- Expect crowding and decay, and never skip the legal check on where data came from.

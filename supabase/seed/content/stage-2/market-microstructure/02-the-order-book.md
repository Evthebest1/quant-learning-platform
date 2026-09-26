---
title: "The Order Book: Bids, Asks, and Depth"
order: 2
est_minutes: 25
---

## Theory

In Lesson 1 we said an exchange is a matchmaker that pairs buy and sell orders using price-time priority. But where do those unmatched orders actually sit while they wait for a match? They sit in a structure called the **order book**, and this lesson is entirely about understanding that structure — because once you can read an order book, you can literally see supply and demand happening in real time, which is not something most areas of finance let you do directly.

**Step 1: A "bid" is simply the price someone is willing to pay.**

Let's define the two most important words in this lesson before doing anything else. A **bid** is an offer to *buy* at a stated price. If you see "bid: \$49.90," that means some trader out there has told the exchange, "I will buy shares at \$49.90 or lower." The word "bid" comes from the same place as bidding at an auction — you're bidding for the item, i.e., offering to pay.

**Step 2: An "ask" (also called an "offer") is simply the price someone is willing to sell for.**

The **ask** — sometimes called the **offer**, both words mean the same thing — is the mirror image: it's an offer to *sell* at a stated price. If you see "ask: \$50.10," some trader has told the exchange, "I will sell shares at \$50.10 or higher." Note carefully: the ask is always the price a seller wants, not a price a buyer wants to pay. Beginners sometimes get bid and ask backwards, so here's a memory trick: a bid is what a *buyer bids* to pay; an ask is what a *seller asks* to receive.

**Step 3: The order book is just a running list of all the resting bids and asks, sorted by price.**

Once you understand bid and ask individually, the order book itself is easy: it's a live, constantly updating list showing every unmatched buy order (bid) and every unmatched sell order (ask) currently sitting at the exchange for a given stock, organized from best price to worst. Bids are listed from highest (best for a buyer to have resting, since it'll get matched first) down to lowest. Asks are listed from lowest (best for a seller to have resting) up to highest. Picture it as two stacked columns:

```
      BIDS (buyers)          ASKS (sellers)
      Price   Size           Price   Size
      49.98    200           50.05    150
      49.95    400           50.08    300
      49.90    600           50.10    500
```

Nothing mystical is happening here — it is quite literally just a sorted list of "I want to buy at X" and "I want to sell at Y" notes, exactly like the bulletin board picture from Lesson 1, except now organized by price so you (and the matching engine) can instantly see the best available deal on each side.

**Step 4: The "top of book" — the best bid and best ask — is the number everyone actually watches.**

Within that long list, the single most important row on each side is the best one: the **best bid** (highest price a buyer is currently offering) and the **best ask** (lowest price a seller is currently asking). Together these are called the **top of book**, and they are what's shown as "the price" of a stock on most trading screens (along with the last traded price, which is a separate, related concept — the price of the most recent completed trade, not a current offer). In the example above, the best bid is \$49.98 and the best ask is \$50.05.

*Why this matters:* if you submit a market buy order (Lesson 3 covers this order type in depth) right now, it will match against the best ask, \$50.05 — not some average price, not the last traded price, but specifically whatever is sitting at the top of the ask column at that instant.

**Step 5: "Depth" tells you how much size is available, not just at the top, but at each price level going deeper into the book.**

Price alone doesn't tell you everything you need to know before trading — size matters too. **Market depth** (or just "depth") refers to the full picture of how many shares are available to trade at each price level, not just at the best bid/ask but several levels down. In the table above, there are 200 shares available if you want to sell into the best bid (\$49.98), but if you wanted to sell more than 200 shares immediately, the extra shares would have to match against the next bid down (\$49.95), which is a worse price for you.

*What would go wrong if you ignored depth?* If you only looked at the top-of-book price and assumed you could trade any quantity there, you'd be in for a surprise on a large order: you might expect to sell 1,000 shares at \$49.98, but there are only 200 shares of demand at that price. The remaining 800 shares would "walk down the book," matching against progressively worse prices (49.95, then \$49.90, and so on) until fully filled. This exact phenomenon — trading through multiple price levels and getting a worse average price than you expected — is called market impact, and it's the entire subject of Lesson 8. For now, just internalize: depth is what determines how much you can trade before the price starts moving against you.

**Step 6: The book updates constantly — every new order, cancellation, or trade changes it.**

The order book is not a static snapshot; it's alive. Every time a new bid or ask is submitted, it gets inserted into the correct spot in the sorted list. Every time a trader cancels a resting order, it's removed. Every time a match happens, both matched orders are removed (or reduced in size, if only partially filled) and, if a resting order gets fully consumed, the next order behind it (at the next price level, or next in time at the same price) becomes the new top of book. On an actively traded stock, this can happen thousands of times per second — which is part of why matching engines need to be so fast (Lesson 1, Step 5).

Put it all together: the order book is the live ledger of everyone's unmatched trading intentions, sorted by price and, within a price, by arrival time. The best bid and best ask define the "current price" you actually see quoted, and the depth beyond them tells you how much you can realistically trade before the price moves. Learning to glance at a book and instantly read "who wants what, how much, and at what price" is a foundational skill that every other lesson in this module builds directly on top of.

## Examples

**Example 1: Reading a simple book**

Consider this order book snapshot for stock "NUVA":

```
BIDS                    ASKS
Price   Size            Price   Size
$24.50   500             $24.55   300
$24.48   800             $24.58   600
$24.45  1200             $24.60   900
```

![NUVA order book depth chart: bids extending left from the best bid of \$24.50, asks extending right from the best ask of \$24.55](/diagrams/stage-2/market-microstructure/02-order-book-depth.svg)

The best bid is \$24.50 (500 shares available for a seller to hit), and the best ask is 24.55 — the *lowest* ask, not a higher level like 24.58. A trader wanting to buy immediately would pay 24.55 for up to 300 shares before the price for them would rise to \$24.58.

*Why this matters on a desk:* This "always take the lowest ask, highest bid" rule is exactly what the matching engine automates — but a human trader glancing at a screen needs the same instinct instantly, especially when deciding whether a quoted price looks stale or unusual.

**Example 2: A large order eating through depth**

Using the same NUVA book, suppose a trader wants to buy 1,000 shares *right now* (a market order — see Lesson 3). The order book only has 300 shares at \$24.55. So: the first 300 shares fill at 24.55, exhausting that level. The order still needs 700 more shares, so it moves to the next ask level, 24.58, which has 600 shares — those all fill too, at 24.58. The order now needs just 100 more shares, which fill at the next level, \$24.60.

![The 1,000-share order fills 300 shares at \$24.55, 600 at \$24.58, and 100 at \$24.60](/diagrams/stage-2/market-microstructure/03-walking-the-book.svg)

The average price paid across the whole 1,000-share order is:

$$\text{Average price} = \frac{300(24.55) + 600(24.58) + 100(24.60)}{1000} = \frac{7365 + 14748 + 2460}{1000} = 24.573$$

*Why this matters on a desk:* The trader wanted to buy at "the market price" of \$24.55, but the real average cost was \$24.573 — about 2.3 cents higher per share, purely because of limited depth at each level. This gap between the quoted top-of-book price and your actual average execution price is the seed of the market impact concept in Lesson 8.

**Example 3: The book changing after a trade**

Take the original NUVA book again. A trader sells 500 shares at market. This matches entirely against the best bid, \$24.50 (which has exactly 500 shares). After the trade, that price level is completely used up and disappears from the book. The new best bid is now \$24.48 (the next level down), and the book looks like:

```
BIDS                    ASKS
Price   Size            Price   Size
$24.48   800             $24.55   300
$24.45  1200             $24.58   600
                          $24.60   900
```

*Why this matters on a desk:* Notice the "current price" of NUVA — as measured by the best bid — just dropped from \$24.50 to \$24.48 purely because one trade cleared out the top price level. This is a small, concrete example of exactly how trades move quoted prices, a mechanism we generalize fully in Lesson 6.

## Problems

**Problem 1.** Define, in one sentence each, the terms "bid," "ask," and "top of book."

**Problem 2.** Given this book for stock "PLTX":

```
BIDS                    ASKS
Price   Size            Price   Size
$88.10   400             $88.20   250
$88.05   700             $88.25   500
```

What is the best bid, the best ask, and how many shares can a buyer purchase before the price they'd pay exceeds \$88.20?

**Problem 3.** Using the PLTX book above, a trader submits a market order to buy 600 shares. Compute the average price paid, showing each price level used and how many shares filled at each.

**Problem 4.** After the trade in Problem 3 executes, redraw the resulting ask side of the book (assume no new orders arrive).

**Problem 5.** A trader glances at a screen and sees "PLTX last traded at \$88.22" but the best ask right now is \$88.25. Explain why these two numbers can differ, referencing the distinction between "last traded price" and "best ask" from Step 4.

**Problem 6.** Explain why a stock with deep order books (large size at every price level) tends to have more stable, less jumpy prices than a stock with thin order books (small size at each level), using the "walking down the book" mechanic from Example 2.

## Solutions

**Solution 1.** A bid is the price and size at which a buyer has offered to purchase shares. An ask (or offer) is the price and size at which a seller has offered to sell shares. The top of book is the current best bid (highest price any buyer is offering) paired with the current best ask (lowest price any seller is asking) — together, the tightest, most competitive prices available right now.

**Solution 2.** The best bid is \$88.10 (highest price among bids). The best ask is 88.20 (lowest price among asks). A buyer can purchase exactly 250 shares (the full size available at 88.20) before their next share would have to fill at the next ask level, 88.25, which exceeds \$88.20.

**Solution 3.** The first 250 shares fill at \$88.20 (exhausting that level entirely). The order still needs 350 more shares, which fill at the next ask level, \$88.25 (which has 500 shares available, more than enough). Average price:
$$\text{Average price} = \frac{250(88.20) + 350(88.25)}{600} = \frac{22050 + 30887.5}{600} = \frac{52937.5}{600} = 88.229\overline{16}$$
So the average price paid is approximately \$88.23.

**Solution 4.** The \$88.20 level is fully consumed (250 of 250 shares taken), so it disappears. The \$88.25 level had 500 shares and 350 were taken, leaving 150 shares resting there. The new ask side is:
```
ASKS
Price   Size
$88.25   150
```
(assuming no deeper levels were given in the original book, this is now the best — and only shown — ask.)

**Solution 5.** The last traded price (\$88.22) reflects the price of the most recent completed trade, which happened at some point in the past (even if only a fraction of a second ago) — it is a historical record. The best ask (\$88.25) is a live, current offer to sell that hasn't been matched yet. Between the last trade and now, new orders could have arrived, resting orders could have been canceled, or the book could simply have shifted — so there's no guarantee the last trade price still matches any currently available price. This is exactly why relying on "last price" to predict what you'll actually pay for a new order can be misleading; the top-of-book bid/ask is the real, tradable price right now.

**Solution 6.** In a deep book, a market order of a given size only needs to "walk" through a small number of price levels (or even stays entirely within the best level) because each level holds a lot of size, so the average execution price stays close to the top-of-book price — prices move only a little in response to normal trading activity. In a thin book, the same size order exhausts several price levels quickly (as in Example 2), because each level only holds a little size, so the average execution price can be meaningfully worse than the quoted top-of-book price, and the top-of-book price itself jumps around more after each trade (as in Example 3) since levels get wiped out easily. This is precisely why liquidity (deep, resilient order books) is valuable — it lets you trade size without moving the price much, a theme that returns in full in Lessons 5 and 8.

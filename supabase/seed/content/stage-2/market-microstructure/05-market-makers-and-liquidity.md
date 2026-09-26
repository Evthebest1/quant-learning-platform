---
title: "Market Makers and Liquidity Provision"
order: 5
est_minutes: 26
---

## Theory

Lesson 4 ended on a cliffhanger: the bid-ask spread exists as compensation for whoever is willing to constantly stand ready to trade on both sides of the market. This lesson introduces exactly who that "whoever" is, how they make money, and why their presence (or absence) determines whether a market feels smooth and easy to trade or jumpy and expensive.

**Step 1: Someone has to be willing to trade with you, right now, whenever you show up — that's a real job, and it has a name.**

Think back to Lesson 1's core fact: every trade needs a willing buyer and a willing seller at the same moment. But real buyers and real sellers with a genuine long-term reason to trade (an investor who wants to own the company, someone who needs cash) don't show up perfectly synchronized every second of the day. If you want to sell 100 shares at 2:47:03 PM on a random Tuesday, there might not be a natural buyer wanting to buy at that exact instant. So who's on the other side?

The answer, most of the time, is a **market maker**: a trader (often a specialized trading firm) whose business model is specifically to be available to trade *continuously*, posting both a bid and an ask at all times, so that anyone who wants to trade right now always has someone to trade with. A market maker doesn't necessarily have any opinion about whether the stock is a good long-term investment — their job is availability, not conviction.

**Step 2: A market maker profits from the spread, buying low and selling high over and over, in tiny increments, many times a day.**

Here's the plain-language version first: imagine a currency exchange booth at an airport. It buys euros from travelers at one rate and sells euros to other travelers at a slightly higher rate. It doesn't care whether the euro goes up or down against the dollar over the next year — it just wants a steady stream of travelers on both sides, so it can keep buying low and selling high, pocketing the small difference on every transaction. A market maker in a stock does the exact same thing: it posts a bid a little below its estimate of fair value and an ask a little above it, and every time someone hits its bid (sells to it) and, separately, someone lifts its ask (buys from it), the market maker captures the spread between those two prices.

Formally: if a market maker's bid is \$50.00 and ask is 50.06, and over the course of a day it buys 10,000 shares at 50.00 (from sellers hitting its bid) and sells 10,000 shares at \$50.06 (to buyers lifting its ask), its gross profit from spread capture is:

$$\text{Profit} = 10{,}000 \times (50.06 - 50.00) = 10{,}000 \times 0.06 = \$600$$

*Why this matters:* this is the direct mechanical answer to "who pays the spread, and who receives it?" from Lesson 4 — every dollar of spread cost paid by traders demanding immediate execution flows, in aggregate, to the market makers who were willing to be there posting quotes.

**Step 3: The catch — market makers take on real risk, called inventory risk, and that's exactly why the spread isn't zero.**

If being a market maker were riskless, competition would drive the spread down to nothing. It isn't riskless, and here's why: a market maker constantly ends up holding shares it didn't necessarily want to hold. If ten sellers in a row hit its bid and nobody buys from it, the market maker now owns a large **inventory** of shares — and if the price then drops before it can resell them, it loses money on that inventory, potentially far more than the tiny spread it earned buying them. This is called **inventory risk**: the danger of being stuck holding (or being short) a position purely as a side effect of doing your job as a liquidity provider, not because you chose to make a directional bet.

*What would go wrong if you ignored this?* A beginner might assume market making is "free money" — just post a bid and ask and collect the spread forever. It isn't. If the stock is about to drop sharply (say, bad news is coming) and a market maker doesn't adjust its quotes fast enough, it can buy a large inventory right before the price falls, losing far more than months of accumulated spread profit in minutes. This is precisely why market makers constantly and rapidly adjust their bid and ask prices in response to new information and their own inventory levels — they're managing risk in real time, not just passively collecting a toll.

**Step 4: "Providing liquidity" and "taking liquidity" are the two roles every trade splits into — and they map directly onto limit and market orders from Lesson 3.**

Recall from Lesson 3: a resting limit order sits in the book waiting, while a market order consumes whatever is resting. This maps directly onto two named roles: the trader whose resting order gets matched against is called the **liquidity maker** (or "maker") — usually the market maker, though anyone can play this role by placing a passive limit order. The trader whose order crosses the spread and consumes a resting order is the **liquidity taker** (or "taker") — usually someone who wants immediate execution and is willing to pay for it. Many exchanges even literally charge different fees to makers versus takers (often paying makers a small rebate and charging takers a small fee) specifically to encourage more resting liquidity in the book.

**Step 5: Liquidity is not just "market makers exist or don't" — it's a spectrum, and it directly determines trading cost and price stability.**

Pulling this together with Lesson 2's concept of depth: a market with many active market makers (and other liquidity providers) posting large size at tight spreads is called a **liquid** market — trading is cheap (narrow spread) and a given trade size barely moves the price (deep book). A market with few or skittish market makers is called **illiquid** — spreads are wide, depth is thin, and even modest trades can move the price a lot (this connects forward directly to market impact in Lesson 8). Liquidity isn't a fixed property of a stock forever — it changes throughout the day (often thinner right at the open and close) and can vanish rapidly during panics, exactly when traders need it most, because market makers widen their spreads or pull their quotes entirely to protect themselves from inventory risk when volatility spikes.

**Step 6: Why would anyone choose to be a market maker at all, given this risk?**

Because, on average and across many trades, the accumulated spread income more than compensates for the occasional bad inventory outcome — assuming the market maker is skilled at managing risk (quoting tighter when confident, wider or asymmetric when nervous, hedging positions using related instruments, and adjusting quotes within milliseconds of new information). It's a genuine business with real skill involved, not a guaranteed toll booth — which is exactly why it's dominated by specialized, highly technical trading firms rather than being something casual traders do as a side activity.

Put together: market makers are the professional liquidity providers who make Lesson 1's core promise — "there will be a willing counterparty when you want to trade" — actually true in practice, most of the time. They earn the spread as compensation for the inventory risk of continuously standing ready to trade, and the overall health (tightness, depth, resilience) of a market's liquidity is a direct reflection of how much market-making activity is happening and how confident those market makers feel.

## Examples

**Example 1: A market maker's daily spread capture**

A market maker continuously quotes stock FLOX with a bid of \$33.00 and ask of \$33.04 all day. Over the session, it buys 50,000 shares total (across many small trades, hit at its bid) and sells 50,000 shares total (lifted at its ask), ending the day with no net change in its inventory (it bought and sold the exact same amount).

$$\text{Gross spread profit} = 50{,}000 \times (33.04 - 33.00) = 50{,}000 \times 0.04 = \$2{,}000$$

*Why this matters on a desk:* Because the market maker ended the day with zero net inventory change, this \$2,000 is close to "clean" profit purely from spread capture, without taking on overnight price risk. This is the ideal outcome for a market maker: high trading volume on both sides, balanced, with no big directional exposure left over.

**Example 2: Inventory risk turning a good day bad**

Same market maker, same quotes (\$33.00 bid / 33.04 ask), but today sellers are much more aggressive than buyers: it buys 80,000 shares at 33.00 but only sells 30,000 shares at 33.04, ending the day holding 50,000 shares of unwanted inventory. That evening, bad news breaks and the stock drops to \$31.50 overnight.

$$\text{Spread profit} = 30{,}000 \times 0.04 = \$1{,}200$$
$$\text{Inventory loss} = 50{,}000 \times (33.00 - 31.50) = 50{,}000 \times 1.50 = \$75{,}000$$
$$\text{Net result} = 1{,}200 - 75{,}000 = -\$73{,}800$$

![A \$1,200 spread profit wiped out by a \$75,000 overnight inventory loss, for a net result of -\$73,800](/diagrams/stage-2/market-microstructure/07-inventory-risk-wipeout.svg)

*Why this matters on a desk:* This is inventory risk in action — a single overnight price move wiped out not just the day's spread profit but a huge additional amount, because the market maker was left holding a large, unbalanced position. This is exactly why sophisticated market makers hedge (e.g., using related securities or derivatives) and widen their spreads or reduce size when they sense one-sided flow building up.

**Example 3: Comparing a liquid and illiquid stock's response to the same trade size**

Stock LIQD (heavily market-made) has a deep book: 5,000 shares available within one cent of the best ask. Stock THIN (barely market-made) has only 100 shares available at its best ask, with the next level 20 cents higher. A trader submits a market buy for 2,000 shares of each.

![LIQD has 5,000 shares within a penny of the best ask; THIN has only 100 shares at the best ask before jumping 20 cents](/diagrams/stage-2/market-microstructure/08-liquid-vs-illiquid-depth.svg)

For LIQD, the order fills entirely within that one-cent band — negligible price impact. For THIN, only 100 shares fill at the best ask; the remaining 1,900 shares must walk up through much wider, sparser levels, moving the average price significantly higher (exactly like Lesson 2's Example 2, but more extreme).

*Why this matters on a desk:* The identical order size produces a dramatically different cost outcome purely because of how much market-making activity supports each stock. This is why professional traders check a stock's typical depth and spread *before* sizing a trade, not after.

## Problems

**Problem 1.** In your own words, explain the difference between a "liquidity maker" and a "liquidity taker," and state which order type from Lesson 3 (market or limit) is associated with each role.

**Problem 2.** A market maker quotes bid \$71.00 / ask \$71.08 all day and, by the close, has bought 20,000 shares and sold 20,000 shares. Compute its gross spread profit.

**Problem 3.** A market maker quotes bid \$18.00 / ask 18.05. During the day it buys 40,000 shares and sells only 15,000 shares, ending with 25,000 shares of inventory. The next morning, the stock opens at \$17.20. Compute (a) the spread profit earned, (b) the inventory loss, and (c) the net result.

**Problem 4.** Explain why market makers tend to widen their bid-ask spreads sharply during periods of high uncertainty (e.g., right before a major news announcement), connecting your answer to inventory risk.

**Problem 5.** A stock has two possible states: State A, where five different market-making firms are actively quoting it, and State B, where only one firm is willing to quote it (all else equal). Predict, with reasoning, which state will have the tighter spread and the deeper book, and explain the competitive mechanism responsible.

**Problem 6.** A new trader claims: "Market makers always make guaranteed profit, since they set both the buy and sell price themselves." Identify what's wrong with this claim, using the inventory risk concept and Example 2.

## Solutions

**Solution 1.** A liquidity maker posts a resting order (a limit order) that sits in the book waiting for someone else to trade against it — it "makes" liquidity available. A liquidity taker submits an order (typically a market order, or an aggressively priced limit order that crosses the spread immediately) that consumes an already-resting order — it "takes" the available liquidity. Limit orders are associated with making; market orders are associated with taking.

**Solution 2.** Gross spread profit $= 20{,}000 \times (71.08 - 71.00) = 20{,}000 \times 0.08 = 1{,}600$.

**Solution 3.** (a) Spread profit is earned only on the matched (bought-then-sold) portion; here it's cleanest to compute spread profit on the 15,000 shares that were bought and resold: $15{,}000 \times (18.05 - 18.00) = 15{,}000 \times 0.05 = 750$. (b) Inventory loss on the unsold 25,000 shares, bought at 18.00 and now worth 17.20: $25{,}000 \times (18.00 - 17.20) = 25{,}000 \times 0.80 = 20{,}000$. (c) Net result $= 750 - 20{,}000 = -19{,}250$ — a significant loss, driven almost entirely by the unhedged overnight inventory, not by the market-making activity itself.

**Solution 4.** Right before major news, nobody — including the market maker — knows which direction the price will move once the news hits, and the potential move can be large and sudden. If the market maker keeps a tight spread, it risks accumulating a large one-sided inventory position right as the news breaks (exactly like Examples 2 and Problem 3), because informed or panicked traders may all rush to the same side (all selling, or all buying) right before or as the news lands. Widening the spread reduces the number of trades the market maker will be willing to absorb at any given moment and demands more compensation per trade for the now much higher risk of being caught holding (or being short) inventory when the price gaps — it's a direct, rational response to elevated inventory risk.

**Solution 5.** State A (five competing market makers) will have the tighter spread and deeper book. With multiple firms competing for the same order flow, each has an incentive to quote a slightly better (tighter) price than its competitors to win trades — if one firm's spread is wider than another's, traders will naturally transact against the tighter, more attractive quote, so firms are pushed to compress their spreads and increase the size they're willing to quote to stay competitive. In State B, the single firm faces no competitive pressure at all — it can quote as wide a spread as it likes (limited only by the point at which traders simply refuse to trade, or another firm decides to start competing) since traders have no better alternative on that stock. This same competitive dynamic was previewed in Lesson 4, Step 5.

**Solution 6.** The claim wrongly assumes that setting both the bid and ask price makes profit automatic and riskless. In reality, a market maker only profits from the spread on trades where it both buys and later resells (or sells and later rebuys) at its quoted prices — but it cannot control which side of its quotes gets hit, or in what proportion. As shown in Example 2, if far more sellers hit the market maker's bid than buyers lift its ask, it ends up holding a large, unwanted inventory position, and if the price then moves against that inventory (as it did, dropping from \$33.00 to \$31.50), the resulting loss can massively exceed the modest spread profit earned that day. Market makers manage real risk; they don't collect guaranteed profit.

---
title: "Dark Pools and Why They Exist"
topic_tag: "markets"
---

"Dark pool" sounds sinister, like somewhere trades happen that nobody is allowed to see. The reality is more mundane. A dark pool is a trading venue that does not display its orders before they execute. Trades still happen at regulated prices, and they are still reported after the fact. What is hidden is the intention: who wants to buy or sell, and how much. To understand why that matters so much, you have to look at the problem of trading a large order on a fully visible market.

## The large-order problem

Imagine a pension fund manager who needs to buy 500,000 shares of a stock trading at \$20, about \$10 million worth. The stock trades 5 million shares on an average day, so the order is 10% of daily volume. On a lit exchange, the visible book might show a few thousand shares at the best offer.

If the fund simply sends the whole order, it will sweep through the book, pay higher and higher prices, and move the stock sharply. If it posts a huge visible bid instead, everyone sees it. Other traders will reasonably infer that a big buyer is present and will not sell cheaply to it. Some will buy ahead of it, planning to sell back at a higher price. This is **information leakage**: the order's own visibility makes it more expensive to fill.

A rough sense of the cost comes from the square-root impact rule of thumb (covered in the article on trading costs):

$$
\text{impact} \approx \sigma_{\text{daily}} \times \sqrt{\frac{Q}{V}}
$$

With a hypothetical 2% daily volatility and an order equal to 10% of daily volume:

$$
0.02 \times \sqrt{0.1} \approx 0.0063
$$

That is about 63 basis points, or roughly \$63,000 on a \$10 million order. Anything that meaningfully reduces leakage can save a large slice of that.

## How a dark pool helps

In a dark pool, the fund sends its buy order, but no one sees it. It sits there, invisible, until a matching sell order arrives. If another institution happens to be selling the same stock at the same time, perhaps an insurer trimming its position, the two orders cross and both get filled without the rest of the market learning anything until the trade is reported.

Most dark pool trades execute at a price derived from the lit market, very often the **midpoint** of the best bid and offer. That gives a second, smaller benefit. If the lit market is \$19.99 bid and \$20.01 offered, a midpoint fill at \$20.00 saves each side half the spread: 1 cent per share. On 500,000 shares, that is \$5,000.

Compare the two numbers. The half-spread saving is about 5 basis points; the potential impact is about 63 basis points. The main value of a dark pool is not the midpoint price. It is the chance to trade size without announcing it.

## Why dark pools do not solve everything

If dark pools were strictly better, all trading would move there. It has not, for several reasons:

- **Fill uncertainty.** A dark order only fills if a matching counterparty shows up. You might wait all day and get nothing, while the price drifts away. In practice, large orders are split: some pieces rest in several dark pools while an algorithm works the rest on lit markets.
- **Price discovery depends on lit markets.** Dark pools usually borrow their price from the lit exchanges. If too much volume went dark, the lit price would become less reliable, and the dark price derived from it would too. Dark pools are passengers on price discovery, not drivers.
- **Adverse selection still exists.** Hiding your order from everyone also means you do not know who you trade with. If the only sellers who show up are those who know the price is about to fall, your midpoint fill is not a bargain. Pools vary in the "toxicity" of their flow, and large buy-side firms measure it the same way market makers do: by checking where the price goes after each fill.
- **Information can still leak.** Some participants send small probing orders into dark pools to detect large hidden interest. Pool operators respond with rules like minimum order sizes, speed bumps, or restricting who can participate, but no venue is perfectly opaque.
- **Conflicts of interest.** Some pools are run by brokers who also trade for themselves or route orders for many clients. Users need to understand the pool's rules: who can see what, how orders are prioritized, and who the operator lets in.

## A simple way to think about venue choice

A useful mental model is that every order faces a trade-off between **immediacy** and **information cost**.

- Crossing the spread on a lit exchange gives immediacy but reveals your demand and pays the spread.
- Posting a visible limit order saves the spread but advertises your interest and may not fill.
- Resting in a dark pool hides your interest and may earn the midpoint, but may not fill and exposes you to whoever chooses to trade against you.

Execution algorithms spend their whole existence balancing these options: slicing a parent order into many child orders, sending some to dark venues, some to lit venues, and adjusting based on fills, price moves and the time left to finish. The companion article on why the same stock trades on many venues describes how this routing works across the fragmented landscape.

## What this means for a quant

If you ever run a strategy with meaningful size, execution quality becomes part of your edge. Two traders with the same signal can earn very different returns depending on how much they leak and how much they pay in impact. For a small personal account, dark pools are largely invisible: your broker routes your small orders and they fill easily. But understanding them explains a lot about market data, for example why reported volume includes trades that never appeared on any visible order book, and why displayed depth understates true liquidity.

## Takeaways

- A dark pool is a venue that hides orders before execution; trades are still reported afterwards.
- They exist to solve the large-order problem: visible size leaks information and drives up impact costs.
- The main benefit is reduced leakage; midpoint pricing is a smaller, secondary saving.
- Costs include fill uncertainty, adverse selection from unknown counterparties, probing, and dependence on lit markets for price.
- Execution algorithms split large orders across dark and lit venues to balance immediacy against information cost.
- At scale, how you execute is part of your edge, not an afterthought.

---
title: "The Landscape: Banks, Hedge Funds, Prop Shops, Market Makers, Asset Managers"
order: 1
est_minutes: 30
---

## Theory

Everything so far has been about *how* markets and models work. Stage 6 is about *who* does the work and how it is organized. When someone says "I work at a quant firm," that can mean five very different businesses, with different sources of money, different risks, and different jobs. This lesson maps them out, so the rest of the module (roles, trade flow, P&L, research, the daily routine) has a frame to hang on.

### Step 1: The one question that sorts every firm — whose money?

Start with a single question: **whose money is being put at risk?** There are only three answers.

- **Clients' money, managed on their behalf.** The firm earns fees for managing it. This is **asset management**, and hedge funds are a special case of it.
- **Clients' trades, facilitated by the firm.** The firm earns a spread or a fee for being on the other side or arranging the trade. This is the classic **bank trading desk** (dealer) and the **market maker**.
- **The firm's own money.** The firm keeps all the profit and eats all the loss. This is **proprietary trading** ("prop").

Two terms you will hear constantly follow from this. The **buy side** is firms that invest money (asset managers, hedge funds, pension funds). The **sell side** is firms that sell services and products to them: mainly banks, which execute trades, make markets, and create products. Prop shops and electronic market makers sit a little outside that split: they trade their own capital, but much of what they do (quoting prices) looks like sell-side market making.

### Step 2: Investment banks — the dealer in the middle

A large bank's **markets division** (also called Sales & Trading or Global Markets) is organized by asset class: equities, rates, FX, credit, commodities. Inside each, desks do three things:

1. **Make markets for clients.** A pension fund wants to sell \$200 million of corporate bonds; the bank's credit desk buys them and then works the position down over days. The bank earns the **bid-ask spread** (Market Microstructure) but carries **inventory risk** meanwhile (Market Making Mechanics).
2. **Create products.** Structured notes, custom options, swaps tailored to a client's needs (Exotic & Structured Products).
3. **Hedge what is left.** The desk runs a book of risk that must be hedged with the Greeks and sensitivities you learned in Stages 2 and 3.

The key fact about banks since the 2008 crisis: regulation (in the US, the Volcker Rule) largely banned them from pure proprietary betting, and capital rules make every unit of risk expensive. So a modern bank desk is paid to *serve clients* and to hold only the risk that comes with that. Quants at banks mostly build pricing models, risk systems, and electronic quoting engines.

### Step 3: Hedge funds — managing other people's money for a performance fee

A **hedge fund** is a private investment fund that takes money from wealthy individuals and institutions (pensions, endowments, sovereign funds) and invests it with few restrictions: it can short, use leverage, and trade derivatives. Its income comes from two fees, historically quoted as "2 and 20":

- a **management fee**, a percentage of **assets under management (AUM)** charged every year regardless of performance — historically 2%, today often lower;
- a **performance fee** (or **incentive fee**), a share of the profits — historically 20%.

Two rules protect investors. A **high-water mark** means the performance fee is only charged on gains above the fund's previous peak, so the manager cannot earn a fee for merely recovering a loss. A **hurdle rate** (not always present) means the fee is only charged on returns above some minimum.

Quant hedge funds range from medium-frequency statistical arbitrage (Statistical Arbitrage & Signals) to systematic futures trend-following to machine-learning equity strategies (Stage 5). Large multi-manager funds ("platforms" or "pod shops") run dozens of independent teams, each with its own capital allocation and tight loss limits.

### Step 4: Proprietary trading firms — only your own money

A **prop shop** trades only its partners' capital. No clients, no fees, no investors to report to. That brings two advantages: all the profit stays in the firm, and nobody external needs to understand the strategy. The price: all the loss stays too, and capital is limited to what the partners have.

Prop shops tend to specialize in strategies with **short holding periods and high turnover**, where the edge is small per trade but repeats thousands of times a day: arbitrage between related instruments, latency-sensitive strategies, and market making. Traders are often paid a share of the P&L they generate after costs, so pay is very directly tied to results.

### Step 5: Electronic market makers — the modern liquidity providers

An **electronic market maker** continuously posts bids and offers on exchanges and on platforms where brokers route retail and institutional orders. You already know the business model from Market Making Mechanics: earn the spread, manage inventory, avoid being picked off by informed traders. What makes these firms distinct is scale and technology. The profit per share is tiny — often a fraction of a cent — so the business only works across enormous volume, with fast, reliable systems and tight automated risk controls. Many of the best-known quant employers today are electronic market makers, and many started as prop shops.

### Step 6: Asset managers — scale and low fees

A traditional **asset manager** runs mutual funds, ETFs, and separate accounts for pensions and individuals. Most of the money is **long-only** (it only buys, rarely shorts, little or no leverage) and much of it tracks an index. The fee is a small percentage of AUM, sometimes a few hundredths of a percent for an index fund, so the business is about **scale**: \$100 billion at 0.05\% still brings in \$50 million a year.

Quants at asset managers build **factor models** and portfolio construction tools (Portfolio Theory & Risk), design smart-beta and factor ETFs, and run execution to keep trading costs low — for a huge fund, shaving a few basis points off the cost of trading (Execution Algorithms) is worth a lot.

### Step 7: How the models differ, side by side

| Firm type | Whose money | Main revenue | Main risk | Typical holding period |
|---|---|---|---|---|
| Bank desk | Bank's, on behalf of clients | Spread, fees, product margin | Inventory, model, counterparty | Hours to years |
| Hedge fund | Investors' | Management + performance fees | Strategy losses, investor withdrawals | Days to months |
| Prop shop | Partners' | Trading P&L | Strategy losses, tech failure | Seconds to days |
| Market maker | Firm's | Spread capture on huge volume | Adverse selection, tech failure | Seconds to minutes |
| Asset manager | Clients' | Small fee on large AUM | Underperforming the benchmark, losing assets | Months to years |

One subtle point: at a fee-earning firm, the business risk is not just losing money on trades but **losing clients**. An asset manager whose fund lags its benchmark for three years sees money walk out the door, and its revenue falls with it, even if it never had a big trading loss.

![Revenue on 10 billion of assets: 5 million for an index fund, 75 million for an active fund, 200 to 360 million for a 2-and-20 hedge fund](/diagrams/stage-6/how-trading-desks-actually-work/01-revenue-by-fee-model.svg)

### Step 8: Why this matters for you

The type of firm shapes almost everything about a quant job: the time horizon of the models, the programming languages, how pay is calculated, how much risk you are allowed to take, and what a "good year" means. A 5% return is an excellent year for a long-only fund that beat its index by 2%, and a disaster for a market maker whose business depends on steady daily profits. When you read a job description, first work out which of these five businesses it is.

## Examples

### Example 1: The "2 and 20" fee arithmetic

A hedge fund starts the year with \$500 million of AUM and earns a 12% gross return. It charges a 2% management fee and a 20% performance fee. Assume (a common convention, but check any real fund's terms) that the performance fee is charged on the profit left after the management fee, and there is no hurdle.

- Gross profit: $0.12 \times 500 = 60$, i.e. \$60 million.
- Management fee: $0.02 \times 500 = 10$, i.e. \$10 million.
- Profit after management fee: $60 - 10 = 50$, i.e. \$50 million.
- Performance fee: $0.20 \times 50 = 10$, i.e. \$10 million.
- Investors keep: $50 - 10 = 40$, i.e. \$40 million, a net return of $40/500 = 8\%$.

Total fees are \$20 million: one third of the gross profit. This is why investors push fees down, and why a fund must genuinely beat what investors could get cheaply elsewhere.

![Fee waterfall for a 500 million fund earning 12%: 60 million gross, minus 10 million management and 10 million performance fees, 40 million to investors](/diagrams/stage-6/how-trading-desks-actually-work/01-fee-waterfall.svg)

### Example 2: The market maker's thin edge

An electronic market maker trades 2,000,000 shares a day in a stock. After exchange fees and losses to informed traders (adverse selection), it keeps on average 0.4 cents per share, i.e. \$0.004.

- Daily profit: $2{,}000{,}000 \times 0.004 = 8{,}000$, i.e. \$8,000.
- Annual (252 trading days): $8{,}000 \times 252 = 2{,}016{,}000$, about \$2 million.

Now suppose competition narrows its net edge to 0.3 cents: daily profit drops to \$6,000, a 25% fall in profit from a tenth of a cent. The business is a volume game with razor-thin margins, which is why a small improvement in speed or pricing is worth so much.

### Example 3: Same assets, different revenue

Compare \$10 billion managed three ways for a year with a 10% gross return:

- Index fund at 0.05% fee: $0.0005 \times 10{,}000 = 5$, i.e. \$5 million of revenue, whatever the return.
- Active long-only fund at 0.75%: $0.0075 \times 10{,}000 = 75$, i.e. \$75 million.
- Hedge fund at "2 and 20" (convention of Example 1): management fee \$200 million, profit after it $1{,}000 - 200 = 800$, performance fee $0.2 \times 800 = 160$, total \$360 million.

The hedge fund earns 72 times what the index fund earns on the same assets — but only if it delivers returns investors cannot get elsewhere. In a flat year its revenue collapses to the management fee, while the index fund's revenue barely changes.

## Problems

**Problem 1.** A hedge fund with no management fee (to keep it simple) charges a 20% performance fee with a high-water mark. It starts at \$200 million (its high-water mark). In year 1 it falls to \$180 million. In year 2 it rises to \$210 million before fees. What performance fee is charged in each year? What is the new high-water mark?

**Problem 2.** A prop shop trader generates \$1.5 million of gross trading P&L. The firm charges the trader's desk \$300,000 for clearing, data, and technology, and pays the trader 30% of the net P&L. How much does the trader earn and how much does the firm keep?

**Problem 3.** An electronic market maker trades 5 million shares a day and keeps a net 0.3 cents per share. What is its annual profit over 252 days? If its daily volume doubles but competition cuts the net edge per share to 0.2 cents, does annual profit rise or fall, and by how much?

**Problem 4.** For each situation, say which type of firm is most likely involved and why: (a) a pension fund wants a customized note paying a return linked to a basket of European stocks with capital protection; (b) a firm quotes prices in thousands of US stock options simultaneously, profiting from the spread; (c) a team runs a market-neutral stat-arb strategy and reports monthly to external investors; (d) a firm tracks the S&P 500 for millions of retail savers.

**Problem 5.** An asset manager runs \$40 billion at a 0.40% fee. Its fund underperforms its benchmark and 15% of assets are withdrawn; markets are flat otherwise. What is the revenue before and after? Explain why this is a "business risk" rather than a "trading risk."

## Solutions

**Solution 1.** Year 1: the fund lost money, so no performance fee is charged; the high-water mark stays at \$200 million. Year 2: the fund ends at \$210 million, but only the gain above the \$200 million high-water mark is fee-eligible, so the fee is $0.20 \times (210 - 200) = 2$, i.e. \$2 million, not $0.20 \times 30 = 6$. The fund ends at $210 - 2 = 208$, so \$208 million, and that becomes the new high-water mark. The high-water mark stops the manager being paid twice for the same gains.

**Solution 2.** Net P&L is $1{,}500{,}000 - 300{,}000 = 1{,}200{,}000$. The trader earns $0.30 \times 1{,}200{,}000 = 360{,}000$, i.e. \$360,000. The firm keeps $1{,}200{,}000 - 360{,}000 = 840{,}000$, i.e. \$840,000 (and it has also recovered its \$300,000 of costs).

**Solution 3.** Original: $5{,}000{,}000 \times 0.003 \times 252 = 3{,}780{,}000$, i.e. \$3.78 million a year. New: $10{,}000{,}000 \times 0.002 \times 252 = 5{,}040{,}000$, i.e. \$5.04 million. Profit rises by \$1.26 million (one third), because doubling volume ($\times 2$) outweighs the one-third cut in edge ($\times 2/3$): $2 \times 2/3 = 4/3$. In practice, doubling volume usually also raises costs and adverse selection, so the real gain would be smaller.

**Solution 4.** (a) An **investment bank**: creating a tailored structured product for a client is a structuring and sales job, and the bank hedges the embedded options on its books. (b) An **electronic market maker** (or a bank's electronic options desk): continuous two-sided quoting across many instruments, earning spread on volume. (c) A **hedge fund**: external investors, monthly reporting, a strategy using shorts. (d) An **asset manager**: long-only index tracking at a low fee, at massive scale.

**Solution 5.** Before: $0.004 \times 40{,}000 = 160$, i.e. \$160 million a year. After withdrawals, AUM is $40 \times 0.85 = 34$ billion, and revenue is $0.004 \times 34{,}000 = 136$, i.e. \$136 million — a \$24 million fall. No position lost money; the fund merely lagged its benchmark. The loss comes from clients leaving, which is a business risk: the firm's revenue depends on keeping assets, not on the P&L of its trades directly.

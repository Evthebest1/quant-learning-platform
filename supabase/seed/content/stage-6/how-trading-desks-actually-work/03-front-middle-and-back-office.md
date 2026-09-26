---
title: "Front, Middle and Back Office: How a Trade Flows from Idea to Settlement"
order: 3
est_minutes: 30
---

## Theory

When a trader clicks "buy," the trade is not finished; it has barely started. Before the shares or cash actually change hands, and before the P&L number anyone sees is trustworthy, the trade passes through a chain of teams and systems. Most of the famous trading disasters were not bad market calls — they were failures somewhere in this chain. This lesson follows one trade from idea to settlement.

### Step 1: The three offices

Firms group their people into three "offices." The names are historical (they described where people sat in the building), but the split is about function:

- **Front office**: the people who generate revenue and take risk — traders, PMs, quant researchers, sales, structurers (Lesson 2).
- **Middle office**: the people who check and measure what the front office did — risk management, **product control** (which owns the official P&L), and trade support.
- **Back office**: the people who make the trade physically happen — **operations**, **settlement**, and **reconciliation**.

The central principle is **segregation of duties**: the person who takes the risk must not be the person who confirms, values, or settles it. If a trader could book their own trades, set their own prices, and approve their own settlement, nothing would stop them hiding losses. Several of the largest rogue-trading losses in history happened exactly because one person had access to both the front and back office functions.

![Trade lifecycle across front, middle and back office: execute, book, mark and reconcile, confirm, clear, settle at T+1](/diagrams/stage-6/how-trading-desks-actually-work/03-trade-lifecycle.svg)

### Step 2: Execution — the trade happens

The life of a trade starts in the front office:

1. **Pre-trade checks.** Before an order leaves the firm, automatic controls check it: is it within the trader's limits, is the size plausible, is the price reasonable, is the instrument allowed? (Lesson 6 has numbers.)
2. **Execution.** The order goes to an exchange, to another dealer, or is agreed with a client by phone or chat. The **trade date** (often written $T$) is the day it is agreed.

At this point the firm has a **legally binding agreement** but no shares and no money have moved.

### Step 3: Booking and capture

Next, the trade must be **booked**: recorded in the firm's trading system with every detail — instrument, quantity, price, counterparty, trade date, settlement date, which book (the accounting bucket owned by a desk) it belongs to. Electronic trades are booked automatically; voice trades are often typed in by the trader or a trade assistant.

A booking error is dangerous because every downstream system trusts the booking. Book 100,000 shares instead of 10,000 and the risk system, the P&L, and the hedges all become wrong at once.

### Step 4: Confirmation — do both sides agree?

**Confirmation** is the check that both parties recorded the same trade. For exchange trades this is automatic. For **over-the-counter (OTC)** trades — swaps, many options, bonds traded directly between two firms — operations sends a confirmation to the counterparty and matches it against theirs. Any mismatch (different price, different maturity date, different notional) is a **break** and must be resolved before settlement. Confirmation is done by operations, not by the trader: segregation of duties again.

### Step 5: Clearing — who guarantees the trade?

Between trade date and settlement, each side is exposed to the other failing to pay. **Clearing** handles this. For exchange-traded products and many standardized OTC products, a **central counterparty (CCP)** steps in: it becomes the buyer to every seller and the seller to every buyer. Each firm then faces only the CCP, which protects itself by collecting **margin** (collateral) from everyone, updated every day (see Leverage and Margin). Trades that are not centrally cleared are bilateral: each firm manages its **counterparty risk** directly, usually by exchanging collateral.

### Step 6: Settlement — the actual exchange

**Settlement** is when the asset and the cash actually change hands. It happens on the **settlement date**, quoted as trade date plus some number of business days:

- US equities settle **T+1** (one business day after the trade; this changed from T+2 in 2024).
- Many other equity markets, including most of Europe at the time of writing, settle T+2.
- Most spot FX settles T+2.

Settlement is typically **delivery versus payment (DvP)**: the securities move only if the cash moves, so neither side can end up having paid without receiving. If one side cannot deliver on time, the trade **fails**, and the failing party can face penalties and costs.

### Step 7: Valuation and P&L — the middle office's job

Every evening, each position must be **marked**: given a value. For liquid instruments this is simply the closing price. For illiquid ones (an exotic option, a thinly traded bond) someone must estimate a value, and the trader has an obvious incentive to be generous.

So the middle office runs **independent price verification (IPV)**: product control compares the trader's marks with independent sources (broker quotes, consensus pricing services, recent trades) and adjusts any marks that are off. The difference between the trader's mark and the independent price, multiplied by the position size, is the P&L the adjustment removes (Example 2).

**Product control** then produces the **official daily P&L**, and explains it (Lesson 4). The trader's own estimate — the **flash P&L**, sent within minutes of the close — is compared against the official number. Big unexplained differences are investigated.

### Step 8: Reconciliation — does everything agree with everything?

**Reconciliation** compares records that should match: the firm's positions versus the custodian's (the bank holding the securities), the firm's cash versus the bank statement, the trading system versus the accounting system, the firm's margin calculation versus the CCP's. Any difference is a **break**. Most breaks are small timing issues; occasionally one reveals a genuine error or a fraud. An unresolved break that grows over time is a classic warning sign.

### Step 9: Why a quant should care

It is tempting for a quant to think of all this as "operations stuff." It isn't. Your model's output becomes real only through this chain, and the chain limits what is possible: a strategy that needs to trade an instrument the firm cannot confirm or settle is not a strategy. Quants also build much of the machinery: the pricing models product control uses for IPV, the risk systems, the automated pre-trade checks, and the reconciliation tools. And when something goes wrong, understanding where in the chain it went wrong is how you fix it.

## Examples

### Example 1: Following one trade

On Thursday, a fund buys 20,000 shares of a US stock at \$48.25, paying a commission of 0.5 cents per share.

- **Execution** (Thursday, $T$): order passes pre-trade checks, fills on an exchange.
- **Booking**: the execution system books 20,000 shares at 48.25 to the fund's "US equity stat-arb" book.
- **Confirmation**: the broker's execution report matches the booking.
- **Clearing**: the trade clears through the US equity CCP.
- **Settlement**: US equities settle T+1, so on Friday the fund pays cash and receives shares.

Cash due on settlement: $20{,}000 \times 48.25 = 965{,}000$ for the shares plus $20{,}000 \times 0.005 = 100$ of commission, so \$965,100 in total.

### Example 2: An IPV adjustment

A trader holds \$20 million face value of an illiquid corporate bond and marks it at 101.50 (per 100 of face). Product control collects broker quotes and a pricing service, and concludes the fair mid is 101.10.

The mark is too high by $101.50 - 101.10 = 0.40$ points per 100 of face. The adjustment is

$$\frac{0.40}{100} \times 20{,}000{,}000 = 80{,}000$$

so the desk's official P&L is reduced by \$80,000. If the trader argues the bond really is worth 101.50, they must show evidence — for example, a recent trade at that level. Without it, the independent price wins.

### Example 3: A reconciliation break

The fund's trading system shows 150,000 shares of a stock. The custodian shows 135,000. The break is 15,000 shares. Operations investigates and finds a sale of 15,000 shares booked in the trading system on Monday that never settled because the counterparty's details were wrong: the trade **failed**.

Until fixed, the fund's risk system believes it has sold shares it actually still holds. If the stock falls 4% at \$60 a share, the risk system misses a loss of $15{,}000 \times 60 \times 0.04 = 36{,}000$, i.e. \$36,000. Small breaks can hide real risk, which is why they are chased every day.

## Problems

**Problem 1.** Classify each as front, middle or back office: (a) matching a swap confirmation with the counterparty; (b) deciding the hedge for a new options position; (c) comparing the desk's marks with broker quotes; (d) instructing the custodian to deliver shares; (e) setting a desk's VaR limit.

**Problem 2.** A trade is executed on a Thursday. Ignoring holidays, on what day does it settle if it is (a) a US equity trade, (b) a trade in a market that settles T+2? What if the trade happens on a Friday?

**Problem 3.** A desk marks an illiquid option position of 2,000 contracts at \$4.80 each (per-contract value, including the contract multiplier). Independent verification finds a fair value of \$4.35. What is the IPV adjustment to the desk's P&L?

**Problem 4.** A trader asks to be given access to amend trade bookings in the settlement system "to save time when operations is slow." What is wrong with this request? Refer to a specific risk.

**Problem 5.** The trader's flash P&L for the day was +\$250,000. Product control's official P&L is +\$110,000. List three possible reasons for the difference, and say which one should worry the desk head most.

## Solutions

**Solution 1.** (a) Back office (operations/confirmations). (b) Front office (trader). (c) Middle office (product control, IPV). (d) Back office (settlement). (e) Middle office (independent risk management).

**Solution 2.** From Thursday: (a) T+1 settles Friday; (b) T+2 skips the weekend and settles Monday. From Friday: (a) T+1 settles Monday; (b) T+2 settles Tuesday. Settlement counts business days, not calendar days.

**Solution 3.** The overstatement per contract is $4.80 - 4.35 = 0.45$ dollars. The adjustment is $2{,}000 \times 0.45 = 900$, so the desk's P&L is reduced by \$900.

**Solution 4.** It breaks **segregation of duties**. A person who takes trading risk and can also alter bookings or settlement instructions can hide losing trades, create fictitious offsetting trades, or delay the recognition of losses — exactly the pattern behind several large rogue-trading losses. The right fix for slow operations is more operations capacity, not trader access to back-office systems.

**Solution 5.** Possible reasons: (1) **IPV adjustments** — product control marked some illiquid positions lower than the trader did; (2) **timing** — the trader used prices from slightly before the official close, and the market moved in the final minutes; (3) **booking errors or missing trades** — a trade the trader counted was not booked, or was booked wrong. Also possible: fees and funding charges the trader left out. The most worrying is repeated large IPV adjustments in the same direction: that suggests the trader systematically over-marks positions, which is a control problem (and in the worst case, deliberate concealment of losses). A one-off timing gap is harmless.

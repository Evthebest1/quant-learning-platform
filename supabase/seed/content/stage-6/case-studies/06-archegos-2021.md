---
title: "Archegos (2021): Total Return Swaps, Hidden Leverage and Prime Brokers"
order: 6
est_minutes: 35
---

## Theory

In the last week of March 2021, a private investment firm most people had never heard of defaulted on its obligations to some of the world's largest banks, which together lost more than \$10 billion. The firm, Archegos Capital Management, had built enormous, concentrated stock positions using borrowed money — but almost none of it was visible, not to the market and not even to the banks that lent to it, each of which saw only its own slice. This final case study ties together leverage, concentration, liquidity, and the structure of the prime brokerage business.

### Step 1: Who Archegos was

Archegos was the **family office** of Bill Hwang. A family office manages the money of one wealthy family rather than outside investors, and in the US that meant it was exempt from registering as an investment adviser and from many of the disclosure requirements that apply to hedge funds. Hwang had previously run a hedge fund, Tiger Asia, which in 2012 settled insider-trading charges with the SEC and pleaded guilty to a criminal wire fraud charge; he then converted it into a family office.

Archegos ran a very concentrated long-biased portfolio: a small number of stocks, including ViacomCBS, Discovery, and several China-based companies listed in the US such as Baidu and Tencent Music. According to US prosecutors, its capital grew from roughly \$1.5 billion in early 2020 to roughly \$35 billion a year later, while its total positions reached well over \$100 billion — reportedly around \$160 billion at the peak.

### Step 2: The tool — the total return swap

Archegos held most of these positions not as shares but through **total return swaps (TRS)** (see Swaps and Other Derivatives: An Overview). A TRS on a stock works like this:

- The client (Archegos) and a bank agree on a **notional** amount, say \$100 million of a stock.
- The bank pays the client the stock's **total return** — price changes plus dividends — on that notional. If the stock falls, the client pays the bank the loss.
- The client pays the bank a **financing rate** (a benchmark interest rate plus a spread) on the notional.
- The client posts **initial margin** (collateral) — say 20% of notional — and settles daily gains and losses through **variation margin**.

Economically, the client owns the stock bought with borrowed money: a 20% margin means 5x leverage. The bank, meanwhile, does not want the stock's risk, so it **hedges** by buying the actual shares. The bank's position is: long the shares, short the swap to the client. It is exposed only if the client fails to pay.

Banks offering this service — financing, lending securities, and executing trades for hedge funds and similar clients — are called **prime brokers**.

### Step 3: Why swaps made the leverage hidden

Swaps had two properties that Archegos exploited.

1. **No public disclosure.** In the US, an investor who owns more than 5% of a company's shares must generally disclose it publicly. Cash-settled swaps generally did not count as ownership for these rules, because the client never holds the shares — the banks do. So Archegos could control economic exposure to very large fractions of some companies without the market knowing.
2. **Fragmentation across banks.** Archegos used at least half a dozen prime brokers. Each bank knew its own swaps with Archegos, but not the others'. A bank that held a position equal to, say, 8% of a company's shares might think it was dealing with a large but manageable client. In reality, across all banks, Archegos was exposed to a far larger fraction of the company (Example 2). According to later reporting and prosecutors, Archegos also misled banks about the size and concentration of its other positions.

Because the banks' hedges were real share purchases, Archegos's growing positions also pushed up the prices of the stocks it owned, raising the value of its collateral and letting it borrow more — a loop that works in reverse just as powerfully.

![Five banks each see 48 million shares, but together Archegos holds 240 million, 40% of the company](/diagrams/stage-6/case-studies/06-archegos-partial-views.svg)

### Step 4: The trigger

In March 2021, ViacomCBS, one of Archegos's largest positions, had risen sharply over the preceding months. On March 22, the company announced a roughly \$3 billion offering of new stock and convertible securities, a sensible move for a company whose share price was high. The new supply and the announcement pushed the price down sharply over the following days, and several of Archegos's other holdings fell too.

For a concentrated, leveraged portfolio, that was enough. Losses exceeded Archegos's ability to meet margin calls.

### Step 5: The unwind — a race to the exit

Every bank now held a large block of shares (its hedges) with a client that could not pay. If the client defaults, the bank seizes the collateral and sells the hedge shares; its loss is whatever the shares fetch below the level covered by the margin.

On March 25, the banks discussed an orderly, coordinated wind-down, in which they would sell gradually so as not to crash the prices. They did not reach an agreement. On Friday, March 26, some banks — notably Goldman Sachs and Morgan Stanley — sold very large blocks of the affected stocks early, and the prices of those stocks fell steeply. Banks that sold later sold into a market already flooded by the earlier sellers.

This is a **first-mover game** (Example 3): each bank is better off selling first, but the race makes the total loss larger than an orderly unwind would have. It is the same fire-sale logic as LTCM and The Quant Quake, now between the lenders instead of the borrowers.

![Price falling as banks sell in turn: the first sells near 56, the last averages 42, below the 48 margin line, losing 180 million](/diagrams/stage-6/case-studies/06-archegos-race-to-sell.svg)

### Step 6: The aftermath

The losses were concentrated among the slower banks. Credit Suisse lost roughly \$5.5 billion and Nomura roughly \$2.9 billion; Morgan Stanley and UBS reported smaller losses of roughly \$0.9 billion and \$0.8 billion. Goldman Sachs, Deutsche Bank and Wells Fargo said they had no material losses. The total exceeded \$10 billion.

An independent report commissioned by Credit Suisse found serious risk-management failures: the bank had been warned repeatedly that Archegos's positions exceeded its limits, and its margin terms had not increased as the positions grew more concentrated. The loss was one of a series of blows that preceded Credit Suisse's emergency takeover by UBS in 2023.

In 2022 US prosecutors charged Hwang with fraud and market manipulation; he was convicted in 2024 and sentenced to 18 years in prison. Regulators also began work on rules requiring disclosure of large swap positions.

### Step 7: The quant lessons

- **Leverage plus concentration plus illiquidity is the dangerous combination.** 5x leverage on a diversified portfolio of liquid stocks is survivable; 5x on a handful of stocks where you hold a large share of the float is not, because you cannot exit without crushing the price (see Liquidity Risk and Market Impact Models: Temporary, Permanent, and the Square-Root Law).
- **Margin must scale with concentration and liquidity.** A flat margin percentage treats a position worth 40 days of trading the same as one worth 40 minutes. It should grow with position size relative to volume (Problem 5).
- **Your counterparty's total exposure is your risk**, even if you only see your piece. A prime broker must ask what a client holds elsewhere, and treat vague answers as a warning.
- **In a default, speed matters.** The banks that moved first lost little. The general lesson — be prepared to act first in a crowded exit — is exactly what makes crowded exits so violent.
- **Hidden leverage is still leverage.** As in LTCM and the Quant Quake, the risk that mattered did not appear in any single institution's numbers; it appeared in the system as a whole.

## Examples

All numbers below are **stylized and illustrative**, not Archegos's actual positions.

### Example 1: The economics of a total return swap

A client enters a swap on \$100 million notional of a stock that pays no dividends, posting 20\% initial margin (\$20 million). The financing rate is 1.5% a year.

**Stock rises 10% over three months.** The client receives $0.10 \times 100 = 10$ million dollars and pays financing of $100 \times 0.015 \times 0.25 = 0.375$ million dollars. Net gain: $9.625$ million dollars, a return of $9.625/20 \approx 48\%$ on the margin posted — the 5x leverage at work.

**Stock falls 25% in a sudden gap.** The client owes $0.25 \times 100 = 25$ million dollars. The bank holds \$20 million of margin. If the client cannot pay, the bank keeps the margin, sells its hedge shares at the lower price, and is left with a loss of about $25 - 20 = 5$ million dollars (plus any further fall while it sells). The 20% margin protected the bank only against moves up to 20%.

### Example 2: One client, five partial views

A company has 600 million shares outstanding and trades 10 million shares a day. A client holds swaps equivalent to 48 million shares at each of five banks.

- **What each bank sees:** 48 million shares, $48/600 = 8\%$ of the company, $48/10 = 4.8$ days of average volume.
- **The reality:** $5 \times 48 = 240$ million shares, $40\%$ of the company, $24$ days of average volume.

Using the square-root law from Market Impact Models, impact $\approx \sigma \sqrt{Q/V}$ with daily volatility $\sigma = 3\%$:

- one bank's block: $0.03 \times \sqrt{4.8} \approx 6.6\%$;
- all blocks together: $0.03 \times \sqrt{24} \approx 14.7\%$ — and in practice, far worse when everyone sells on the same day.

Each bank's own risk model, applied to its own slice, understates the true liquidation cost by a factor of about $\sqrt{5} \approx 2.2$ even in this simple model.

### Example 3: The race to sell

Three banks each hold 30 million hedge shares of a stock at \$60 for the same defaulted client. Each million shares sold pushes the price down by 0.4\% of \$60, i.e. \$0.24. Each bank's margin covers a fall to \$48 (20%). They sell one after another:

- **Bank A** sells first: price goes from 60 to $60 - 30 \times 0.24 = 52.8$; average price $(60 + 52.8)/2 = 56.4$. No loss beyond margin.
- **Bank B** sells next: 52.8 to 45.6; average 49.2. Still above 48, no loss.
- **Bank C** sells last: 45.6 to 38.4; average 42.0. Loss beyond margin: $(48 - 42) \times 30 = 180$ million dollars.

The three banks' total proceeds are the same whatever the order; only the **distribution** of losses depends on who moves first. That is why nobody wants to wait — and why a coordinated, slower sale over several days (lower impact per day, as in Optimal Execution: The Almgren-Chriss Model) would have been better for the group but was hard to agree on.

## Problems

**Problem 1.** A client enters a total return swap on \$50 million of a non-dividend stock, posting 15% initial margin, paying 2% a year financing. (a) Over six months the stock rises 10%. Compute the client's net P&L and its return on margin. (b) Instead, the stock gaps down 30% and the client defaults. Ignoring financing, what is the bank's loss after keeping the margin?

**Problem 2.** (a) What leverage does a 15% initial margin allow? A 25% margin? (b) For each, what price fall exhausts the margin? (c) A prime broker applies 15% to all clients. Why is this inappropriate for a client holding a large share of a thinly traded stock?

**Problem 3.** A company has 400 million shares outstanding and average daily volume of 5 million shares. A client holds swaps equivalent to 40 million shares at each of four banks. (a) What fraction of the company and how many days of volume does each bank see? (b) What is the true total? (c) If sales are limited to 20% of daily volume, how long does each bank's position take to sell alone, and how long does the total take?

**Problem 4.** Two banks each hold 20 million hedge shares at \$100 for a defaulted client. Each million shares sold lowers the price by \$1. Margin covers a fall to \$75. (a) If Bank A sells all its shares first and Bank B second, compute each bank's average sale price and any loss beyond margin. (b) If they alternate in small equal pieces so both receive the same average price, what is that price and does either lose money? (c) Why might they still fail to cooperate?

**Problem 5.** Using impact $\approx \sigma\sqrt{Q/V}$ with $\sigma = 2.5\%$, compute the estimated impact of selling one bank's position and the whole position from Problem 3. How should a margin model use this?

**Problem 6.** You are the head of risk at a prime broker. Describe four controls that would have limited your loss from a client like Archegos.

## Solutions

**Solution 1.** (a) Price gain $= 0.10 \times 50 = 5$ million dollars; financing $= 50 \times 0.02 \times 0.5 = 0.5$ million dollars; net P&L $= 4.5$ million dollars. Margin posted $= 0.15 \times 50 = 7.5$ million dollars, so the return is $4.5/7.5 = 60\%$. (b) The loss on the position is $0.30 \times 50 = 15$ million dollars; after keeping the 7.5 million dollars of margin, the bank loses $15 - 7.5 = 7.5$ million dollars.

**Solution 2.** (a) Leverage $= 1/\text{margin}$: $1/0.15 \approx 6.7$x and $1/0.25 = 4$x. (b) A 15% fall and a 25% fall respectively. (c) A flat margin assumes the bank can sell the hedge quickly near the current price. For a large share of a thinly traded stock, selling takes weeks and moves the price a lot, so the realized loss in a default can far exceed 15% even if the stock's normal daily volatility is modest. Margin should rise with position size relative to volume and with concentration in few names.

**Solution 3.** (a) Each bank: $40/400 = 10\%$ of the company, $40/5 = 8$ days of volume. (b) Total: $160$ million shares, $40\%$ of the company, $32$ days of volume. (c) At 20% of daily volume, 1 million shares a day: each bank alone needs $40$ trading days; the total needs $160$ trading days — about eight months — if the banks don't simply dump the shares at once.

**Solution 4.** (a) Bank A: price 100 to 80, average 90; no loss (90 > 75). Bank B: price 80 to 60, average 70; loss $(75 - 70) \times 20 = 100$ million dollars. (b) Total proceeds are the same: the price falls from 100 to 60 over 40 million shares, average 80. Each bank gets 80, above 75, so **neither** loses money beyond the margin. (c) It is a prisoner's dilemma: whatever the other does, each bank is better off selling first — if B waits politely and A doesn't, B takes the whole loss. Without trust, a binding agreement, or a coordinator, both race to sell.

**Solution 5.** One bank: $Q/V = 8$, impact $\approx 0.025 \times \sqrt{8} \approx 7.1\%$. Whole position: $Q/V = 32$, impact $\approx 0.025 \times \sqrt{32} \approx 14.1\%$. A margin model should add a **liquidation-cost add-on** that grows with $\sqrt{Q/V}$, estimated on the client's **total** exposure where known (or conservatively assumed large where not), on top of the usual volatility-based margin — the liquidity-adjusted idea from Liquidity Risk.

**Solution 6.** Any four of: (i) **Concentration- and liquidity-dependent margin**: higher margin as a position grows relative to shares outstanding and daily volume; (ii) **dynamic margin** that is reset as positions grow, rather than fixed at onboarding; (iii) **demand transparency** about the client's positions at other banks, and treat refusal or vague answers as a reason to cut exposure; (iv) **hard limits** on exposure to a single client and a single stock, with escalation when they are breached — not repeated waivers; (v) **stress tests** of the client's portfolio under large moves in its top holdings combined with the cost of liquidating the hedges; (vi) **contractual rights** to raise margin or terminate quickly, and a pre-planned default-management playbook so the bank can act without delay.

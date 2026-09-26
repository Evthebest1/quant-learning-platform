---
title: "Blockchains and Crypto Assets: What a Trader Actually Needs"
order: 1
est_minutes: 30
---

## Theory

Most introductions to crypto start with ideology or with cryptography. A trader needs neither in depth. What a trader needs is to know what a blockchain *does* to the three things every trade depends on: **settlement** (when does ownership actually change hands?), **custody** (who holds the asset, and who can lose it?), and **the instrument itself** (what exactly are you long?). This lesson builds those three answers one step at a time, then looks at the three instruments that dominate crypto trading: bitcoin, ether, and stablecoins.

### Step 1: A blockchain is a shared ledger that nobody owns

Start with something familiar. In the Clearing and Settlement lesson of Stage 2 Market Microstructure, a stock trade was matched on an exchange, then a clearing house stood in the middle, and a central securities depository updated its books a day or two later. There is always one trusted record-keeper whose database is the truth.

A **blockchain** replaces that single record-keeper with a **ledger** (a list of balances and transfers) that thousands of independent computers keep copies of. New transactions are grouped into a **block**; each block contains a cryptographic fingerprint (a **hash**) of the previous block, so the blocks form a chain. Changing an old transaction would change its block's hash, which would break every later block. That is what makes history hard to rewrite.

Who decides which block comes next? A **consensus mechanism**:

- **Proof of work** (Bitcoin): participants called **miners** burn electricity racing to solve a computational puzzle. The winner proposes the next block. Rewriting history means redoing all that work faster than everyone else.
- **Proof of stake** (Ethereum): participants called **validators** lock up (stake) the chain's native coin as collateral. They are chosen to propose and vote on blocks, and they lose part of their stake if they cheat.

For a trader, the key point is not the mechanism but its output: an ordering of transactions that becomes, after some time, practically irreversible.

![Three blocks, each storing the hash of the previous one, so editing an old block breaks every later link](/diagrams/stage-5/crypto-defi-and-new-market-structures/01-hash-chain.svg)

### Step 2: Settlement becomes a probability, then a certainty

In traditional markets, settlement is a legal event on a fixed schedule (T+1 or T+2, depending on the market). On a blockchain, a transfer is **settled** once it is in a block that is very unlikely to be reversed. How unlikely? On a proof-of-work chain, an attacker who controls a fraction $q$ of total mining power (honest miners have $p = 1 - q$) and is $z$ blocks behind is in a race that is exactly a biased random walk (Random Walks, Stage 3 Stochastic Processes). The gambler's-ruin result from Markov Property and Martingales says the probability the attacker *ever* catches up is

$$P(\text{catch up}) = \left(\frac{q}{p}\right)^{z}, \qquad q < p$$

A simple number first: an attacker with 10% of the power, 6 blocks behind, catches up with probability $(0.1/0.9)^6 \approx 1.9 \times 10^{-6}$. That is why exchanges wait for several **confirmations** (blocks built on top of yours) before crediting a deposit. On proof-of-stake chains, the protocol additionally declares blocks **final** after a checkpoint vote; reverting a finalized block would require the attacker to destroy a huge amount of staked collateral.

What this means for a trader: settlement is fast (minutes, not days) and **atomic**, meaning a single transaction can move asset A one way and asset B the other way, and either both legs happen or neither does. Delivery-versus-payment is built in. But deposits to an exchange are *not* instant, which matters enormously for arbitrage, as the next lesson shows.

### Step 3: Custody means controlling a private key

On a blockchain, an **address** is an account, and whoever holds the matching **private key** (a secret number) can sign transactions that move its funds. There is no password reset and no bank to call. Three custody models follow:

- **Self-custody**: you hold the key. No counterparty risk, but full operational risk: lose the key and the funds are gone; leak it and they are stolen.
- **Exchange custody**: you deposit to an exchange; it holds the keys, and your "balance" is an IOU in its internal database. This is convenient and fast to trade, but you are now an unsecured creditor of the exchange.
- **Institutional custodians**: specialist firms hold keys in hardened setups (hardware security modules, multi-party signing, where several independent parties must each approve a transfer).

A fund's crypto desk usually mixes these: most assets with a custodian, working balances on exchanges, and strict limits on how much sits on any single venue. Quantifying that exchange exposure is a Lesson 2 topic.

### Step 4: Tokens are balances inside a program

Some chains, Ethereum being the largest, run **smart contracts**: programs stored on the chain that anyone can call and that execute exactly as written. A **token** is just a smart contract that keeps a table of balances and a `transfer` function. A common interface standard (on Ethereum, **ERC-20**) means every exchange, wallet, and other contract can handle any token the same way.

Two practical details trip up new quants:

- **Integer units.** Balances are stored as integers with a fixed number of **decimals**. Ether uses 18: one ETH is $10^{18}$ **wei**. Many dollar stablecoins use 6. A raw balance of 2500000 in a 6-decimal token means 2.5 tokens. Mixing up decimals is a classic data-pipeline bug.
- **Transaction fees (gas).** Every operation costs **gas**, a unit of computation. The fee is gas used times the gas price, paid in the chain's native coin. A plain ETH transfer uses 21,000 gas; at a gas price of 20 **gwei** ($1\ \text{gwei} = 10^{-9}$ ETH) the fee is $21000 \times 20 = 420000$ gwei, or 0.00042 ETH. Complex DeFi transactions use many times more gas, so fees are a real trading cost, and they spike when the network is busy.

### Step 5: The three instruments that matter most

**Bitcoin (BTC)** is the native coin of the Bitcoin chain. Its issuance schedule is fixed by the protocol: new coins are created as block rewards that halve roughly every four years, capping supply at 21 million. There are no cash flows; nothing anchors its price except supply and demand, which is part of why its volatility is high. As a trading instrument it is the deepest and most liquid in crypto.

**Ether (ETH)** is the native coin of Ethereum. Unlike BTC it has a *use*: it pays gas. Staked ETH also earns a protocol yield, so ETH has a rough analogue of a dividend or carry, which matters when pricing ETH futures (the cost-of-carry logic from Stage 2 No-Arbitrage and Pricing Logic applies, with the staking yield playing the role of a dividend yield).

**Stablecoins** are tokens designed to stay worth one unit of a fiat currency, usually one US dollar. They are the cash leg of almost all crypto trading: pairs are quoted as BTC/USDT or ETH/USDC rather than against bank dollars. A stablecoin is only as good as whatever keeps it at 1, and Lesson 6 is entirely about that.

### Step 6: What changes, and what doesn't, for a quant

What stays the same: order books, spreads, market impact, volatility, no-arbitrage. Everything from Stages 2 and 3 applies.

What is new:

- Markets trade **24/7**, including weekends and holidays.
- The same asset trades on dozens of venues with no consolidated tape.
- Custody and venue failure are first-order risks, not footnotes.
- Some markets (Lessons 4 to 7) are not order books at all but smart contracts whose rules are public code. You can read the exact pricing function and simulate it, which is unusually quant-friendly.
- The ordering of transactions inside a block is itself contested and valuable (Lesson 7).

## Examples

### Example 1: How many confirmations?

An exchange wants the probability that an attacker with 30% of hash power reverses a deposit to be below 1%. Using $(q/p)^z$ with $q/p = 0.3/0.7 \approx 0.4286$:

```python
import numpy as np

q = np.array([0.10, 0.20, 0.30, 0.40])   # attacker's share of hash power
p = 1 - q
for z in [1, 3, 6]:
    prob = (q / p) ** z                   # chance of ever catching up from z blocks behind
    print(f"z={z}: " + "  ".join(f"q={qi:.1f}->{pi:.2e}" for qi, pi in zip(q, prob)))
```

```
z=1: q=0.1->1.11e-01  q=0.2->2.50e-01  q=0.3->4.29e-01  q=0.4->6.67e-01
z=3: q=0.1->1.37e-03  q=0.2->1.56e-02  q=0.3->7.87e-02  q=0.4->2.96e-01
z=6: q=0.1->1.88e-06  q=0.2->2.44e-04  q=0.3->6.20e-03  q=0.4->8.78e-02
```

At $q = 0.3$, 3 blocks gives about 7.9% (too high) and 6 blocks gives about 0.62% (acceptable). Solving exactly: $z > \ln(0.01)/\ln(0.4286) \approx 5.44$, so 6 confirmations. Notice how fast safety deteriorates as $q$ approaches 0.5: at $q = 0.4$, even 6 blocks leaves an 8.8% chance. This simple model ignores the attacker's head start while the honest chain is being built, so real exchanges add a margin on top.

*Why this matters on a desk:* the confirmation count is dead time during which your deposited coins cannot be traded. It sets how quickly you can move inventory between venues.

![Probability an attacker ever catches up vs confirmations, on a log scale, for attacker shares of 0.1, 0.3 and 0.4](/diagrams/stage-5/crypto-defi-and-new-market-structures/01-confirmations.svg)

### Example 2: Reading raw token balances

A data feed reports a wallet's raw balances: ETH 3250000000000000000 and a 6-decimal stablecoin 1500000000. Converting: $3.25 \times 10^{18} / 10^{18} = 3.25$ ETH, and $1.5 \times 10^{9} / 10^{6} = 1500$ stablecoins. If you had wrongly applied 18 decimals to the stablecoin you would record $1.5 \times 10^{-9}$ tokens, and a position report would show the wallet as essentially empty.

### Example 3: Fees as a percentage of trade size

A swap on a decentralized exchange uses 150,000 gas at a gas price of 30 gwei. Fee: $150000 \times 30 = 4.5 \times 10^{6}$ gwei $= 0.0045$ ETH. If ETH is worth 2,000 dollars, that is \$9. On a \$500 trade the fee is 1.8% of notional; on a \$500,000 trade it is 0.0018%. Gas is a fixed cost per transaction, so on-chain trading strongly favors larger trades, the opposite of a percentage commission.

## Problems

**Problem 1.** An attacker controls 25% of mining power. Compute the probability of catching up from 1, 2 and 4 blocks behind using $(q/p)^z$. What is the smallest $z$ that pushes the probability below 0.1%?

**Problem 2.** A plain transfer uses 21,000 gas. During a busy period the gas price is 150 gwei. What is the fee in ETH? If ETH is worth 3,000 dollars, what is the fee in dollars?

**Problem 3.** A token with 8 decimals shows a raw balance of 1234500000. How many tokens is that? What raw integer represents 0.0001 tokens?

**Problem 4.** Explain the difference between "atomic settlement" on a blockchain and "delivery versus payment" in a traditional settlement system. Why does atomicity remove a specific risk that a T+2 system has to manage?

**Problem 5.** A fund keeps its crypto either with an institutional custodian or on exchanges. List one risk that is larger in each setup, and explain why a trading desk cannot simply keep everything with the custodian.

## Solutions

**Solution 1.** $q/p = 0.25/0.75 = 1/3$. For $z = 1$: $1/3 \approx 0.333$. For $z = 2$: $1/9 \approx 0.111$. For $z = 4$: $1/81 \approx 0.0123$. We need $(1/3)^z < 0.001$, i.e. $z > \ln(0.001)/\ln(1/3) = 6.908/1.0986 \approx 6.29$, so $z = 7$. Check: $(1/3)^7 = 1/2187 \approx 0.00046$.

**Solution 2.** Fee $= 21000 \times 150 = 3.15 \times 10^{6}$ gwei $= 0.00315$ ETH. In dollars: $0.00315 \times 3000 = 9.45$, i.e. \$9.45 for a simple transfer. Busy periods can make small on-chain trades uneconomic.

**Solution 3.** $1234500000 / 10^{8} = 12.345$ tokens. For 0.0001 tokens: $0.0001 \times 10^{8} = 10^{4}$, so the raw integer is 10000.

**Solution 4.** Delivery versus payment (DvP) in traditional markets is a process: a settlement system checks that both the security and the cash are available and then moves them together on the settlement date, and until then each side has counterparty exposure (the other side may fail before settlement, so you face replacement cost). On a blockchain, a single transaction can contain both transfers, and the protocol executes all of it or none of it at the moment it is included in a block. There is no window between trade and settlement during which one leg can happen without the other, so **principal risk** (delivering your asset and not receiving payment) disappears for on-chain swaps. What remains is the risk that the block is reorganized, which confirmations and finality control.

**Solution 5.** With a custodian, the larger risks are operational delay (moving funds out takes approvals and time) and dependence on the custodian's own security. On exchanges, the larger risk is counterparty risk: if the exchange fails or freezes withdrawals, the fund is an unsecured creditor. A desk cannot keep everything with the custodian because trading requires balances already sitting on the venue: an arbitrage opportunity lasting seconds cannot wait for a custodian withdrawal plus several block confirmations. The practical answer is to keep working balances on exchanges sized to trading needs, capped per venue, and to sweep excess back to custody regularly.

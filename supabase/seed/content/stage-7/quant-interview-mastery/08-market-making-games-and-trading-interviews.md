---
title: "Market Making Games and Trading Interviews"
order: 8
est_minutes: 40
---

## Theory

Trader interviews at market makers almost always include a live game. The interviewer says "make me a market on..." and then trades against you, reveals information, and watches how you react. The game compresses the real job into ten minutes: estimate a fair value, quote a price you're willing to trade on both sides, notice what the other side's behaviour tells you, and manage the position you end up with. This lesson teaches you to play it well. The real-world version is covered in Stage 4's Market Making Mechanics module; here we focus on the interview format.

### Step 1: What "make me a market" means

A **market** is two prices:

- the **bid**: the price at which you're willing to **buy**,
- the **offer** (or **ask**): the price at which you're willing to **sell**.

You say it as "bid at offer", for example "6.5 at 7.5", meaning you'll buy at 6.5 and sell at 7.5. The difference, 1.0, is the **width** or **spread**. The midpoint, 7, is where you think fair value is. You can also state **size**: "6.5 at 7.5, 10 up" means you'll trade up to 10 contracts on either side.

The contract is usually simple: "a contract that pays the sum of two dice", or "a contract that pays the number of countries in Africa". After you quote, the interviewer can buy from you at your offer, sell to you at your bid, or do nothing.

### Step 2: Start from fair value

Your midpoint should be your best estimate of the contract's expected payoff: the tools from Lessons 3 to 6. For "the sum of two dice", fair value is $3.5 + 3.5 = 7$. For something you can't compute ("the number of countries in Africa"), use a Fermi estimate (Lesson 7) and be honest that your uncertainty is larger.

Say your fair value out loud before quoting. It shows the interviewer your reasoning and gives them something to probe.

### Step 3: Choose the width from your uncertainty

The width is your protection against being wrong. Two forces set it:

- **Too wide is useless.** "2 at 12" on two dice is safe but nobody would trade with you, and interviewers will say so. A market maker earns money only when people trade.
- **Too tight is dangerous.** If your fair value might be off, a tight market lets a better-informed counterparty pick you off.

A practical rule: the more uncertain the fair value, the wider the market. On a fully known quantity (two fair dice, with no hidden information) you can be tight: "6.8 at 7.2". On a trivia quantity where you might be off by 20%, quote something like fair value plus or minus 10% to 20%, and tighten as you learn.

Also consider the **spread of outcomes**, not just your uncertainty about the mean. If you'll hold the position to settlement, a contract with a huge standard deviation (like the product of two dice, standard deviation about 9) carries more risk per contract than one with a small standard deviation, so you might quote smaller size or wider.

### Step 4: The trade itself is information (adverse selection)

When someone trades with you, ask **why**. If they buy at your offer, either they think the contract is worth more than your offer, or they're trading for some other reason (maybe they're testing you). This is **adverse selection**: the trades you get are biased towards the ones that are bad for you. Stage 4's The Spread and Adverse Selection lesson covers the real-world version.

In an interview, the interviewer often has information you don't, or will reveal some later. So after each trade:

1. **Update your fair value** in the direction of their trade. If they bought, your fair value should rise, at least a little.
2. **Requote** with the new midpoint.
3. **Ask yourself how informed they are.** If the game says the interviewer has seen one of the dice, a buy is strong evidence the die is high.

Number first. You quote "6.5 at 7.5" on two dice. The interviewer, who has seen one die, buys. If they buy only when their die shows 4 or more, the expected sum given a buy is $E[\text{die} \mid \ge 4] + 3.5 = 5 + 3.5 = 8.5$. You sold at 7.5 something worth 8.5 on average. Moving your market up to around "8 at 9" is the right reaction.

### Step 5: Inventory and skewing

After several trades you hold a **position** (also called **inventory**): long if you've net bought, short if you've net sold. Inventory is risk: a long position loses if the outcome is low.

To reduce inventory, **skew** your market: shift both prices in the direction that encourages the trade you want. If you're long and want to sell, lower both your bid and offer. Your offer becomes more attractive to buyers, and your bid less attractive to sellers. Skewing is how market makers manage risk without refusing to quote (Stage 4's Quoting and Skewing).

### Step 6: Keep a running P&L

Interviewers often ask "what's your position and expected P&L?". Track both:

- Position: net contracts (buys minus sells).
- Expected P&L: for each trade, (fair value minus price paid) times contracts bought, or (price received minus fair value) times contracts sold, using your **current** fair value.

Number first. You sold 10 at 7.5 when fair value was 7: expected P&L $10 \times (7.5 - 7) = +5$. If new information moves fair value to 8.5, the same trade now has expected P&L $10 \times (7.5 - 8.5) = -10$. Expected P&L changes as your information changes; that's the point.

### Step 7: Betting games and sizing

A variation: "I'll offer you bets on this game. How much do you want to bet?". The answer has two parts: whether the bet has positive expected value (Lesson 4), and how much of your bankroll to risk. Positive expected value is not enough; betting too big can ruin you (Lesson 5's gambler's ruin). The Kelly criterion from Stage 4's Position Sizing and Kelly gives the growth-optimal fraction; for an even-money bet won with probability $p$ it's $2p - 1$. Interviewers mostly want to see that you size down when the edge is small or the outcome is noisy.

### Step 8: Etiquette and communication

- **Answer quickly** with a sensible market, then refine. A market in 5 seconds beats a perfect market in 60.
- **Be consistent.** If you said fair value is 7, don't quote "7.5 at 8.5" without explaining why.
- **State size** when it matters, and don't be afraid to quote smaller size when you're unsure.
- **Don't get emotional** about losing trades. The interviewer is often trying to make you lose to see how you react. Update, requote, keep going.
- **Think about the other side.** "Why is this person trading with me?" is the most important question in trading.

## Examples

### Example 1: The sum of two dice

Interviewer: "Make me a market on the sum of two dice."

**Model thought process.** "Fair value is 7. The dice are fair and nobody has seen them, so there's no information asymmetry and I can be fairly tight: 6.5 at 7.5, 10 up."

Interviewer buys 10 at 7.5. "They could just be testing me, since nobody has information. My fair value stays 7, and I'm short 10 with expected P&L $10 \times 0.5 = +5$. I'd skew slightly up to encourage selling to me: 6.7 at 7.7."

![Distribution of the sum of two dice peaking at 7, with the quote 6.5 bid and 7.5 ask straddling fair value](/diagrams/stage-7/quant-interview-mastery/08-dice-sum-market.svg)

### Example 2: A revealed card

Interviewer: "I'll draw three cards without replacement from ten cards numbered 1 to 10. Make me a market on their sum." Then: "The first card is a 10."

**Model thought process.** "Each card has expected value $5.5$, so by linearity fair value is $3 \times 5.5 = 16.5$. Quote 15.5 at 17.5, wide because the sum has a big range (6 to 27). After the 10 is revealed, the other two are drawn from 1 to 9, each with expected value 5, so fair value becomes $10 + 5 + 5 = 20$. New market: 19 at 21." Notice the remaining cards' mean dropped from 5.5 to 5, because a high card was removed. Candidates who just add $10 + 2 \times 5.5 = 21$ miss that.

### Example 3: A trivia market

Interviewer: "Make me a market on the number of US states whose names start with the letter M."

**Model thought process.** "I can recall some: Maine, Maryland, Massachusetts, Michigan, Minnesota, Mississippi, Missouri, Montana. That's 8 and I'm fairly confident. I'm not certain I haven't missed one, so fair value 8, market 7.5 at 8.5." If the interviewer sells to you at 7.5 hard, ask yourself whether they know it's fewer. In this case you've listed 8 concrete names, so you'd hold your ground; the count is in fact 8. The point is that a trivia market should be only as tight as your confidence justifies.

## Problems

**Problem 1.** Make a market on the **larger** of two dice. State your fair value, a market, and your reasoning for its width.

**Problem 2.** You quote "6.5 at 7.5" on the sum of two dice and the interviewer buys 10 at 7.5. (a) If the interviewer has no information, what is your expected P&L? (b) If the interviewer has seen one die and buys only when it shows 4 or more, what's your expected P&L, and where should you move your market?

**Problem 3.** Make a market on the **product** of two dice. Compute fair value and the standard deviation of the payoff, and explain how the standard deviation affects the market you quote.

**Problem 4.** Three cards are drawn without replacement from cards numbered 1 to 10. (a) Fair value of the sum? (b) The first card is revealed as a 10: new fair value? (c) Instead, the first card is revealed as a 1: new fair value?

**Problem 5.** On a contract with fair value 7, you've been lifted (bought from) three times and are now short 30 contracts. You still believe fair value is 7, but you want to reduce your position. Your current market is "6.5 at 7.5". Propose a new market and explain.

**Problem 6.** Make a market on the **square** of the number of heads in 10 fair coin flips.

## Solutions

**Solution 1.** $P(\max = k) = \frac{2k - 1}{36}$, so $E[\max] = \frac{161}{36} \approx 4.47$ (Lesson 4, Example 2). No hidden information, so a tight market is fine: "4.2 at 4.8". The outcome ranges from 1 to 6 but most mass is on 4 to 6, so the payoff isn't very noisy.

**Solution 2.** (a) You sold at 7.5 a contract worth 7: $10 \times (7.5 - 7) = +5$. (b) Given the seen die is 4, 5 or 6 (average 5), the expected sum is $5 + 3.5 = 8.5$. Expected P&L: $10 \times (7.5 - 8.5) = -10$. Move the market up around the new fair value, e.g. "8 at 9", and if you're unsure how informed they are, widen it too. (Checked by exact enumeration: the average sum over outcomes with one die at least 4 is $17/2$.)

**Solution 3.** By independence, $E[XY] = 3.5^2 = 12.25$. $E[(XY)^2] = E[X^2]E[Y^2] = (91/6)^2 \approx 230.03$, so the variance is $230.03 - 150.06 \approx 79.97$ and the standard deviation is about $8.94$. The payoff ranges from 1 to 36 and is very noisy relative to its mean. Fair value is known exactly, so a market like "11.5 at 13" is reasonable, but quote smaller size than on the sum of two dice, because each contract carries much more outcome risk. (Checked by exact enumeration.)

**Solution 4.** (a) Each card has expected value $5.5$; by linearity the sum is $3 \times 5.5 = 16.5$ (symmetry: every card position has the same distribution). (b) The other two come from 1 to 9 with mean 5 each: $10 + 10 = 20$. (c) The other two come from 2 to 10 with mean 6 each: $1 + 12 = 13$. Both (b) and (c) include the "removal effect": seeing a high card makes the rest lower on average.

**Solution 5.** You're short, so you want people to **sell** to you. Raise both prices: "7 at 8". Your bid of 7 is now more attractive to sellers; your offer of 8 makes further buying from you less attractive. You're paying a little edge (buying at 7 with fair value 7 earns nothing) to reduce risk. Also reconsider fair value: being lifted three times in a row is evidence the other side knows something, so it's reasonable to nudge fair value up too.

**Solution 6.** Let $H$ be the number of heads: binomial with $n = 10$, $p = 1/2$, so $E[H] = 5$ and $\text{Var}(H) = 10 \times 0.25 = 2.5$. Then $E[H^2] = \text{Var}(H) + (E[H])^2 = 2.5 + 25 = 27.5$. A market like "26.5 at 28.5". A common mistake is quoting around $5^2 = 25$, which ignores the convexity of squaring (Lesson 4, Step 5). (Checked by exact enumeration of all 1024 sequences.)

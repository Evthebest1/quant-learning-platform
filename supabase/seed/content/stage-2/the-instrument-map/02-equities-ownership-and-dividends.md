---
title: "Equities: Ownership, Dividends, and Share Classes"
order: 2
est_minutes: 25
---

## Theory

In Lesson 1, we said a share of stock is a cash instrument representing direct ownership. Let's slow down and build that idea from the ground up, because "ownership" is doing a lot of work in that sentence.

### Step 1: What owning a piece of a company actually means

Picture three friends who start a bakery together, each putting in an equal amount of money. They agree that if the bakery makes a profit, each friend gets a third of it; if the bakery is sold, each friend gets a third of the sale price; and each friend gets one vote on big decisions, like hiring a manager. That's it — that's the essence of equity. **Equity** (also called a **share** or **stock**) is a claim on a fraction of a company's assets and future profits, combined with a vote in how the company is run.

A **shareholder** is simply someone who owns one or more shares. If a company has issued 1,000 shares total and you own 10 of them, you own 1% of the company — 1% of its profits (if distributed), 1% of the vote, and 1% of whatever is left if the company is ever sold or wound down.

**Why this matters before going further:** unlike lending money (which we'll cover in Lesson 3), owning equity means you have no guarantee of ever getting anything back. There's no fixed schedule, no promised amount. Your return depends entirely on how well the business does. This is the single most important thing to internalize about equity: it is a residual claim, meaning shareholders are paid *after* everyone else — employees, suppliers, lenders — and only get whatever value is left over ("the residual"). This is also why equity, on average, has to offer a higher expected return than lending money: investors demand compensation for standing last in line.

![Nordholm Shipping's 45M in assets fully covers bondholders' 45 of the 50 they're owed, leaving shareholders with nothing](/diagrams/stage-2/the-instrument-map/03-priority-order-residual-claim.svg)

### Step 2: Where the value of a share actually comes from

**Step 2a — the two channels of return.** As a shareholder, you can benefit from your ownership in exactly two ways:

1. **Price appreciation:** the market's estimate of what a share is worth goes up, so if you sell, you sell for more than you paid.
2. **Dividends:** the company directly pays out some of its cash profits to shareholders, typically per share, on a schedule it chooses (quarterly is common in the US, annually or semi-annually in much of Europe).

**Step 2b — why not every company pays dividends.** A company's board of directors decides, each period, whether to pay a dividend and how much. A fast-growing tech company might reinvest every euro of profit back into the business (new products, hiring, acquisitions) instead of paying dividends, betting that reinvestment grows the share price faster than a dividend check would. A mature, stable company — a utility, an established bank — often has fewer attractive places to reinvest profit, so it returns cash to shareholders instead. Neither approach is inherently better; it depends on whether the company can generate a higher return by reinvesting than you, the shareholder, could get by taking the cash and investing it elsewhere.

**Step 2c — the mechanics of a dividend, precisely.** A dividend is announced with a fixed cash amount per share (e.g., \$0.50 per share) and a few key dates: the **declaration date** (when the board announces it), the **ex-dividend date** (the cutoff — if you buy the stock on or after this date, you do *not* receive the upcoming dividend, because the previous owner already locked it in), and the **payment date** (when cash actually lands in shareholders' accounts). On the ex-dividend date, the stock price mechanically tends to drop by roughly the dividend amount, because a buyer from that day on no longer gets that cash. The market isn't "punishing" the stock — it's recognizing that a new buyer is getting a company with slightly less cash attached than the day before.

![Provence Utilities stock price stepping down by about the €0.60 dividend on the ex-dividend date](/diagrams/stage-2/the-instrument-map/02-ex-dividend-price-drop.svg)

### Step 3: Voting rights — the part beginners usually skip

Because equity comes with a vote, and because votes matter for who controls a company, companies sometimes issue more than one **share class** — different categories of stock in the same company, with different rights attached.

**Step 3a — why share classes exist.** Imagine a founder wants to raise money by selling shares to the public, but doesn't want to lose control of the company's direction. The solution many companies use: create two classes. Class A shares (sold to the public) might get 1 vote per share, while Class B shares (kept by the founder) get 10 votes per share. Both classes might have identical rights to dividends and identical claims on the company's profits — the only difference is voting power. This lets founders raise outside capital while keeping decision-making control.

**Step 3b — a concrete real-world pattern.** This structure is common among tech founders who want to protect their long-term vision from short-term pressure by public shareholders. As a beginner investor, the practical lesson is: always check which share class you're actually buying, because "owning stock in a company" does not automatically mean "having a meaningful vote" in that company.

**What would go wrong if you ignored this?** If you bought what you assumed was a standard share and it turned out to be a low-vote class, you'd have full economic exposure to the company's profits and losses but essentially no say in major decisions — including decisions like approving a takeover, which the high-vote class could push through even against your wishes. Understanding share classes early prevents a nasty surprise later.

### Step 4: Preferred stock — a hybrid worth knowing about

There is also a middle category between common equity and debt (which we cover in Lesson 3), called **preferred stock**. Preferred shareholders typically get a fixed dividend amount (more like a bond's fixed coupon) and are paid before common shareholders if the company is liquidated — but they usually don't get voting rights, and they don't share in extra upside the way common shareholders do if the company does exceptionally well. Think of preferred stock as sitting in between common stock (full upside, full risk, votes) and bonds (fixed payment, priority, no ownership) in the priority order of who gets paid.

### Step 5: How this connects to trading

On a trading desk, when someone says "I'm long 10,000 shares of X," they mean they own 10,000 shares, benefiting if the price rises and losing if it falls, with no cap on the upside and a maximum loss equal to what they paid (the price can't go below zero). This asymmetry — unlimited upside, capped downside at zero — is a defining feature of equity that will matter enormously when we compare it to derivatives like options in Lesson 7, where the payoff shapes get much more interesting. For now, the key takeaway is: equity is the purest, most direct form of ownership risk in the instrument map, and every other instrument in this course will be compared back to it.

## Examples

**Example 1: Following one share through a dividend.**
You own 200 shares of "Provence Utilities" (the diagram above), trading at €40 per share, which just declared a dividend of €0.60 per share with an ex-dividend date of next Monday. If you own the shares before Monday, you receive 200 × €0.60 = €120 in cash on the payment date. If you instead buy the shares on Monday or later, you get the lower starting price but miss this dividend entirely — it goes to whoever owned the shares the day before. *Why this matters on a desk:* dividend dates are mechanical, calendar-driven events that predictably move prices by a known amount, which is why traders track ex-dividend dates closely, especially around options positions (Lesson 7) where dividends affect pricing.

**Example 2: Two share classes, same company, different price.**
"Meridian Media" has Class A shares (1 vote each, publicly traded at €25) and Class C shares (no votes, publicly traded at €24.50). Both classes receive the exact same dividend and the exact same claim on profits per share. The Class A shares trade at a slight premium purely because of the voting rights attached — some investors, especially those who care about corporate governance or potential takeover situations, are willing to pay slightly more for a vote even though the cash flows are identical. *Why this matters on a desk:* when two instruments have identical cash flow rights but different prices, the price gap tells you the market's implied value of whatever is different between them (here, voting power) — this kind of comparison is a recurring analytical tool throughout this course.

**Example 3: Residual claim in a downturn.**
"Nordholm Shipping" (the diagram above) owes €50 million to its bondholders and has only €45 million in total assets left. Bondholders, who have priority, get paid first and still come up €5 million short; common shareholders receive nothing at all — not because the rules are unfair to them, but because equity is explicitly a residual claim that only gets paid after debts are settled. *Why this matters on a desk:* this is precisely why equity is riskier than bonds issued by the same company, and it's why credit analysts and equity analysts ask fundamentally different questions when evaluating the same company — one cares about "can they pay their debts," the other cares about "how much is left over, and how fast is it growing."

## Problems

**Problem 1.** You own 50 shares of a company that just announced a dividend of €1.20 per share. Calculate the total cash dividend you'll receive, and explain what happens to the stock price mechanically on the ex-dividend date and why.

**Problem 2.** A company has 2,000,000 shares outstanding. You own 20,000 of them. What percentage of the company do you own? If the company earns €10,000,000 in profit this year and pays out 100% of it as dividends, how much would you receive?

**Problem 3.** Explain in your own words why equity is called a "residual claim," and why this makes it riskier than a bond issued by the same company. Use the bakery example or a similar concrete scenario to illustrate.

**Problem 4.** A company has Class A shares (10 votes each) held entirely by the founder, and Class B shares (1 vote each) sold to the public. Both classes get identical dividends. If the founder owns only 15% of the total shares outstanding but all of those are Class A, could the founder still control the majority of votes? Show the reasoning (you don't need exact numbers — explain the mechanism).

**Problem 5.** A friend says: "Preferred stock is basically the same as a bond." Identify one way preferred stock is similar to a bond and one important way it's different, using concepts from Step 4.

**Problem 6 (challenge).** "Atlas BioTech" is a fast-growing company that has never paid a dividend, reinvesting 100% of its profits into research. "Harbor Grid," a mature utility company, pays out 80% of its profits as dividends every year. Explain, using the logic from Step 2b, why this difference in dividend policy could be a rational, deliberate choice for each company rather than a sign that one of them is "better" or "worse" than the other.

## Solutions

**Solution 1.** Total dividend received = 50 shares × €1.20 = €60. On the ex-dividend date, the stock price is expected to drop by approximately €1.20 (the dividend amount), because anyone buying on or after that date no longer receives the €1.20 — that cash per share is committed to leave the company for the previous owners — and the market price mechanically adjusts downward to reflect that a new buyer gets less cash than before. This is not the market "penalizing" the stock — it is simply the price catching up to the fact that a chunk of value left the company and went to shareholders as cash instead.

**Solution 2.** Ownership percentage = 20,000 / 2,000,000 = 1%. If the company pays out 100% of its €10,000,000 profit as dividends, total dividends = €10,000,000, and your 1% ownership entitles you to 1% × €10,000,000 = €100,000 (or equivalently, dividend per share = €10,000,000 / 2,000,000 = €5 per share, and 20,000 shares × €5 = €100,000).

**Solution 3.** Equity is a "residual claim" because shareholders are only entitled to whatever value remains after every other obligation — employee wages, supplier bills, taxes, and especially debt owed to lenders/bondholders — has been paid. In the bakery example, if the bakery has a bad month and owes rent, ingredient suppliers, and a bank loan, those must all be paid first; only whatever cash is left over belongs to the three friends who own the bakery, and if nothing is left, they get nothing. This makes equity riskier than a bond from the same company because bondholders have a specific, prioritized, contractual right to be paid a fixed amount, while shareholders have no guaranteed amount and no priority — they are last in line, which is also why they demand a higher expected return over time as compensation for bearing more risk.

**Solution 4.** Yes. Because votes are attached to share class, not to the number of shares alone, a small percentage of total shares outstanding can still represent a majority of total votes if that share class carries disproportionately more voting power per share. For example, if there are 850,000 Class B shares (1 vote each = 850,000 votes) and 150,000 Class A shares (10 votes each = 1,500,000 votes), the founder's 15% share-count stake actually controls 1,500,000 out of 2,350,000 total votes — well over 50%. This is precisely the mechanism companies use dual-class structures for: separating economic ownership percentage from voting control.

**Solution 5.** Similarity: like a bond, preferred stock typically pays a fixed, pre-specified amount on a regular schedule (a fixed dividend, comparable to a bond's fixed coupon), rather than a variable amount tied to how well the company performs. Difference: preferred stock does not have a maturity date or a guaranteed legal obligation to repay principal the way a bond does (a company can be forced into default for missing a bond payment, but skipping a preferred dividend, while damaging to its reputation, is often legally permitted under specific conditions), and preferred shareholders generally do not get voting rights or share in the company's upside beyond their fixed payment, unlike common shareholders.

**Solution 6.** Both companies are making rational capital allocation decisions based on their own opportunities. Atlas BioTech, as a fast-growing company, likely has abundant high-return internal projects (new drug research, expansion) where reinvesting €1 of profit might generate significantly more than €1 of future value — so it makes sense to keep all the cash inside the company rather than distribute it. Harbor Grid, as a mature utility, likely has fewer such high-return opportunities left to fund internally (its market is stable and saturated), so retaining profits wouldn't generate much extra growth; it's more efficient to return that cash directly to shareholders, who can then decide for themselves where to reinvest it (in Atlas BioTech, for instance, if they want more growth exposure). Neither policy is objectively superior — the "right" dividend policy depends entirely on whether the company can reinvest profits more productively than its shareholders could on their own.

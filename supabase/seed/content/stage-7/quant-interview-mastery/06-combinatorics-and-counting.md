---
title: "Combinatorics and Counting"
order: 6
est_minutes: 35
---

## Theory

When outcomes are equally likely, probability is counting: favourable outcomes divided by total outcomes. So a large share of interview probability questions are really counting questions in disguise: card hands, arrangements, paths on a grid, ways to split things up. This lesson gives you a small toolkit (the multiplication rule, permutations, combinations, repeated items, stars and bars, and inclusion-exclusion) and a way to decide which one to use. It builds on Probability Foundations in Stage 1.

### Step 1: The multiplication rule

If a task is a sequence of choices, with $n_1$ options for the first, $n_2$ for the second (whatever the first was), and so on, the total number of ways is $n_1 \times n_2 \times \cdots$.

Number first. A 4-digit PIN: 10 choices per digit, so $10^4 = 10{,}000$ PINs. A 4-digit PIN with **no repeated digit**: $10 \times 9 \times 8 \times 7 = 5040$. The second count shrinks at each step because earlier choices remove options.

Everything else in this lesson is a special case or a correction of this rule.

### Step 2: Permutations, when order matters

A **permutation** is an ordered arrangement. The number of ways to arrange $n$ distinct objects in a row is $n! = n \times (n-1) \times \cdots \times 1$ (read "$n$ factorial"). The number of ways to choose an ordered list of $k$ from $n$ is

$$\frac{n!}{(n - k)!} = n \times (n - 1) \times \cdots \times (n - k + 1).$$

Number first. 8 traders, pick a first, second and third place for a P&L competition: $8 \times 7 \times 6 = 336$.

### Step 3: Combinations, when order doesn't matter

A **combination** is an unordered selection. Every unordered group of $k$ objects can be ordered in $k!$ ways, so divide the permutation count by $k!$:

$$\binom{n}{k} = \frac{n!}{k!\,(n - k)!}.$$

Read $\binom{n}{k}$ as "$n$ choose $k$". Number first. Choose a team of 3 from 8 traders: $336 / 3! = 336 / 6 = 56$.

The decision rule: **would swapping two chosen items give a different outcome?** If yes, permutation. If no, combination. Poker hands are combinations (the order you receive cards doesn't matter); podium places are permutations.

Useful values to know by heart: $\binom{52}{5} = 2{,}598{,}960$ poker hands, $\binom{52}{2} = 1326$ two-card hands, and $\binom{n}{2} = n(n-1)/2$ pairs among $n$ objects.

### Step 4: Arrangements with repeated items

If some objects are identical, swapping identical objects doesn't create a new arrangement, so divide out those swaps. For $n$ objects with groups of identical items of sizes $a, b, c, \ldots$:

$$\frac{n!}{a!\, b!\, c! \cdots}.$$

Number first. Arrangements of the letters of TRADE: all distinct, $5! = 120$. Arrangements of COMMIT: 6 letters with M twice, $6!/2! = 360$.

Grid paths are the same idea. To walk from $(0, 0)$ to $(4, 3)$ moving only right (R) or up (U), you make 4 R's and 3 U's in some order. The number of paths is the number of arrangements of RRRRUUU: $\frac{7!}{4!\,3!} = \binom{7}{3} = 35$.

### Step 5: Stars and bars, splitting identical things

How many ways can you split $n$ identical items among $k$ people (some may get zero)? Picture $n$ stars in a row and $k - 1$ bars dividing them into $k$ groups. Any arrangement of stars and bars is a split, so the count is

$$\binom{n + k - 1}{k - 1}.$$

Number first. Split 5 identical bonus units among 3 desks: $\binom{7}{2} = 21$ ways. If each desk must get at least one, first give one to each, then split the remaining 2 freely: $\binom{4}{2} = 6$ ways.

Watch the word "identical". If the items are distinct (say, 5 different clients assigned to 3 desks), the answer is $3^5 = 243$ by the multiplication rule instead.

### Step 6: Inclusion-exclusion, for "at least one" and "none"

To count objects with **at least one** of several properties, adding the counts double-counts overlaps. **Inclusion-exclusion** fixes this:

$$|A \cup B| = |A| + |B| - |A \cap B|,$$

$$|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C|.$$

The pattern: add singles, subtract pairs, add triples, and so on.

Number first. From 1 to 30, how many numbers are divisible by 2 or 3? Divisible by 2: 15. By 3: 10. By both (by 6): 5. Total: $15 + 10 - 5 = 20$.

The classic application is **derangements**: arrangements where nobody ends up in their own spot. For $n$ items, the number of derangements $D_n$ is

$$D_n = n! \left(1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \cdots + \frac{(-1)^n}{n!}\right).$$

$D_3 = 2$, $D_4 = 9$, $D_5 = 44$. As $n$ grows, $D_n / n! \to 1/e \approx 0.368$.

### Step 7: Count the complement when it's easier

Often "at least one" is messy and "none" is clean. PINs with at least one repeated digit: all PINs minus PINs with no repeat, $10{,}000 - 5040 = 4960$. Get into the habit of asking "is the opposite easier to count?" before starting.

### Step 8: The interview checklist

1. **Are outcomes equally likely?** If you're computing a probability by counting, the sample space must consist of equally likely outcomes.
2. **Order or no order?** Choose permutations or combinations, and use the same convention for numerator and denominator.
3. **Identical or distinct?** Decides between stars and bars and the multiplication rule.
4. **Direct or complement?** Pick the easier count.
5. **Sanity check with a tiny case** you can list by hand.

## Examples

### Example 1: Coats and derangements

Question: "Four traders leave their coats at a cloakroom, and the attendant hands them back at random. What's the probability nobody gets their own coat?"

**Model thought process.** "Total arrangements: $4! = 24$. Derangements by inclusion-exclusion: $24\left(1 - 1 + \frac{1}{2} - \frac{1}{6} + \frac{1}{24}\right) = 12 - 4 + 1 = 9$. So $P = 9/24 = 3/8 = 0.375$." Check: close to $1/e \approx 0.368$, as expected for moderate $n$. (Checked by listing all 24 permutations.)

### Example 2: Anagrams with repeats

Question: "How many distinct arrangements of the letters in LETTERS are there?"

**Model thought process.** "Seven letters: L, E, T, T, E, R, S. E appears twice, T appears twice. So $\frac{7!}{2!\,2!} = \frac{5040}{4} = 1260$." Sanity check: fewer than $7! = 5040$, as it must be.

### Example 3: A committee with a constraint

Question: "A desk has 6 quants and 4 traders. How many 4-person committees include at least one trader?"

**Model thought process.** "Complement. All committees: $\binom{10}{4} = 210$. Committees with no trader (all quants): $\binom{6}{4} = 15$. So $210 - 15 = 195$." A common wrong approach is "pick one trader (4 ways), then any 3 of the remaining 9 ($\binom{9}{3} = 84$)", giving 336. It overcounts because a committee with two traders is counted once for each trader you "picked first". Say this out loud if you notice it; interviewers like it.

## Problems

**Problem 1.** You walk on a grid from $(0, 0)$ to $(4, 3)$ using unit steps right or up. (a) How many paths are there? (b) How many avoid the point $(2, 1)$?

**Problem 2.** Twelve identical bonus points are split among 3 desks as whole numbers, and each desk must get at least 2. How many splits are there?

**Problem 3.** What's the probability a 5-card poker hand contains cards from **exactly two** suits?

**Problem 4.** Five analysts each submit a report and the reports are handed back at random for peer review. What's the probability that no analyst reviews their own report?

**Problem 5.** How many 4-digit PINs (digits 0 to 9, leading zeros allowed) have at least one repeated digit? What fraction is that?

**Problem 6.** How many distinct 5-card hands contain exactly one pair (two cards of one rank, three cards of three other different ranks)? Give the probability to three decimal places.

## Solutions

**Solution 1.** (a) $\binom{7}{3} = 35$. (b) Paths through $(2, 1)$: from $(0,0)$ to $(2,1)$ is $\binom{3}{1} = 3$; from $(2,1)$ to $(4,3)$ is 2 R's and 2 U's, $\binom{4}{2} = 6$. So $3 \times 6 = 18$ paths pass through it and $35 - 18 = 17$ avoid it. (Checked by enumeration.)

**Solution 2.** Give each desk 2 first, leaving $12 - 6 = 6$ points to split freely among 3 desks. Stars and bars: $\binom{6 + 2}{2} = \binom{8}{2} = 28$. (Checked by enumeration.)

**Solution 3.** Choose the two suits: $\binom{4}{2} = 6$. Hands from those 26 cards: $\binom{26}{5} = 65{,}780$, but subtract hands using only one of the two suits: $2 \times \binom{13}{5} = 2 \times 1287 = 2574$. So $6 \times (65{,}780 - 2574) = 6 \times 63{,}206 = 379{,}236$. Probability: $379{,}236 / 2{,}598{,}960 \approx 0.146$. (Checked by exact computation.)

**Solution 4.** Derangements of 5: $D_5 = 120\left(1 - 1 + \frac{1}{2} - \frac{1}{6} + \frac{1}{24} - \frac{1}{120}\right) = 60 - 20 + 5 - 1 = 44$. Probability $44 / 120 = 11/30 \approx 0.367$. (Checked by enumerating all 120 permutations.)

**Solution 5.** Complement: PINs with all digits different: $10 \times 9 \times 8 \times 7 = 5040$. So $10{,}000 - 5040 = 4960$ PINs have a repeat, a fraction of $0.496$. Almost half: this is the birthday problem in miniature.

**Solution 6.** Choose the pair's rank: 13. Choose 2 of its 4 suits: $\binom{4}{2} = 6$. Choose 3 other ranks from the remaining 12: $\binom{12}{3} = 220$. Choose a suit for each: $4^3 = 64$. Total: $13 \times 6 \times 220 \times 64 = 1{,}098{,}240$. Probability: $1{,}098{,}240 / 2{,}598{,}960 \approx 0.423$. Note the step "choose 3 other ranks" uses a combination, not $12 \times 11 \times 10$, because the three unpaired cards are unordered.

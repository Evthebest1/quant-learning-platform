### brainteaser-001 [easy]

What is the smaller angle between the hour hand and the minute hand of an analog clock at 3:40?

#### Solution

**$130^\circ$**

The minute hand moves $6^\circ$ per minute, so at 40 minutes it sits at $240^\circ$. The hour hand moves $0.5^\circ$ per minute: at 3:40 it is at $90 + 40 \times 0.5 = 110^\circ$. The gap is $240 - 110 = 130^\circ$, which is already under $180^\circ$.

### brainteaser-002 [medium]

A windowless room contains one ordinary incandescent bulb. Outside the room are **four** switches; exactly one controls the bulb. You may flip switches as much as you like, but you may enter the room only once. How do you identify the correct switch?

#### Solution

**Use heat as a second signal: on-hot, on-cold, off-warm and off-cold are four distinguishable states.**

Turn switches 1 and 2 on and wait about ten minutes. Turn switch 2 off and switch 3 on, then enter immediately.

- Bulb on and hot: switch 1 (on the whole time).
- Bulb on but cold: switch 3 (just turned on).
- Bulb off but warm: switch 2 (was on, then turned off).
- Bulb off and cold: switch 4.

Light gives one bit and temperature gives a second, so one visit separates $2 \times 2 = 4$ switches.

### brainteaser-003 [hard]

Six pirates, ranked A (most senior) down to F, must split 50 gold coins. The most senior surviving pirate proposes a split; everyone alive, including the proposer, votes. If **at least half** vote yes, the split happens. Otherwise the proposer is thrown overboard and the next most senior pirate proposes. Each pirate is perfectly rational: first they want to survive, then they want as many coins as possible, and if a vote makes no difference to them they vote no. What does A propose?

#### Solution

**A: 48, B: 0, C: 1, D: 0, E: 1, F: 0.**

Work backwards from the smallest game.

- **F alone:** F keeps 50.
- **E, F:** E's own vote is half of 2, so E keeps everything: (E 50, F 0).
- **D, E, F:** D needs 2 votes. F gets 0 if D dies, so 1 coin buys F: (D 49, E 0, F 1).
- **C, D, E, F:** C needs 2 votes. E gets 0 in the next game, so 1 coin buys E: (C 49, D 0, E 1, F 0).
- **B to F:** B needs 3 votes (at least half of 5). D and F get 0 under C's plan, so 1 coin each buys them: (B 48, C 0, D 1, E 0, F 1).
- **A to F:** A needs 3 votes. C and E get 0 under B's plan, so 1 coin each buys them: (A 48, B 0, C 1, D 0, E 1, F 0).

At each stage the proposer bribes exactly the pirates who would get nothing if the proposer died, paying one coin more than their fallback.

### brainteaser-004 [easy]

You have 20 identical-looking coins. One is slightly heavier than the rest; the other 19 weigh the same. Using a two-pan balance, what is the minimum number of weighings that guarantees you find the heavy coin?

#### Solution

**3 weighings**

Each weighing has three outcomes (left heavy, right heavy, balance), so $k$ weighings can distinguish at most $3^k$ candidates. Since $3^2 = 9 < 20 \le 27 = 3^3$, two weighings can't be enough. Three are: split 7–7–6 and weigh the two 7s; the heavy coin is in the heavier 7 or, on balance, in the 6. Split that group of at most 7 into 3–3–1 (or 2–2–2) and weigh the two equal parts, leaving at most 3 coins, which one final weighing resolves.

### brainteaser-005 [medium]

An island has 10 red, 14 green and 19 blue chameleons. Whenever two chameleons of **different** colors meet, both change to the third color (a red and a green become two blues, and so on). Meetings between same-colored chameleons change nothing. Can all 43 chameleons end up the same color? If so, which color?

#### Solution

**Yes, but only green.**

Look at the differences between the counts modulo 3. When a red and a green meet, red and green each drop by 1 and blue rises by 2, so every pairwise difference changes by 0 or by 3. The differences mod 3 are invariant.

Initially $R - B = 10 - 19 = -9$, a multiple of 3, while $R - G = -4$ and $G - B = -5$ are not. All green means $R = B = 0$, which needs $R - B \equiv 0 \pmod 3$: allowed. All red needs $G - B \equiv 0$ and all blue needs $R - G \equiv 0$: both impossible. An exhaustive search of the reachable states confirms that all green is actually reachable.

### brainteaser-006 [medium]

You have two ropes. Each takes exactly 80 minutes to burn completely, but they burn unevenly, so half a rope's length need not take 40 minutes. Using only the ropes and a lighter, how do you measure exactly 60 minutes?

#### Solution

**Light rope A at both ends and rope B at one end. When A finishes (40 minutes), light B's other end; B finishes 20 minutes later, at 60 minutes.**

A rope lit at both ends always burns out in half its time, whatever the unevenness, because the two flames together consume the full 80 minutes of burn. So A is done at 40 minutes. At that moment B has exactly 40 minutes of burn left; lighting its other end halves that to 20 minutes, giving $40 + 20 = 60$.

### brainteaser-007 [hard]

Can a $10 \times 10$ board be tiled completely by $1 \times 4$ rectangular tiles (placed horizontally or vertically, with no overlaps)?

#### Solution

**No.**

Number the rows and columns $0$ to $9$ and give cell $(i, j)$ the color $(i + j) \bmod 4$. Any $1 \times 4$ tile, horizontal or vertical, covers four consecutive values of $i + j$, so it covers exactly one cell of each color. A tiling uses 25 tiles, so it would need exactly 25 cells of each color.

Count them. A row whose first cell has color $c$ runs through the colors $c, c+1, c+2, \ldots$ for 10 cells: colors $c$ and $c + 1$ appear 3 times, the other two colors appear 2 times. Summing over the 10 rows gives color counts $25, 26, 25, 24$. They aren't equal, so no tiling exists. (In general, an $a \times b$ board can be tiled by $1 \times n$ strips only if $n$ divides $a$ or $b$.)

### brainteaser-008 [easy]

Five married couples attend a party. Everyone shakes hands exactly once with everyone else, except their own partner. How many handshakes take place?

#### Solution

**40**

Each of the 10 people shakes $10 - 2 = 8$ hands (not themselves, not their partner). That counts every handshake twice, so the total is $10 \times 8 / 2 = 40$. Equivalently, $\binom{10}{2} - 5 = 45 - 5 = 40$.

### brainteaser-009 [medium]

A corridor has 100 closed lockers numbered 1 to 100. Only 50 students walk by: student $k$ (for $k = 1, \ldots, 50$) toggles every locker whose number is a multiple of $k$. How many lockers are open at the end?

#### Solution

**54**

A locker ends open if it was toggled an odd number of times, i.e. if it has an odd number of divisors that are at most 50.

- **Lockers 1–50:** every divisor is at most 50, so a locker ends open exactly when its total number of divisors is odd, which happens only for perfect squares: 1, 4, 9, 16, 25, 36, 49. That's 7 lockers.
- **Lockers 51–100:** every divisor except the number itself is at most 50 (the next largest divisor is at most $n/2 \le 50$). So the count is $d(n) - 1$, which is odd exactly when $d(n)$ is even, i.e. when $n$ is **not** a perfect square. The squares in 51–100 are 64, 81 and 100, so $50 - 3 = 47$ lockers.

Total: $7 + 47 = 54$.

### brainteaser-010 [hard]

You and your partner host a dinner for three other couples, so 8 people are present. During the evening some pairs shake hands. Nobody shakes their own partner's hand, and no pair shakes more than once. At the end you ask each of the other 7 people how many hands they shook, and all 7 answers are different. How many hands did your partner shake?

#### Solution

**3**

Each person can shake at most 6 hands (8 people minus themselves and their partner), so the 7 distinct answers must be exactly $0, 1, 2, \ldots, 6$.

The person who shook 6 hands shook with everyone except their own partner. So the only person who shook with nobody must be that partner: the 6 and the 0 are a couple. Remove that couple. Everyone left loses exactly one handshake (the one with the 6), so the remaining guests other than you now report $0, 1, 2, 3, 4$ among themselves. Repeat: the 4 and the 0 are a couple, then the 2 and the 0 are a couple (originally 5 and 1, then 4 and 2).

That pairs up three couples. The only reported value left is 3, so the person who said 3 is your partner.

### brainteaser-011 [easy]

A drawer holds 10 black, 8 white and 6 grey socks, all mixed up. In the dark, what is the minimum number of socks you must take out to be **certain** of having a pair of **black** socks?

#### Solution

**16**

In the worst case you first pull out every non-black sock: $8 + 6 = 14$. After that, the next two must both be black. So $14 + 2 = 16$ guarantees a black pair; with 15 you could have all 14 non-black socks and a single black one.

### brainteaser-012 [medium]

There are 50 counters on a table. Two players alternate turns; on each turn a player removes 1, 2, 3, 4 or 5 counters. The player who takes the **last** counter **loses**. You move first. How many counters should you take?

#### Solution

**Take 1, leaving 49.**

You want your opponent to face exactly 1 counter at the end. The losing positions for the player to move are the counts $n \equiv 1 \pmod 6$: $1, 7, 13, \ldots, 49$. From any such position, whatever the opponent takes ($k$), you take $6 - k$ and return them to the next lower one. Since $50 \equiv 2 \pmod 6$, taking 1 puts your opponent on 49, and eventually they face a single counter and must take it.

### brainteaser-013 [hard]

One of 240 wine bottles is poisoned. The poison kills anyone who drinks even a drop exactly one hour later. You have time for **two** rounds of tasting: testers drink in round 1, you see who dies an hour later, then survivors may drink in round 2 and you see who dies an hour after that. Any tester can sip from any number of bottles. What is the minimum number of testers that guarantees you identify the poisoned bottle?

#### Solution

**5 testers**

Each tester ends in one of three states: dies after round 1, dies after round 2, or survives. With $n$ testers that gives at most $3^n$ distinguishable outcomes. Since $3^4 = 81 < 240 \le 243 = 3^5$, four testers can't work.

Five do. Write each bottle's number in base 3 with 5 digits. In round 1, tester $i$ drinks from every bottle whose $i$-th digit is 2. In round 2, each surviving tester $i$ drinks from every bottle whose $i$-th digit is 1. A tester who dies after round 1 reveals digit 2, one who dies after round 2 reveals digit 1, and a survivor reveals digit 0. The five digits spell out the poisoned bottle.

### brainteaser-014 [medium]

Is there a positive integer $n$ such that $n!$ ends in **exactly** 30 zeros?

#### Solution

**No.**

The number of trailing zeros of $n!$ is $\lfloor n/5 \rfloor + \lfloor n/25 \rfloor + \lfloor n/125 \rfloor + \cdots$ (count the factors of 5; there are always more 2s).

For $n = 120$ to $124$ this gives $24 + 4 = 28$. At $n = 125$ three new factors of 5 arrive at once ($125 = 5^3$), so the count jumps to $25 + 5 + 1 = 31$. The values 29 and 30 are skipped, so no factorial ends in exactly 30 zeros.

### brainteaser-015 [easy]

Two players take turns counting upward from 0. On each turn a player adds any whole number from 1 to 10 to the running total and announces the new total. Whoever announces exactly 100 wins. You go first. What should your first announcement be?

#### Solution

**1**

Work backwards. If you announce 89, your opponent must reach something from 90 to 99, and you then say 100. So 89 is a winning number, and by the same logic so is every number 11 below a winning one: $100, 89, 78, \ldots, 12, 1$. Announce 1, then answer each opponent move of $k$ with $11 - k$.

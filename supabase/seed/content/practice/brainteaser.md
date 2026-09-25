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

### brainteaser-016 [easy]

You have 4 identical-looking coins. One is a fake that is slightly lighter than the other three genuine coins (which all weigh the same). Using a two-pan balance, what is the minimum number of weighings that guarantees you find the fake?

#### Solution

**2 weighings**

Each weighing has three outcomes, and with the lighter side already known to hold the fake, $k$ weighings distinguish at most $3^k$ candidates. Since $3^1 = 3 < 4$, one weighing can't be enough. Two are: weigh 1 coin against 1 coin, setting the other two aside. If they balance, the fake is one of the two set-aside coins — weigh those two against each other to find the lighter one. If they don't balance, the lighter pan holds the fake.

### brainteaser-017 [medium]

Eight switches sit in a row, all in the "down" position, wired to a single shared bulb: the bulb lights up if and only if an odd number of switches are "up." On each move you may flip any two switches you like (your choice which two, every move). Can you ever get the bulb to light up?

#### Solution

**No.**

Each move flips exactly two switches, so the number of switches in the "up" position changes by $+2$, $-2$, or $0$ — always an even amount. It starts at 0, which is even, so it stays even forever, no matter how many moves you make or which switches you pick. The bulb needs an odd number of switches up, a state this process can never reach.

### brainteaser-018 [hard]

Four pirates, ranked A (most senior) down to D, must split 100 gold coins. The most senior surviving pirate proposes a split; everyone alive, including the proposer, votes, and the proposal passes only if **strictly more than half** vote yes (a tie fails). Otherwise the proposer is thrown overboard and the next most senior pirate proposes. Each pirate is perfectly rational: first they want to survive, then they want as many coins as possible, and if a vote makes no difference to them they vote no. What does A propose?

#### Solution

**A: 97, B: 0, C: 2, D: 1.**

Work backwards.

- **D alone:** D keeps all 100.
- **C, D:** C needs strictly more than half of 2 votes, i.e. both votes. D's fallback if C dies is 100, so C would have to offer D more than 100 to buy the vote — impossible. C's proposal always fails, so C is thrown overboard and D gets 100; C gets 0.
- **B, C, D:** B needs strictly more than half of 3, i.e. 2 votes. In the fallback (B dies), C gets 0, so 1 coin buys C's vote: (B 99, C 1, D 0).
- **A, B, C, D:** A needs strictly more than half of 4, i.e. 3 votes. In the fallback (A dies), C gets 1 and D gets 0, so A buys the two cheapest votes — D for 1 coin and C for 2 coins, one more than each one's fallback: (A 97, B 0, C 2, D 1).

The strict-majority rule matters: it makes C's two-pirate game unwinnable outright, which changes what every larger game inherits as its fallback.

### brainteaser-019 [easy]

How many times do the hour and minute hands of an analog clock overlap during a full 12-hour period (say, from 12:00 noon to 12:00 midnight)?

#### Solution

**11**

The minute hand gains on the hour hand at a relative rate of $6 - 0.5 = 5.5$ degrees per minute. Starting together at 12:00, the hands next overlap once the minute hand has gained a full $360^\circ$ on the hour hand, which takes $360/5.5 = 720/11$ minutes — about 65 minutes 27 seconds. In 12 hours (720 minutes), that gain-of-$360^\circ$ event happens $720 / (720/11) = 11$ times, not 12, because a 12th overlap would coincide with the very end of the 12-hour window.

### brainteaser-020 [easy]

How many 4-digit numbers (from 1000 to 9999) have four distinct digits?

#### Solution

**4536**

The first digit can be any of 9 values (1 through 9, not 0). The second digit can be anything except the first (9 choices, 0 now allowed). The third must avoid the first two (8 choices), and the fourth must avoid all three (7 choices). Multiplying: $9 \times 9 \times 8 \times 7 = 4536$.

### brainteaser-021 [hard]

An 8×8 chessboard has two opposite corner squares removed (say, the bottom-left and top-right), leaving 62 squares. Can the remaining board be tiled exactly by 31 dominoes, each covering two adjacent squares?

#### Solution

**No.**

Color the board in the usual checkerboard pattern. The two opposite corners removed are always the same color, so removing them leaves 30 squares of one color and 32 of the other. Every domino, placed horizontally or vertically, covers exactly one black and one white square, so a tiling of 31 dominoes would need to cover exactly 31 squares of each color. Since the board actually has 30 and 32, that's impossible, and no tiling exists.

### brainteaser-022 [medium]

You have two ropes, A and B. Each takes exactly 60 minutes to burn completely, but each burns unevenly along its length, so half a rope's length need not take 30 minutes. Using only the ropes and a lighter, mark an interval of exactly 15 minutes — that is, identify two moments in time exactly 15 minutes apart.

#### Solution

**Light rope A at both ends and rope B at one end, all at time zero; the 15-minute interval runs from the moment A finishes burning to the moment B finishes burning.**

A rope lit at both ends always burns out in half its total time, whatever the unevenness, since the two flames together consume its full 60 minutes of burn in half the time: A finishes at $t = 30$. At that instant, rope B — burning from one end since $t = 0$ — has 30 minutes of burn left. Light B's other end at $t = 30$; with both ends now lit, its remaining 30 minutes of burn is halved to 15, so B finishes at $t = 45$. The gap between A's burnout ($t = 30$) and B's burnout ($t = 45$) is exactly 15 minutes.

### brainteaser-023 [easy]

A farmer must cross a river with a wolf, a goat, and a cabbage. The boat holds the farmer plus at most one of the other three. Left unsupervised, the wolf eats the goat, and the goat eats the cabbage; nothing happens if the farmer is present. What is the minimum number of crossings needed to get everyone across safely?

#### Solution

**7 crossings**

Take the goat across (1), return alone (2), take the wolf across (3), bring the goat back (4), take the cabbage across (5), return alone (6), take the goat across (7). At every step, the wolf and goat, or the goat and cabbage, are never left alone together without the farmer. Each of the three items must cross at least once (3 forward trips), and keeping any dangerous pair from being left alone forces the goat to make an extra round trip on top of two farmer-alone returns — checking all shorter sequences shows none avoid a dangerous pairing, so 7 is minimal.

### brainteaser-024 [medium]

Three switches outside a windowless room control three identical LED bulbs inside (LEDs run cool, so there's no heat cue). You may flip switches as much as you like and may enter the room as many times as you need. What is the minimum number of room entries that guarantees you can work out the full wiring — which switch controls which bulb?

#### Solution

**2 entries**

With one switch on and the other two off, entering tells you only which bulb belongs to that one switch — the other two bulbs are both off and indistinguishable from each other, so no single pattern lets one entry pin down all three. Two entries suffice: turn on switch 1 only and enter — the lit bulb is switch 1's. Then turn off switch 1, turn on switch 2 only, and enter again — the lit bulb is switch 2's, and by elimination the remaining bulb belongs to switch 3.

### brainteaser-025 [easy]

27 stones sit in a pile. Two players alternate turns, and on each turn a player removes 1, 2, or 3 stones. The player who removes the **last** stone **wins**. You move first — how many stones should you take?

#### Solution

**Take 3, leaving 24.**

The losing positions for the player about to move are multiples of 4: from a multiple of 4, whatever the opponent takes ($k \in \{1,2,3\}$), you take $4-k$ and hand back another multiple of 4. Since $27 = 4\times6 + 3$, taking 3 leaves 24 (a multiple of 4), putting your opponent in the losing seat — and repeating the $4-k$ response keeps returning them to a multiple of 4 until you're the one who takes the last stone.

### brainteaser-026 [hard]

You have 12 identical-looking coins. Exactly one is a fake that weighs a different amount than the rest — but you don't know if it's heavier or lighter. Using a two-pan balance, what is the minimum number of weighings that guarantees you both find the fake and determine whether it's heavier or lighter?

#### Solution

**3 weighings**

There are 24 possibilities to distinguish (12 coins, each possibly heavier or lighter), and each weighing has 3 outcomes, so $k$ weighings distinguish at most $3^k$ cases. Since $3^2 = 9 < 24 \le 27 = 3^3$, two weighings can't be enough. Three are: split into three groups of 4 and weigh two of the groups against each other.

- **If they balance:** the fake is among the untouched 4, and all 8 weighed coins are genuine. Weigh 3 of the suspects against 3 known-genuine coins. If that balances too, the 12th coin is the fake — one more weighing against a genuine coin reveals the direction. If it tips, the direction pins down both the group of 3 and the direction, and weighing any two of those three against each other finds the exact coin.
- **If they don't balance:** the fake is among the 8 weighed coins, and you know which pan direction it would push. A second weighing that shifts a carefully chosen subset of those 8 between pans, swapping in known-genuine coins to keep both pans equally loaded, is guaranteed to narrow the fake down to at most 3 coins with a known direction, which the third weighing then pins down exactly.

### brainteaser-027 [easy]

How many people must be in a room to guarantee that at least two of them were born in the same calendar month?

#### Solution

**13**

There are 12 possible birth months. With 12 people, it's possible for each to have a different birth month — no collision is forced yet. Adding a 13th person forces a repeat: 13 people into 12 months means at least one month holds two or more people, by the pigeonhole principle.

### brainteaser-028 [easy]

Two players split \$10 in whole-dollar amounts through an ultimatum game: Player 1 proposes how to divide it, and Player 2 either accepts (both get the proposed amounts) or rejects (both get \$0). Player 2 is rational, strictly prefers more money, and — like a vote that makes no difference — rejects whenever a proposal would leave them indifferent between accepting and rejecting. What split does a rational Player 1 propose, and does Player 2 accept?

#### Solution

**Player 1 proposes (\$9, \$1); Player 2 accepts.**

Player 2's only alternative to accepting is rejecting, which always gives \$0. Any proposal offering Player 2 at least \$1 is strictly better for them than rejecting, so it gets accepted; a proposal offering \$0 leaves Player 2 indifferent between the \$0 they'd accept and the \$0 they'd get from rejecting, and by the stated rule they reject it in that case. So Player 1 keeps as much as possible while still offering the smallest amount that beats \$0, which is \$1 — proposing (\$9, \$1), which Player 2 accepts.

### brainteaser-029 [medium]

What is the exact time, just after 3:00, when the hour and minute hands of an analog clock next overlap exactly?

#### Solution

**16 and 4/11 minutes after 3:00**

Let $m$ be minutes after 3:00. The minute hand sits at $6m$ degrees; the hour hand sits at $90 + 0.5m$ degrees (starting at $90^\circ$ for 3:00). They overlap when $6m = 90 + 0.5m$, so $5.5m = 90$ and $m = 90/5.5 = 180/11$, which is 16 and 4/11 minutes. The hands next align at 3:16 and 4/11 of a minute, about 3:16:22.

### brainteaser-030 [medium]

Five distinct books are to be arranged in a row on a shelf. In how many of the arrangements are two particular books never placed next to each other?

#### Solution

**72**

There are $5! = 120$ total arrangements. To count the ones where the two particular books ARE adjacent, glue them into a single block: that block plus the other 3 books makes 4 items to arrange ($4!=24$ ways), and the two glued books can sit in either order within the block (2 ways), giving $24\times2=48$ adjacent arrangements. Subtracting: $120 - 48 = 72$ arrangements keep them apart.

### brainteaser-031 [easy]

Starting from the number 1, you repeatedly replace the current number $n$ with either $2n+1$ or $n^2$, choosing freely each time, for as many steps as you like. Can you ever produce an even number?

#### Solution

**No.**

1 is odd. If $n$ is odd, $2n+1$ is odd (an even number plus 1), and $n^2$ is also odd (an odd number times itself is odd). So both allowed moves take an odd number to another odd number. Since the process starts at 1, which is odd, every number it can ever produce stays odd — an even result is unreachable.

### brainteaser-032 [easy]

You have a single rope that takes exactly 30 minutes to burn completely, though it burns unevenly along its length. Using only the rope and a lighter, measure exactly 15 minutes.

#### Solution

**Light the rope at both ends at the same time; it burns out in exactly 15 minutes.**

Wherever the two flames happen to meet, together they've consumed the rope's full 30 minutes of burn — just split between two fronts advancing from opposite ends instead of one. That halves the total burn time to 15 minutes, regardless of how unevenly the rope burns along its length.

### brainteaser-033 [medium]

Two adults and two children need to cross a river using a small boat. The boat can carry either one adult alone, or one or two children (never an adult together with a child). What is the minimum number of crossings to get everyone across?

#### Solution

**9 crossings**

Both children cross (1); one child returns with the boat (2); one adult crosses (3); the child on the far side returns (4); both children cross together (5); one child returns (6); the other adult crosses (7); a child returns (8); both children cross (9). Each adult can only cross while the boat is on their side and empty of children, which costs a round trip of two children to reset the boat; with two adults, that shuttle happens three times in total, giving $2\times4+1=9$ as the minimum, confirmed by checking that no shorter valid sequence reaches the goal.

### brainteaser-034 [medium]

Five points are placed anywhere inside or on the boundary of a square with side length 1. Show that some two of the points must be within distance $\sqrt2/2$ of each other.

#### Solution

**True — divide the square into four quarter-squares.**

Split the unit square into four smaller squares of side $1/2$ by halving each side. Five points placed into four smaller squares means, by the pigeonhole principle, at least two points fall into the same small square (possibly on its boundary). The farthest apart two points can be within a $(1/2)$-by-$(1/2)$ square is its diagonal, $\sqrt{(1/2)^2+(1/2)^2} = \sqrt{1/2} = \sqrt2/2$. So those two points are at most $\sqrt2/2$ apart.

### brainteaser-035 [medium]

Two piles of matches sit on the table, one with 7 and one with 11. Two players alternate turns; on a turn, a player removes any positive number of matches from a single pile (their choice which pile and how many). The player who takes the last match wins. You move first — what's your winning move?

#### Solution

**Take 4 matches from the pile of 11, leaving 7 and 7.**

In this game (standard Nim), a position is losing for the player to move exactly when the piles' sizes XORed together give 0: $7 \oplus 11 = 12 \ne 0$, so the starting position is a win for you. To find the move, reduce the larger pile so the two piles become equal — equal piles always XOR to 0. Taking 4 from the 11-pile leaves 7 and 7, handing your opponent a losing position: whatever pile they reduce, you mirror the move on the other pile, always restoring equal piles, until you take the last match.

### brainteaser-036 [medium]

You have 16 identical-looking coins. One is fake and heavier than the rest (all genuine coins weigh the same, and you know the fake is heavier). Using a two-pan balance, what is the minimum number of weighings that guarantees you find it?

#### Solution

**3 weighings**

Each weighing has three outcomes, so $k$ weighings distinguish at most $3^k$ candidates. Since $3^2 = 9 < 16 \le 27 = 3^3$, two weighings can't be enough. Three are: split into groups of 6, 6, 4 and weigh the two 6-groups against each other; the heavier group (or the 4, if balanced) contains the fake. Split that group of at most 6 into three pairs and weigh two of the pairs; the heavier one, or the untouched pair if balanced, holds the fake among 2 coins, and one final weighing of those two against each other finds it.

### brainteaser-037 [hard]

Five bulbs are arranged in a circle, all off. A move consists of picking one bulb and toggling it and both of its neighbors (three bulbs flip together). What is the minimum number of moves needed to turn all five bulbs on?

#### Solution

**5 moves — press every bulb exactly once.**

Pressing all five bulbs, one each, toggles each bulb a total of three times: once for being pressed directly, and once for each of the two neighboring presses that reach it. Three toggles is odd, so every bulb ends up on, regardless of the order the five moves are made in, since each move is just a flip and flips commute. An exhaustive search of the 32 reachable states confirms 5 is also the minimum — no shorter combination of moves reaches all-on.

### brainteaser-038 [medium]

Two players alternately claim numbers from $\{1,2,\ldots,9\}$ (each number can be claimed by only one player, ever). A player wins immediately if three of the numbers they've claimed sum to exactly 15. If both players play perfectly, who wins?

#### Solution

**Neither — perfect play always ends in a draw.**

Arrange 1 through 9 in a 3×3 magic square, where every row, column, and diagonal sums to 15:

$$\begin{matrix}2&7&6\\9&5&1\\4&3&8\end{matrix}$$

Every triple of numbers summing to 15 corresponds to exactly one line of this square, and every line corresponds to exactly one such triple. So "claim numbers, try to get three summing to 15" is exactly tic-tac-toe played on this grid. Tic-tac-toe is a well-known forced draw between two players who both play perfectly, since neither can complete a line the other doesn't block — so this number game is a forced draw too.

### brainteaser-039 [medium]

How many times in a 12-hour period are the hour and minute hands of an analog clock exactly perpendicular (90° apart)?

#### Solution

**22**

The minute hand gains on the hour hand at $5.5^\circ$ per minute. Starting aligned at 12:00, the hands are $90^\circ$ apart whenever this accumulated gain hits $90^\circ$, then again at $270^\circ$, then $90^\circ + 360^\circ$, and so on — a perpendicular moment every $180^\circ$ of relative gain, i.e. every $180/5.5 = 360/11$ minutes. Over 12 hours (720 minutes), that's $720/(360/11) = 22$ such moments, twice the count of overlaps, since each overlap-to-overlap cycle passes through perpendicular twice.

### brainteaser-040 [easy]

A committee of 4 people is chosen from a group of 10. In how many ways can the committee be chosen so that two particular people, Alice and Bob, are never both on it?

#### Solution

**182**

There are $\binom{10}{4} = 210$ committees with no restriction. Of those, the number that include both Alice and Bob is $\binom{8}{2} = 28$ — choosing the other 2 members from the remaining 8 people. Subtracting the ones to exclude: $210 - 28 = 182$.

### brainteaser-041 [medium]

Nine identical gears are arranged in a closed loop, each meshed with its two neighbors (gear 1 with gear 2, gear 2 with gear 3, ..., gear 9 back around to gear 1). If you try to turn gear 1, can all nine gears turn at once, or does the loop jam?

#### Solution

**The loop jams — it can't turn.**

When two meshed gears turn, they always spin in opposite directions. Going around the loop, gear 2 turns opposite to gear 1, gear 3 turns the same direction as gear 1, and so on, alternating: gear $k$ matches gear 1's direction when $k$ is odd, and opposes it when $k$ is even. Gear 9 is odd, so it must turn the same direction as gear 1 — but gear 9 is also meshed directly with gear 1, which forces gear 9 to turn the *opposite* direction of gear 1. Both can't hold at once, so with an odd number of gears in a closed loop, the gears lock up and none of them can turn. (A loop with an even number of gears turns freely.)

### brainteaser-042 [hard]

You have a 20-minute rope and a 30-minute rope, each burning unevenly. At time zero, light the 30-minute rope at both ends and the 20-minute rope at one end. The instant the 30-minute rope finishes burning, light the remaining end of the 20-minute rope too. At what exact elapsed time does the 20-minute rope finish?

#### Solution

**17.5 minutes (17 minutes 30 seconds)**

The 30-minute rope, lit at both ends, burns out in half its time regardless of unevenness: $30/2 = 15$ minutes. At that moment, the 20-minute rope has been burning from one end for 15 of its 20 minutes, so it has 5 minutes of burn left if untouched. Lighting its other end at $t=15$ means that remaining 5-minute stretch now burns from both directions, finishing in half the time: $5/2 = 2.5$ minutes later. So the 20-minute rope finishes at $t = 15 + 2.5 = 17.5$ minutes.

### brainteaser-043 [medium]

One adult and two children need to cross a river using a small boat. The boat holds either one adult alone, or one or two children (never an adult together with a child). What is the minimum number of crossings?

#### Solution

**5 crossings**

Both children cross (1); one child returns with the boat (2); the adult crosses (3); the child waiting on the far side returns to fetch their sibling (4); both children cross together (5). The boat needs an empty return trip to get back to the adult's side after the children cross (trip 2), and after the adult crosses it again needs someone to bring it back (trip 4), so two "wasted" return trips are unavoidable on top of the three forward trips needed to move everyone — $3 + 2 = 5$.

### brainteaser-044 [hard]

At a party of 6 people, every pair of people is either mutual friends or mutual strangers. Prove that there must be some group of 3 people who are all mutual friends, or some group of 3 who are all mutual strangers.

#### Solution

**True for any party of 6 — it's guaranteed.**

Pick any one person, P. Among the other 5 people, they split into "friends of P" and "strangers to P," and 5 people split two ways means one group has at least 3 people, by the pigeonhole principle — say P has at least 3 friends (the stranger case is symmetric). Look at those 3 or more friends of P. If any two of them are friends with each other, then those two plus P form a mutual-friends trio, and we're done. If instead none of them are friends with each other, then all pairs among those 3 are mutual strangers, giving a mutual-strangers trio directly. Either way, a monochromatic trio exists. (This fails for parties of 5, which is why 6 is the smallest number that guarantees it.)

### brainteaser-045 [medium]

Three piles of stones have 1, 4, and 5 stones. Two players alternate turns, removing any positive number of stones from a single pile of their choice. The player who takes the last stone wins. You move first — who wins with best play, you or your opponent?

#### Solution

**Your opponent wins, not you — this is a losing position to move from.**

XOR the pile sizes: $1 \oplus 4 \oplus 5 = 0$. A position with XOR 0 is losing for the player about to move, because any move — removing stones from exactly one pile — necessarily changes that pile's size and breaks the XOR away from 0, and your opponent can always respond by adjusting some pile to restore XOR 0 again. This mirroring continues until the piles are empty, and since the XOR-0 restorer is always the one taking the last stone, that's your opponent, not you.

### brainteaser-046 [medium]

You have a two-pan balance and four weights: 1, 3, 9, and 27 grams. Each weight can be placed on either pan, or left off entirely. Explain how you can weigh out any whole number of grams from 1 to 40 on the balance.

#### Solution

**Every integer from 1 to 40 can be written using digits $-1, 0, 1$ on powers of 3, which tells you exactly which pan (or neither) each weight goes on.**

Placing a weight on the same pan as the object being weighed effectively works against it (subtracts); placing it on the opposite pan adds to the counterweight side. Since $1+3+9+27=40$, every integer $n$ from 1 to 40 can be written as $n = a\cdot27 + b\cdot9 + c\cdot3 + d\cdot1$ with each of $a,b,c,d \in \{-1,0,1\}$ — this is always possible because 3 of these "trit" digits already reach every integer from $-40$ to $40$ without gaps. The recipe: put a weight on the pan opposite the object if its digit is $+1$, on the same pan as the object if $-1$, and leave it off if $0$. For example, 5 grams: $5 = 9-3-1$, so the 9-gram weight goes opposite the object, and the 3-gram and 1-gram weights go on the same pan as the object.

### brainteaser-047 [easy]

A staircase has 10 steps, each with a light that starts off. Stepping on step $i$ toggles the light at step $i$ and, if it exists, the light at step $i+1$ (step 10 has no step 11 to affect). If you step on steps 1 through 10 in order, once each, how many lights end up on, and which one?

#### Solution

**Exactly 1 light stays on — the light at step 1.**

The light at step $k$ (for $k=2,\ldots,10$) gets toggled once when you step on step $k-1$ (as its "$i+1$" effect) and once when you step on step $k$ itself — two toggles, so it ends back off. The light at step 1 is only ever toggled once, when you step on step 1 itself, so it ends on. Every other light gets toggled in a pair that cancels out.

### brainteaser-048 [medium]

In a game, every player privately picks a number from 0 to 100. The winner is whoever's number is closest to two-thirds of the average of everyone's numbers. Assuming every player is perfectly rational, knows every other player is too, and knows that they know it (and so on, without limit), what number should a rational player pick?

#### Solution

**0**

If everyone picked randomly, the average would be around 50, and two-thirds of that is about 33 — so no rational player would ever pick above 67, since even if everyone else picked 100, the target would only be two-thirds of 100, about 67. But if every player reasons this way, nobody picks above 67, which drags the average down further, pushing the target below two-thirds of 67 — and a fully rational player anticipates this too. Repeating this reasoning without limit (everyone knows everyone reasons this way, forever) squeezes the sensible range down to a single point: every rational player, among players who are all doing the same reasoning, ends up picking 0.

### brainteaser-049 [hard]

On a correctly running clock, the hour and minute hands overlap every $720/11$ minutes (about $65\tfrac{5}{11}$ minutes). A broken clock's hands overlap every 66 minutes, as measured by an accurate stopwatch. Is the broken clock running fast or slow, and by how much per real hour?

#### Solution

**Slow, by $60/121$ minutes (about 29.75 seconds) per real hour.**

On the broken clock, one hand-overlap cycle — which should represent $720/11$ minutes of the clock's own time — actually takes 66 real minutes to occur. So the clock's rate is $(720/11)/66 = 720/726 = 120/121$ clock-minutes per real minute, slower than the correct 1-to-1 rate, confirming it runs slow. In one real hour (60 real minutes), the broken clock only advances $60\times(120/121) = 7200/121$ clock-minutes, which is $60 - 7200/121 = 60/121$ minutes short of a true hour — about 29.75 seconds lost per real hour.

### brainteaser-050 [easy]

12 people attend a meeting, and every pair of them shakes hands exactly once. How many handshakes take place in total?

#### Solution

**66**

Each of the 12 people shakes hands with the other 11. Multiplying $12\times11=132$ counts every handshake exactly twice (once from each participant's side), so the true total is $132/2=66$. Equivalently, $\binom{12}{2}=66$.

### brainteaser-051 [hard]

A grasshopper starts at 0 on the number line. Each jump moves it either $+5$ or $-3$, its choice. After some number of jumps, it lands exactly on 2024. Must the total number of jumps be even, odd, or could it be either?

#### Solution

**It must be even.**

Say the grasshopper makes $a$ jumps of $+5$ and $b$ jumps of $-3$, so $5a-3b=2024$ and the total number of jumps is $a+b$. Looking at the equation modulo 2: $5a-3b \equiv a-b \pmod{2}$ (since 5 and 3 are both odd), and 2024 is even, so $a-b$ is even, meaning $a$ and $b$ have the same parity. Two numbers of the same parity always sum to an even number, so $a+b$ is even — every valid sequence of jumps landing on 2024, not just some, must use an even number of jumps.

### brainteaser-052 [easy]

You have two ropes, each burning unevenly in exactly 60 minutes. Using a lighter, measure exactly 90 minutes elapsed, using as few individual rope-ends lit as possible. How many lightings do you need, and how?

#### Solution

**3 lightings.**

Light one end of rope A at time zero and let it burn normally — that's 1 lighting, finishing at $t=60$. The instant it finishes, light rope B at both ends (2 more lightings, 3 total). A rope lit at both ends always finishes in half its total time regardless of unevenness, so B burns out 30 minutes later, at $t=60+30=90$. Rope B's burnout marks exactly 90 minutes elapsed since the start.

### brainteaser-053 [hard]

Four people need to cross a rickety bridge at night. They have one flashlight, and the bridge can hold at most two people at a time; anyone crossing, alone or in a pair, must have the flashlight, and it must be walked back by someone each time it's needed on the other side. The four people cross at their individual speeds — 1, 2, 5, and 10 minutes — and a pair crossing together moves at the slower person's pace. What is the minimum total time for all four to cross?

#### Solution

**17 minutes**

Send the two fastest (1 and 2) across together: 2 minutes. Send the 1 back with the flashlight: 1 minute (total 3). Send the two slowest (5 and 10) across together: 10 minutes (total 13). Send the 2 back with the flashlight: 2 minutes (total 15). Send the two fastest (1 and 2) across together again: 2 minutes (total 17). The key idea is to pay the expensive 10-minute crossing only once, pairing it with the 5 rather than crossing the slow people separately, and to use the fastest person as the cheap shuttle for the flashlight rather than always sending back whoever just arrived.

### brainteaser-054 [medium]

You pick 10 distinct integers, each between 1 and 100. Show that no matter which 10 you pick, some two disjoint, nonempty subsets of them must have the same sum.

#### Solution

**True — this is forced by the pigeonhole principle.**

There are $2^{10}-1=1023$ nonempty subsets of your 10 numbers. Each subset's sum is a positive integer, and even in the most extreme case — the 10 largest possible values, 91 through 100 — the biggest possible subset sum is $91+92+\cdots+100=955$. So every one of the 1023 subsets has a sum somewhere among only 955 possible values. Since $1023 > 955$, by the pigeonhole principle two different subsets must share the same sum. If those two subsets overlap, remove their common elements from both; what's left are two disjoint, nonempty subsets (they were different subsets, so something survives on at least one side) whose sums are still equal, since equal amounts were subtracted from both.

### brainteaser-055 [hard]

A pile has 30 stones. Two players alternate turns, and on each turn a player must remove a **prime number** of stones (2, 3, 5, 7, 11, ...) from the pile — any prime up to the pile's current size. The player who takes the last stone wins. You move first — can you force a win, and if so, how?

#### Solution

**Yes — remove 5 stones, leaving 25.**

Building up the losing pile sizes from scratch (a pile is a loss for the player to move exactly when every prime-sized move from it leads to a pile that's a win for whoever moves next), the losing sizes up to 30 turn out to be 0, 1, 9, 10, and 25 — with no simple pattern, since the primes themselves aren't evenly spaced, so this is easiest to verify by building the list step by step rather than guessing a formula. From 30, removing 5 leaves 25, one of those losing positions, which hands your opponent a pile they cannot escape with any prime-sized move; whatever they take, some prime-sized reply from you returns to another losing position, and so on until you take the last stone. (Removing 29 to leave 1 also works, since a pile of 1 has no prime move available at all.)

### brainteaser-056 [easy]

You have 3 stacks of 8 identical-looking coins each. One entire stack is fake, with every coin in it weighing slightly less than the genuine coins in the other two stacks. Using a two-pan balance, what is the minimum number of weighings needed to find the fake stack?

#### Solution

**1 weighing**

Put any two of the three stacks on the balance, one per pan (all 8 coins from each). If one side is lighter, that stack is the fake one. If the two pans balance, both stacks weighed are genuine, so the fake must be the stack left aside. Either way, one weighing settles it.

### brainteaser-057 [easy]

Two switches in a hallway control two bulbs, but the wiring is unknown. Unlike the classic version of this puzzle, you're not limited to a single visit — you can watch a live security camera feed of the bulbs while you flip switches. What is the minimum number of switch flips needed to determine the wiring?

#### Solution

**1 flip**

Flip switch 1 while watching the camera feed in real time. Whichever bulb changes state at that instant is switch 1's bulb; the other bulb belongs to switch 2. The classic puzzle is hard because you can only observe the bulbs' final states after the fact, with no way to see which switch caused which change — live observation removes that constraint entirely, since cause and effect are now directly visible.

### brainteaser-058 [medium]

13 matchsticks sit on the table. Two players alternate turns, removing either 1 or 2 matchsticks per turn. Whoever removes the **last** matchstick **loses**. You move first — can you guarantee a win?

#### Solution

**No — 13 is a losing position for whoever moves first.**

Working backwards, the losing positions for the player about to move are exactly 1, 4, 7, 10, 13, ... — every number that is 1 more than a multiple of 3. Facing 1 match, you must take it and lose immediately. Facing 4, whatever you take (1 or 2), your opponent takes enough (2 or 1) to leave you facing exactly 1 again. This pattern repeats: from any position $3k+1$, your opponent can always respond to your move so the pile drops by exactly 3, keeping you perpetually facing a $3k+1$ pile until you're stuck taking the last match. Since $13 = 3(4)+1$, you start in exactly this losing spot — no first move avoids it.

### brainteaser-059 [medium]

At what time between 7:00 and 8:00 are the hour and minute hands of an analog clock pointing in exactly opposite directions (180° apart)?

#### Solution

**5 and 5/11 minutes after 7:00**

Let $m$ be minutes after 7:00. The hour hand sits at $210+0.5m$ degrees (starting at $210^\circ$ for 7:00); the minute hand sits at $6m$ degrees. They're opposite when the hour hand leads the minute hand by $180^\circ$: $(210+0.5m)-6m=180$, so $30=5.5m$ and $m=30/5.5=60/11$, which is 5 and 5/11 minutes. So the hands are opposite at 7:05 and 5/11 of a minute, about 7:05:27.

### brainteaser-060 [hard]

How many distinct ways are there to arrange all the letters of the word MISSISSIPPI?

#### Solution

**34,650**

MISSISSIPPI has 11 letters: 1 M, 4 I's, 4 S's, and 2 P's. If all 11 letters were distinct, there would be $11!$ arrangements, but swapping identical letters among themselves doesn't create a new arrangement, so divide out the repeats: $11!/(4!\times4!\times2!) = 39916800/1152 = 34650$.

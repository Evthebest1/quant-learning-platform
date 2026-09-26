# Lesson diagrams — rules for authors (human or agent)

Goal: where a picture teaches better than prose, show the picture and cut the
prose it replaces. Beginner-friendly, accurate, never decorative.

## When a diagram earns its place
- Payoffs, P&L profiles, Greeks vs spot/time, vol smiles/surfaces
- Distributions, fat tails, sampling, confidence intervals, CLT
- Curves: yield curves, efficient frontiers, utility, loss functions
- Time series behaviour: random walks, mean reversion, regimes, drawdowns
- Geometry: vectors, projections, eigenvectors, gradient descent paths
- Structures/flows: order books, matching, clearing, trade lifecycle,
  binomial trees, decision trees, train/test splits (purging/embargo),
  network architectures, pipelines
- Comparisons that a table can't show at a glance
Typical: 0-3 per lesson. Many lessons need none. Don't add one just to add one.

## Replacing text
- Put the image right where the concept is introduced; then shorten the
  paragraph(s) it makes redundant to a sentence or two that tell the reader
  what to look at ("Notice the kink at the strike…").
- Keep definitions, formulas, "Step N" scaffolding and worked numbers.
- Never delete Problems; Solutions may get a diagram too.

## How to make one
- Every diagram (charts AND concept diagrams) is drawn with matplotlib in
  one script per module: `scripts/diagrams/stage-N/<module-slug>.py`,
  starting with:
  ```python
  import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
  from style import plt, COLORS, save
  ```
  Run it with `python scripts/diagrams/stage-N/<module-slug>.py`.
- `save(fig, "stage-N/<module-slug>/<NN>-<short-name>")` writes
  `public/diagrams/...svg` plus a PNG preview in `scripts/diagrams/.preview/`.
  OPEN THE PNG (Read tool) and check it: legible, nothing overlapping or
  clipped, correct.
- Charts: compute from the real formula/simulation (fixed seed), matching the
  lesson's own example numbers. Label axes; annotate the key point (strike,
  breakeven, mean, etc.). Series colors: COLORS accent (orange) then blue;
  red only for losses. Legend only with 2+ series.
- Concept diagrams: boxes (`FancyBboxPatch`), arrows (`annotate` with
  arrowprops), short labels; `ax.axis("off")`, `ax.grid(False)`.
- Must read on a phone: default figsize (6.4x3.6), font ≥ 10, few words,
  no dense tables in images.
- Reference in markdown on its own line with meaningful alt text (≥10 chars):
  `![Long call payoff: flat below the strike, rising 1:1 above it](/diagrams/stage-2/options-greeks-and-volatility/02-long-call-payoff.svg)`

## Checks (all must pass)
`npm run check-diagrams` (every image exists, has alt, no orphans), then
`npx tsx scripts/fix-math-currency-inside.ts; npx tsx scripts/fix-math-dollars.ts; npx tsx scripts/fix-math-percent.ts; npm run check-math-render; npm run check-content; npm run check-problems`.
LaTeX rules still apply to any text you touch: never bare $ for currency
(\$250 in prose), escape % inside math as \%.

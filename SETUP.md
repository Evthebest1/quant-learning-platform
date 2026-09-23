# It's live

Phase 1 is done: built, seeded, and deployed.

**https://quant-learning-platform-flax.vercel.app** — password below.

GitHub (`Evthebest1/quant-learning-platform`), Supabase
(`zzfmwholqtxgufncfazo`), and Vercel (`budeva/quant-learning-platform`) are
all connected. Vercel is connected to the GitHub repo, so every future
`git push` to `master` auto-deploys — nothing left for you to click through.
Nothing left for you to do here unless you want to change the password or
review content (below).

## Your site password

```
gamma-delta-2317
```

Change it anytime by editing `SITE_PASSWORD` in `.env.local` (and in Vercel
after deploying) — it's just an env var, not stored anywhere else.

## What to review

Read a few Stage 1 lessons once it's seeded and running — theory, examples,
problems, solutions, math rendering, tone. This is the deliberate checkpoint
from the plan: **Stages 2–7, the 104 articles, the practice bank, and the 10
project-vault entries are intentionally not written yet**, so you can sign
off on the format/voice/quality before I generate ~200 more lessons in that
same style. If anything about the content should change (tone, depth, more
or fewer examples, etc.), tell me and I'll adjust before scaling up.

Content-QA scripts I built, worth knowing about for that review:
- `npm run check-content` — validates every lesson file's structure (right
  number of files, all four required sections present).
- `npm run check-math-render` — actually renders every lesson through the
  real KaTeX pipeline and flags broken math or garbled text. Caught a real
  bug overnight: unescaped `$`/`%` characters inside math expressions were
  corrupting rendered text in about a third of the 44 lessons — fixed and
  re-verified.
- `npm run check-problems` — checks every lesson's numbered problems all
  have a matching numbered solution and vice versa.
- `npm run preview-lesson -- <path-to-lesson.md>` — renders one lesson file
  to `preview.html` standalone, no database needed, useful for spot-checking
  new content as it's written.

**On top of formatting, I also ran a second, independent pass specifically
checking whether the math/code is actually *correct*** (re-deriving every
worked example and solution by hand; for the Python module, actually
executing every code snippet through Pyodide rather than trusting claimed
output). This found and fixed real errors: 3 in Calculus, 1 in Probability
(a wrong binomial tail probability), and 28 in Python — almost every
worked-example/solution numeric output there was wrong before this pass
(means, correlations, Monte Carlo percentiles/VaR, one sign error). Linear
Algebra and Statistics came back clean. I mention the scale of this
specifically so you know to still read critically — automated checks catch
formatting and internal consistency, not whether I actually explained
something well or in the right depth for you.

## Not done yet (by design, per the approved plan)

- Stages 2–7 (189 more lessons), 104 articles, 150–200 practice problems, the
  10 project-vault briefs, and the Pyodide notebook — all deferred until you
  approve Stage 1.
- Custom domain — you chose the free `*.vercel.app` subdomain, so nothing
  else needed there.

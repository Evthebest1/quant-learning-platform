# Project Status

Read `quant-platform-spec.md` (full spec — schema, curriculum, pages) and
`how-to-build-websites-CLAUDE (1).md` (process standards) as source of truth
before making changes.

## Phase 1: complete — live in production

**Live URL**: https://quant-learning-platform-flax.vercel.app (password:
see bottom of this file). Deployed via Vercel CLI, connected to the GitHub
repo (`vercel git connect` ran automatically during `vercel link`), so
**every future `git push` to `master` auto-deploys**. Vercel CLI is
authenticated on this machine (`vercel whoami` → `evanbudd08-4506`), project
is `budeva/quant-learning-platform`, already linked (`.vercel/` dir exists,
gitignored) — no need to re-link or re-auth in a fresh session.

Supabase project is live: `https://zzfmwholqtxgufncfazo.supabase.co`. Schema
migration has been run, all 29 modules + 44 Stage 1 lessons are seeded.
Verified end-to-end in a real browser against production: login, roadmap
(real progress numbers), a lesson page (real KaTeX-rendered content), and
the mark-complete action (progress bar updates live) all work correctly.

- Full Next.js 16 app (App Router, TypeScript, Tailwind v4) scaffolded,
  building cleanly (`npm run build`, `npx tsc --noEmit`, `npm run lint` all
  pass as of the last commit).
- Password gate via signed session cookie (`src/proxy.ts` — Next 16 renamed
  `middleware.ts` to `proxy.ts`), no Supabase Auth, no client-side Supabase
  session at all.
- DB schema (`supabase/migrations/0001_init_schema.sql`) run and seeded
  against the real Supabase project.
- Roadmap (map/list toggle), lesson template (KaTeX + Shiki), nav, and
  empty-state shells for articles/practice/vault/progress all built.
- All 44 Stage 1 lessons written (Calculus, Probability, Linear Algebra,
  Python, Statistics) and put through two QA passes:
  1. Formatting/rendering — custom scripts actually render every lesson
     through the real KaTeX pipeline; found and fixed a systemic bug
     (unescaped `$`/`%` inside math breaking delimiter pairing).
  2. Mathematical/code correctness — an independent reviewer per module
     re-derived every worked example/solution by hand; for Python, actually
     executed every snippet via Pyodide. Found and fixed 32 real errors
     (mostly Python numeric-output claims). See git log for the two
     "correctness review" / "polish" commits for full detail.
- Content-QA scripts (all via `npm run <name>`): `check-content`,
  `check-math-render`, `check-problems`, `preview-lesson -- <path>`.

## Nothing blocked

GitHub, Supabase, and Vercel are all set up and authenticated on this
machine — a fresh session can push, query the live DB, and deploy without
asking Evan for anything else. If Evan wants to change the site password or
rotate a key, that's the only kind of thing that needs his input now.

To deploy a change manually instead of waiting on git-push auto-deploy:
`vercel --prod --yes` from the project root.

## CURRENT STATE / NEXT STEPS (read this first) — 2026-09-25

**All spec phases built and LIVE** (pushed, seeded, verified in a browser):
238 lessons; /articles (99 articles, tag filters); /practice (daily set of 5,
one per category, streak/hit rate); /vault (6 projects, status/milestones/
notes, Pyodide 0.29.5 notebook, verified running starter code); /progress
(stat tiles, per-stage bars, recharts charts).

Content gaps (agents died on the weekly rate limit; everything present
passes all check scripts):
- Articles missing: 039 (math-stats), 062-065 (trader-thinking). Format:
  frontmatter `title`, `topic_tag`; 900-1400 words; ## subheads; ends with
  "Takeaways" bullets. Seed interleaves dates by number (see seed.ts).
- Practice: mental_math + probability have 60 each (verified); brainteaser,
  coding, case_study have 15 each (001-015) — extend each to 060 in the same
  file/format (`### <cat>-NNN [difficulty]`, `#### Solution`).
- Projects missing: 07 stat-arb-signal-generator, 08 yield-curve-builder,
  09 trading-journal-analyzer, 10 volatility-surface-builder (copy
  01-options-pricer.md structure; starter code must run in Pyodide, no sklearn).
- Unreviewed for correctness: articles 011-013, 023-026, 036-038, 052,
  066-078, 079-104 (001-061 reviewed); projects 01-06 briefs (01 starter
  code verified in browser); practice brainteaser/coding/case_study 001-015.
- Not browser-tested: matplotlib figure output in the notebook.

Always after content changes: fixers -> `npm run check-math-render`,
`check-content`, `check-problems` -> `npm run seed` -> commit/push.

## Content authoring pipeline lessons (important)

- Lesson format: `supabase/seed/content/stage-N/<module-slug>/NN-slug.md`,
  YAML frontmatter (title, order, est_minutes) + exactly four headings
  `## Theory`, `## Examples`, `## Problems`, `## Solutions`. Problems are
  `**Problem N.**`, solutions `**Solution N.**`.
- **Recurring LaTeX bug (remark-math + KaTeX):** a bare `$` used for
  currency, or `\$` used INSIDE an open `$...$` span, or an unescaped `%`
  inside math, breaks delimiter pairing and silently garbles prose. Agents
  reintroduce it constantly and their self-reports of "clean" are NOT
  reliable (Market Microstructure claimed clean; had 100+ instances). Always
  run, until every one reports 0 fixes: `npx tsx scripts/fix-math-currency-inside.ts`,
  `fix-math-dollars.ts`, `fix-math-percent.ts`, then `npm run check-math-render`
  (fails on KaTeX errors and on 20+-letter "mashed" runs). Some typos
  (missing/extra `$`) still need manual fixes; the render check pinpoints them.
  Prefer prose `\$250` outside math, bare numbers inside math.
- Theory revision/authoring agents sometimes also re-break lines outside
  their scope; always diff/check after.
- Tell agents the LaTeX rules explicitly, but verify independently.

## Key architectural decisions (don't re-litigate without a real reason)

- Auth: single shared password (`SITE_PASSWORD` env var) → HMAC-signed
  session cookie via Web Crypto. No Supabase Auth sign-in flow.
- Roadmap graph: custom SVG layout computed by formula
  (`src/lib/roadmap-layout.ts`), not a graph library.
- Rendering: KaTeX for math, Shiki (via `rehype-pretty-code`) for code,
  Recharts for any future charts.
- Content lives in Postgres (schema in the migration file), authored as one
  markdown file per lesson under
  `supabase/seed/content/stage-N/<module-slug>/NN-lesson-slug.md`, loaded via
  `scripts/seed.ts`.
- RLS is enabled on every table with zero policies — defense in depth, since
  all real access goes through the service-role key (which bypasses RLS).

## Site password

`gamma-delta-2317` — already in `.env.local`. Evan can change it anytime;
it's just an env var.

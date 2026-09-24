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

## CURRENT STATE / NEXT STEPS (read this first) — paused 2026-09-24

**Lessons: DONE.** All 238 lessons (Stages 1-7) written, correctness-reviewed,
committed, and seeded to live Supabase (Evan's "site not updated" was just an
un-run seed — always `npm run seed` after content changes).

**In progress: spec build phases 6-9 (articles, practice, vault, progress).**
Committed locally as WIP (NOT pushed — pages untested in a browser):

Code written (typechecks, not yet run in a browser):
- `scripts/seed.ts` now also seeds `content/articles/NNN-slug.md` (dates
  interleaved weekly from 2024-09-30), `content/practice/<category>.md`
  (table replaced wholesale), `content/projects/NN-slug.md` (upsert that
  preserves status/notes/milestone ticks).
- /articles: topic-tag filter chips (`src/lib/articles.ts` has the 8 tags).
- /practice: 1 problem per category per day (Paris date, fixed-seed
  permutation), Got it/Missed it -> `practice_log`, streak + hit rate
  (`src/lib/practice.ts`, `src/lib/actions/practice.ts`,
  `src/components/practice/PracticeCard.tsx`).
- /vault + /vault/[slug]: status, milestone checklist, notes, Pyodide 0.29.5
  notebook (CDN, shared kernel, matplotlib figures saved as data-URL lines,
  first cell pre-filled from the brief's "## Starter code")
  (`src/lib/actions/projects.ts`, `src/components/vault/*`).
- recharts installed; **/progress charts NOT written yet** (plan: cumulative
  lessons-completed area chart from progress_lessons.completed_at, practice
  per-day bars last 30 days, per-stage completion CSS bars; single series,
  accent color, hover tooltip, no legend).

Content status (agents were stopped mid-run; every file present is complete
but NOT yet through the check scripts or a review pass):
- Articles: 73/104. Missing numbers: 011-013 (markets), 023-026 (trading),
  036-039 (math-stats), 052 (career), 062-065 (trader-thinking), 073-078
  (derivatives), 087-091 (research), 100-104 (ai-ml). Batches of 13, one tag
  each (001 markets, 014 trading, 027 math-stats, 040 career, 053
  trader-thinking, 066 derivatives, 079 research, 092 ai-ml). Format:
  frontmatter `title`, `topic_tag`; body markdown;
  900-1400 words; ## subheads; ends with "Takeaways" bullets. Look at the
  existing files in each batch to avoid topic overlap.
- Practice: mental_math.md (60) and probability.md (60) done + verified.
  Missing: brainteaser.md, coding.md, case_study.md (60 each, same format:
  `### <category>-NNN [easy|medium|hard]` then prompt, `#### Solution`,
  solution; answer first in bold; verify with Python).
- Projects: 01-06 present (06 unverified; 01-05 written, starter code not
  yet run). Missing 07 stat-arb-signal-generator, 08 yield-curve-builder,
  09 trading-journal-analyzer, 10 volatility-surface-builder (format: see
  01-options-pricer.md frontmatter: title, slug, order, description,
  tools_tags, milestones; sections Goal/Requirements/Suggested approach/
  Stretch goals/Tools & libraries/Resources & data/Starter code).

**Resume in this order:**
1. Dispatch agents for the missing articles / practice files / projects
   (one per batch), plus a review agent over the existing 73 articles +
   6 projects (verify numbers, run starter code).
2. Fixers + `npm run check-math-render` (covers articles/practice/projects),
   `check-content`, `check-problems`, `npx tsc --noEmit`, `npm run lint`,
   `npm run build`.
3. Write /progress charts.
4. `npm run seed`, `npm run dev`, click through /articles, /practice (grade a
   problem, check streak), /vault/<slug> (run a notebook cell incl. a plot,
   tick milestone, save notes), /progress. Then push (auto-deploys) and
   verify on production.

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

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

## Explicit content gate — do not skip

Stages 2–7 (189 more lessons), the 104 articles, the practice problem bank,
and the 10 project-vault entries are **deliberately not written yet**. This
was an explicit checkpoint Evan approved in the original plan: prove Stage
1's quality/tone/format, get his sign-off, *then* scale up. Do not generate
this content until he's reviewed Stage 1 and said to proceed — jumping ahead
risks a large volume of content in an unapproved voice/format.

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

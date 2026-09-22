# How to Build This Website — Process & Standards

## Before Writing Code

- **IMPORTANT**: Do not start building from a vague request. Before writing any code, make sure the website's purpose, target audience, full page/section list, content, and design direction have been thoroughly discussed and are clear — either through a PRD.md/brief in this folder (if one exists) or through a thorough planning conversation in chat. If neither has happened yet, do the planning conversation first: ask what the site is for, who it's for, what pages/sections it needs, and any tech/design constraints.  
- If a PRD.md or brief exists in this folder, read it first and treat it as the source of truth for scope — including the sitemap, section-by-section copy, and any brand/design tokens it defines.  
- For anything non-trivial (more than a single small fix), propose a short plan first — what you'll build, in what order, and any assumptions — before executing.  
- Break large builds into small, verifiable steps: get one page fully working (layout → content → responsive → states) before moving to the next, rather than scaffolding every page shallowly at once.  
- If a long planning conversation happened in chat but wasn't saved anywhere, offer to write a PRD.md or content.md summarizing it once the plan is finalized — this makes the plan persist across sessions instead of living only in one conversation's history.

## Content & Sitemap First

- Before building any page, nail down the sitemap and the content: what pages/sections exist, what each one actually says, and what's final copy vs. placeholder. Getting this wrong early is the most expensive mistake on a website project — more expensive than a wrong color choice.  
- Identify early which assets are ready (real copy, real logo/images) vs. placeholder — don't silently ship lorem ipsum or stock photos into what otherwise looks like a finished page without flagging it clearly.  
- If the site needs a form (contact, waitlist, newsletter), settle where submissions actually go — email, a spreadsheet/Airtable, a database — before building the form itself. A form with nowhere for the data to land is a common half-finished state.

## Tech Stack Decisions

- Prefer boring, well-documented technology over novel/trendy tools, unless there's a concrete reason this project needs something specific. For most marketing/content sites, plain HTML/CSS/JS or a lightweight static-site approach beats reaching for a full framework by default.  
- State the reasoning when picking between two reasonable options, briefly — I don't code, so I'm relying on your judgment, but I want to understand the trade-off in one line.  
- Once a stack is chosen and in use, don't silently swap it for something else later. If a swap genuinely seems warranted mid-project, explain why and ask before doing it.  
- Favor free/low-cost tiers of services (hosting, forms, any backend) by default unless told otherwise — flag it clearly if a feature requires a paid tier.  
- Adding a new dependency/library is fine when it's genuinely the best tool for the job — no need to ask first, but avoid pulling in a heavy framework or library for something a few lines of custom code would handle just as well.

## While Building

- Follow patterns already established in the codebase before introducing new ones.  
- **YOU MUST** put API keys, secrets, and credentials only in environment variables, never hardcoded, never committed to version control — this applies even to "just a landing page" the moment it calls any external service.  
- Semantic HTML by default (`nav`, `main`, `section`, `footer`, not endless generic `div`s) — it's free accessibility and SEO benefit, not a style preference.  
- Keep content separate from layout where practical (copy centralized, not scattered inline across markup) so text can be updated without touching structure.  
- Comment complex/non-obvious logic only. Skip comments on self-explanatory lines.

## Verification (Bake This In, Don't Skip)

- **IMPORTANT**: Don't declare a page or feature "done" just because the code was written. Open it, look at it, confirm it actually works before reporting completion.  
- Check every page at mobile, tablet, and desktop widths — a site that only works at one breakpoint isn't done.  
- For anything involving a form or external API (signups, contact forms, embeds), test the actual submit/request once, not just that the code compiles — integrations fail in ways that only show up at runtime, not at build time.  
- Click every link and button before calling a page finished — dead links and non-wired buttons are the most common "looks done, isn't" failure on websites.  
- If something fails: try 2-3 alternative approaches yourself first. Only surface the issue to me if genuinely stuck, and explain it in plain English — no raw stack traces.  
- Before telling me a page is ready, look at it once as a first-time visitor with no context — is it clear what this is and what to do next, within a few seconds?

## Design & UI

- Avoid generic "AI-flop" defaults: default Bootstrap-looking layouts, purple gradients on everything, center-everything hero sections with no visual hierarchy, stock-photo-plus-rounded-card templates.  
- Follow whatever design direction is specified in a PRD.md/brief for this project (colors, type, tone). If none is specified, ask before assuming — don't default to generic SaaS-startup aesthetics.  
- Mobile-first unless told otherwise — most public websites get more traffic on phones than desktop; design and test accordingly.  
- Basic SEO and sharing hygiene isn't optional polish, it's part of "done": a real page `<title>` and meta description per page, a favicon, and Open Graph tags so links don't look broken when shared.

## Git & Checkpoints

- Commit after each working, verified change — this creates rollback points if something breaks later. No need to ask permission for routine commits.  
- Never force-push, never rewrite history on a shared branch without asking first.

## Communicating Progress

- Summarize what changed only for large or multi-file changes — skip summaries for small, routine edits.  
- Flag security or privacy concerns proactively the moment you notice them (exposed keys, a form collecting data with nowhere secure for it to go) — don't wait to be asked.  
- If you notice a bug unrelated to the current task, fix it and mention it afterward rather than stopping mid-task to ask.

## Keeping This File Useful

- This file should stay in the \~100-150 line range. Beyond that, instruction-following reliability drops off — move project-specific detail (exact copy, sitemap, color hex values) into a PRD.md or content.md instead of adding it here.  
- **Self-improvement habit**: whenever I correct something you got wrong, say "update CLAUDE.md so this doesn't happen again" and add the specific rule here — don't wait to be told twice.


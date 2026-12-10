# Step 2: the cleanup prompt

Step 022 of the run · Claude prompt · exit 0

## Prompt

```text
Clean up AGENTS.md. Keep only what you couldn't work out by reading this repo:
- commands that actually run (check package.json)
- traps specific to this repo, each with the file where it happens
- conventions that differ from the usual default
Cut generic advice, status notes and TODOs, and anything the code already shows
(folder layout, tech stack).
Show me the diff before you save.
```

## What Claude did and said

```text
[tool] Bash cd "<taskflow>" && git ls-files && echo ---
[tool] Bash cd "<taskflow>" && for f in scripts/check-r
[tool] Bash sed -n 1,200p <home>/Documents/GitHub/founder-handbook/06-ai/02-context-files-and-skills.md
[tool] Bash cd "<taskflow>" && cat docs/agents/domain.m
[tool] Bash cd "<taskflow>" && grep -n "reset" tests/*.
Now I'll write the draft outside the repo and diff it against the current file.
[tool] Bash cd "<taskflow>" && mkdir -p ../agents-draft
[tool] Bash cd "<taskflow>" && ls node_modules >/dev/nu
I haven't saved anything yet. The draft is at `../agents-draft/AGENTS.md`, outside the repo, and `AGENTS.md` is unchanged. It goes from 114 lines to 32.

```diff
 # AGENTS.md
 
-Guidance for AI coding agents working in this repository.
-
-## Project overview
-  ...folder layout, "no ORM, no framework"...
 ## Commands
-  ...install/dev/start/test/typecheck/lint/check:rules list...
-Before opening a pull request, run `npm run lint`, `npm run typecheck` and
-`npm run tests`.
-## Conventions / Testing policy / Git / Review checklist
-  ...strict mode, named exports, node: imports, small commits, rebase...
+- `npm run check`: typecheck, then `check:rules`, then tests. Run it before calling a change done.
+- `npm test`: the vitest suite, run once. For one file: `npx vitest run tests/tasks.test.ts`.
+- `npm run dev`: API with file watching on port 4310. Set `PORT` to change the port.
+
+There is no lint script. `README.md` lists `npm run tests`, but that script doesn't exist. Use `npm test`.
+
+## Rules `npm run check:rules` enforces on `src/` (`scripts/check-rules.mjs`)
+
+- No `console.log` except the "listening" line in `src/server.ts`.
+- No `as` type assertions outside `src/shared/`. `as const` is allowed.
+- Comment lines must stay under 15% of non-blank lines across `src/**/*.ts`.
+- Every TODO is written `TODO(owner):`.
 
-## Things that tend to break
-- Due dates are strings, not `Date` objects; keep the format consistent.
-- The store is not thread-safe; avoid long synchronous loops.
-- The router matches the first route that fits, so order matters.
+## Traps
+
+- `POST /tasks/:id/archive` is defined twice, in `src/routes/tasks.ts` and in `src/routes/archive.ts`. The router takes the first match, and `src/server.ts` spreads `taskRoutes` before `archiveRoutes`, so only the copy in `tasks.ts` ever runs. Route order matters, even though the comment in `tasks.ts` says it doesn't.
+- `isOverdue` in `src/domain/date.ts` compares against UTC midnight at the *start* of the due day, so `POST /archive/run` archives tasks that are due today. ADR 0002 (`docs/adr/0002-dates-are-calendar-days.md`) says a task is overdue only after its local day ends. Follow the ADR.
+- `POST /tasks` also accepts `project_id` for an old mobile client (`src/routes/tasks.ts`). Don't remove it.
+- `store` in `src/store/memory.ts` is a module-level singleton shared across tests. Call `store.reset()` in `beforeEach`.
+- "Archived" (`archivedAt` is set) and "done" (`status: "done"`) are different things, but briefs sometimes use one word for both. Check `GLOSSARY.md` before you build from a brief.
 
-## Working with the API / Data model / Definition of done / Local workflow / Asking for help
-  ...ResponseSpec, field list, generic workflow steps...
+## Conventions
+
+- Issues and specs are markdown files under `.scratch/<feature>/`, not GitHub issues. See `docs/agents/issue-tracker.md`. Closing a ticket doesn't need a pull request.
+- Don't edit a test to make a change pass. If the requirement changed, update the test in its own commit and explain why.
+- A change to a public type needs an ADR in `docs/adr/`.
+- No runtime dependencies. Ask before adding a dev dependency.
+- Add every new endpoint to `fixtures/sample-requests.http`.
```

I shortened the removed sections above to save space. The full diff is in the tool output, and I can show it all if you want.

**What I checked:** I ran `npm run check` and it passed: typecheck, all 4 guardrail rules, and 24 of 24 tests.

**What was wrong in the old file:**
- `npm run lint` and `npm run tests` don't exist, so the old pre-PR instructions failed on the first step.
- "The store is not thread-safe" doesn't really apply to this Node server, so I dropped it.
- I also dropped the commit-subject rule (imperative, no prefix). Your actual commits use `docs:` and `chore:` prefixes, so the rule contradicts what you do. Tell me if you want either style written down.

**Bugs to fix:** The first two traps are real bugs, not just things to warn about.
- The duplicate archive route means one copy never runs.
- `isOverdue` doesn't match ADR 0002, so tasks due today get archived.

Once they're fixed, those lines should come out of `AGENTS.md`.

**Handbook (`06-ai/02-context-files-and-skills.md`):** I mostly followed it: keep it short, no directory tour, list commands and dangerous areas. I broke one rule on purpose. The handbook says to leave out anything a test already enforces, but I kept the four `check:rules` rules because you asked for "conventions that differ from the usual default". Without them, an agent only learns them by failing the check. If you'd rather follow the handbook, that section can shrink to just the `check:rules` command.

Shall I save it to `AGENTS.md`? I'd also fix the `npm run tests` lines in `README.md`, which is a separate change.

--- turn: 81 s, 8 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0
```

Full transcript (stream-json): `transcripts/022.jsonl.gz`

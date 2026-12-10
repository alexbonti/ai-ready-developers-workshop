# Internal — Starter repo contract (`taskflow`)

Facilitator-only. **Never ship this folder to attendees.** It contains the seeded faults and the
answers to the exercises.

This file is the authoritative contract between the repo builder and the session authors. If the
repo and this file disagree, the repo is wrong — fix the repo or file an edit here, never let the
run sheets drift.

## Identity

- **Name:** `taskflow` — a tiny task/project HTTP API, used only for the workshop.
- **Stack:** Node >= 22 (tested on 24), TypeScript strict, `vitest`, in-memory store, zero external
  services or network calls at runtime.
- **Port:** `4310` (`PORT` env override).
- **Package manager:** npm. `package-lock.json` committed.
- **Deps:** runtime none. Dev: `typescript`, `tsx`, `vitest`, `@types/node`. Do not add anything else.
- **Git:** the kit tracks the folder as ordinary files. `internal/build-public-repo.sh` turns it into
  one commit on `main` (subject `chore: initial commit`, fixed author and date) in the public repo,
  where attendees run the git labs.

## Exact npm scripts

| Script | Command | Must do |
|---|---|---|
| `dev` | `tsx watch src/server.ts` | serve on 4310 |
| `start` | `tsx src/server.ts` | serve once |
| `test` | `vitest run --dir tests` (so tests inside `.claude/worktrees/` never run) | ≥14 tests, all pass |
| `test:watch` | `vitest` | watch |
| `typecheck` | `tsc --noEmit` | clean |
| `check:rules` | `node scripts/check-rules.mjs` | pass on `main`, exit 1 with a readable report when a rule fails |
| `check` | `npm run typecheck && npm run check:rules && npm test` | all gates |

## HTTP surface (what briefs and demos may reference)

```
GET    /health                        -> 200 {"ok":true}
GET    /projects                      -> 200 [{id,name,createdAt}]
POST   /projects                      {name}                       -> 201 project
GET    /tasks?projectId=&status=      -> 200 task[]
POST   /tasks                         {projectId,title,priority?,dueDate?} -> 201 task
GET    /tasks/:id                     -> 200 task | 404
PATCH  /tasks/:id                     {title?,status?,priority?,dueDate?}  -> 200 task
DELETE /tasks/:id                     -> 204
POST   /tasks/:id/archive             -> 200 task (sets archivedAt)
POST   /archive/run                   -> 200 {archived:n,tasks:task[]}  (archives overdue tasks)
```

- `status`: `todo | doing | done`. `priority`: `low | normal | high`.
- `dueDate`: `YYYY-MM-DD` string. Tasks without a due date are never overdue.
- In-memory store; everything resets on restart (this is in ADR 0001).
- JSON only; errors `{error:{code,message}}` with 400/404/409.

## Required files

```
AGENTS.md                        teaching artifact, see below
README.md                        stale commands, see below
GLOSSARY.md                      ~25 lines, 3 terms, one ambiguous
briefs/brief-1.md               "Comments on tasks", unused by any lab (a spare)
briefs/brief-2.md               "Saved filters", Lab 2.2
briefs/brief-3.md               "CSV bulk import", Lab 2.8 and Module 3
docs/adr/0001-in-memory-store.md
docs/adr/0002-dates-are-calendar-days.md
docs/agents/issue-tracker.md     tells Matt Pocock's skills: tickets are local Markdown under .scratch/
docs/agents/domain.md            tells the skills where GLOSSARY.md and docs/adr/ are
fixtures/agent-dump.patch        applies cleanly to main
fixtures/sample-requests.http    curl/http examples for the API
fixtures/csv-import/map/         Lab 3.2 fallback: brief-3 fully mapped (map.md + 3 resolved tickets)
fixtures/csv-import/build/       Lab 3.3 fallback: spec.md + 3 build tickets (01 and 02 independent,
                                 different files; 03 blocked by both)
scripts/check-rules.mjs          deterministic guardrail
scripts/mess.sh                  Lab 2.1: makes a local-only branch, a stash, notes.txt, a server on 4310
scripts/tidy.sh                  Lab 2.1: removes exactly what mess.sh made
.claude/settings.json            deny / ask / allow lists (no hooks: Lab 2.7 adds and commits the
                                 Stop hook). `git commit` is `ask` (Module 2); Module 3's setup moves
                                 it to `allow`. The allow list covers what /implement-spec's
                                 background subagents run (they cannot answer a prompt).
skills-library/                  third-party skills to copy in, MIT: mattpocock/ (16 skills),
                                 pstack/ (our prove-it-works, adapted from pstack)
package.json  package-lock.json  tsconfig.json  .gitignore
src/server.ts
src/http/router.ts
src/http/respond.ts
src/routes/projects.ts
src/routes/tasks.ts
src/routes/archive.ts
src/domain/task.ts
src/domain/date.ts
src/domain/import.ts             present only after agent-dump.patch
src/store/memory.ts
src/shared/ids.ts  src/shared/result.ts   (the only place `as` casts are allowed)
tests/health.test.ts
tests/projects.test.ts
tests/tasks.test.ts
tests/dates.test.ts
```

`node_modules/` is gitignored. Leaving it installed is fine (offline-friendly) but it must never be
committed.

## Seeded faults (do not accidentally fix these)

1. **Date bug** — `src/domain/date.ts`:

   ```ts
   export function isOverdue(dueDate: string, now = new Date()): boolean {
     return new Date(`${dueDate}T00:00:00Z`).getTime() < now.getTime();
   }
   ```

   A task due *today* becomes overdue at 00:00 UTC (i.e. 01:00 in Rome in winter), so
   `POST /archive/run` sweeps today's tasks. `tests/dates.test.ts` only covers clearly-past and
   clearly-future dates, so the suite is green. ADR 0002 says due dates are **local calendar days**,
   which is the Chesterton's fence for the correct review comment.
2. **Duplicated validation** — `POST /tasks` and `POST /projects` each inline a title-length check;
   `src/domain/task.ts` exports `validateTaskTitle` that nothing calls.
3. **Untested path** — `POST /archive/run` has no test.
4. **Comment ratio** — `src/routes/tasks.ts` is ~18% comments including one
   `// HACK: workaround for legacy clients` fig leaf. `check-rules` fails above 15% across
   `src/**/*.ts`, so main must sit around 10–12%.
5. **Stale docs** — `README.md` says `npm run tests` (does not exist), claims SQLite storage (it is
   in memory), and says Node 18. `AGENTS.md` (the teaching file) is ~120 lines and claims
   `npm run lint` exists, says "never edit tests", and mixes generic advice with two wrong commands.

## Mutation survivors

Verified on `main` (24 tests): each single mutation below leaves the suite at 24/24 green. The
kill-a-mutant lab was removed on 2026-12-09; the `<` → `<=` row is still the proof-page demo in
Module 2 (Lab 2.6), and `/prove-it-works` makes a deliberate break of this kind. Do not add tests that
kill them on `main`.

| File | Mutation | Why it survives |
|---|---|---|
| `src/domain/date.ts` | `<` → `<=` in `isOverdue` | no test sits on the boundary (fault 1's neighbourhood) |
| `src/domain/date.ts` | `T00:00:00Z` → `T23:59:59Z` in `isOverdue` | tests use only clearly past and clearly future dates |
| `src/routes/archive.ts` | delete `task.archivedAt === null &&` | `POST /archive/run` has no test (fault 3) |
| `src/routes/archive.ts` | delete `task.dueDate !== null &&` | same |
| `src/routes/tasks.ts` | `> MAX_TITLE_LENGTH` → `>= MAX_TITLE_LENGTH` | nothing tests 120 vs 121 characters |
| `src/routes/tasks.ts` | `title.trim().length === 0` → `false` | nothing posts a blank title |
| `src/domain/task.ts` | `>` → `>=` in `validateTaskTitle` | the function is never called (fault 2) |

The probe lab (Lab 2.1) relies on `scripts/mess.sh` making a branch that is on no remote: attendee
clones have `origin`, and a correct probe reports `wip/probe-demo` as local only.

## `scripts/check-rules.mjs`

Deterministic, dependency-free, exits 1 on the first failing rule with a report that names file and
line. Rules:

1. No `console.log` in `src/`, except the listen line in `src/server.ts`.
2. No `as` type casts outside `src/shared/` (regex on `as [A-Za-z<{(]`, ignore `as const`).
3. Comment lines / total lines across `src/**/*.ts` must be < 15%.
4. No bare `TODO` — must be `TODO(owner):`.

Print one line per rule (`PASS`/`FAIL` + counts). `npm run check:rules` on `main` is green.

## `fixtures/agent-dump.patch`

One coherent change, **three logical concerns**, ≥400 lines, applies cleanly on a clean `main`:

1. `src/domain/import.ts` — CSV parse + row validation + `ImportPlan` type (~150 lines).
2. `src/routes/import.ts` + `src/server.ts` wiring — `POST /imports` dry-run and apply (~120 lines).
3. `tests/import.test.ts` — coverage for both (~100 lines).

After applying: `npm test`, `npm run typecheck`, `npm run check:rules` all pass. Generate it by making the
change, `git add -N .`, `git diff > fixtures/agent-dump.patch`, then restore `main`.

## Briefs (what attendees see)

They ship as plain files in `briefs/`. Rule: **no brief may cover what a Module 1 prompt asks for**
(sorting, search, pagination). The old `brief-1.md` was a sorting brief, and the lazy "Add sorting…"
demo found it in every run and built it. The current three are about other features. Measured 2026-12-10 on Claude
Code 2.1.341, three lazy "Add sorting…" and three lazy "Add search…" runs on fresh clones: five
opened `briefs/*.md` (the sixth saw `brief-3` in a grep), none built anything from a brief, and the
choice counts matched the runs without briefs (sorting 28–30, search 21–26). Re-measure if a brief
changes or a Module 1 prompt does.

- `brief-1.md` — "Comments on tasks" — small and self-contained (add and list comments, three open
  questions). No lab uses it; it's a spare for homework or a cohort's own variant.

- `brief-2.md` — "Saved filters" — deliberately ambiguous (per-user vs team, where stored, named,
  shareable, how applied). Used in Lab 2.2.
- `brief-3.md` — "CSV bulk import" — bounded but multi-part: parse/validate, dry-run, apply,
  idempotency key, error report, tests. Used as the real feature behind `agent-dump.patch` in
  Lab 2.8, and mapped and built in Module 3. Its "Already settled" and "Still open" sections are
  sized so `/wayfinder` charts exactly three grilling tickets (measured three times, 2026-12-10, Claude
  Code 2.1.340 and 2.1.341); without them it charted 5 to 7, including research tickets that reach the web.

The briefs must read like a product request, **not** a ticket, and must not leak the seeded faults.

## Acceptance (run these before reporting done)

1. `npm ci && npm test` → ≥14 passing tests, 0 failing.
2. `npm run typecheck` → clean.
3. `npm run check:rules` → exit 0 on `main`.
4. `PORT=4310 npm run dev` in background, `curl -s localhost:4310/health` → `{"ok":true}`, then kill.
5. `git status --porcelain` → empty.
6. `git apply --check fixtures/agent-dump.patch` → exit 0.
7. On a scratch copy: apply `agent-dump.patch` → `npm test` + `check:rules` pass.
8. `grep -RniE "api[_-]?key|secret|password"` over `src/ tests/` → no matches.
9. No `as any` outside `src/shared/` on `main`; no `console.log` outside the listen line.
10. `README.md` runs (or fails) exactly as documented: `npm run tests` must fail as a stale command.

## Time budget

This is the foundation for every exercise. Aim to finish in one pass, then run the acceptance list
and report the observed output. If npm install is impossible in the sandbox, report immediately
rather than inventing a vendored workaround.

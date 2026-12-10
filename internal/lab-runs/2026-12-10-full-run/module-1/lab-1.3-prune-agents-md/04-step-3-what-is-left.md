# Step 3: what is left

Step 024 of the run · shell command · exit 0

## Command

```bash
wc -l AGENTS.md; cat AGENTS.md; echo; echo 'commands named that do not exist:'; for c in $(grep -oE 'npm run [a-z:]+' AGENTS.md | sort -u | awk '{print $3}'); do node -e 'process.exit(require("./package.json").scripts[process.argv[1]]?0:1)' $c || echo "  npm run $c"; done
```

## Output

```text
32 AGENTS.md
# AGENTS.md

## Commands

- `npm run check`: typecheck, then `check:rules`, then tests. Run it before calling a change done.
- `npm test`: the vitest suite, run once. For one file: `npx vitest run tests/tasks.test.ts`.
- `npm run dev`: API with file watching on port 4310. Set `PORT` to change the port.

There is no lint script. `README.md` lists `npm run tests`, but that script doesn't exist. Use `npm test`.

## Rules `npm run check:rules` enforces on `src/` (`scripts/check-rules.mjs`)

- No `console.log` except the "listening" line in `src/server.ts`.
- No `as` type assertions outside `src/shared/`. `as const` is allowed.
- Comment lines must stay under 15% of non-blank lines across `src/**/*.ts`.
- Every TODO is written `TODO(owner):`.

## Traps

- `POST /tasks/:id/archive` is defined twice, in `src/routes/tasks.ts` and in `src/routes/archive.ts`. The router takes the first match, and `src/server.ts` spreads `taskRoutes` before `archiveRoutes`, so only the copy in `tasks.ts` ever runs. Route order matters, even though the comment in `tasks.ts` says it doesn't.
- `isOverdue` in `src/domain/date.ts` compares against UTC midnight at the *start* of the due day, so `POST /archive/run` archives tasks that are due today. ADR 0002 (`docs/adr/0002-dates-are-calendar-days.md`) says a task is overdue only after its local day ends. Follow the ADR.
- `POST /tasks` also accepts `project_id` for an old mobile client (`src/routes/tasks.ts`). Don't remove it.
- `store` in `src/store/memory.ts` is a module-level singleton shared across tests. Call `store.reset()` in `beforeEach`.
- "Archived" (`archivedAt` is set) and "done" (`status: "done"`) are different things, but briefs sometimes use one word for both. Check `GLOSSARY.md` before you build from a brief.

## Conventions

- Issues and specs are markdown files under `.scratch/<feature>/`, not GitHub issues. See `docs/agents/issue-tracker.md`. Closing a ticket doesn't need a pull request.
- Don't edit a test to make a change pass. If the requirement changed, update the test in its own commit and explain why.
- A change to a public type needs an ADR in `docs/adr/`.
- No runtime dependencies. Ask before adding a dev dependency.
- Add every new endpoint to `fixtures/sample-requests.http`.

commands named that do not exist:
  npm run tests
```

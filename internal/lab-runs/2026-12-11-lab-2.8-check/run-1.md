# Run 1: /pr (39 s), then the check prompt (32 s)

```text
ba0e704 fix: reword comment that tripped the no-"as" guardrail
5afae6c add saved filters and run them through GET /tasks?filter=<id>
222f4a8 docs: glossary and ADR for saved filters (Lab 2.2)
fcbb2c4 chore: probe the repo at session start
```

## /pr

Here's the PR body for `module-2` → `main`. I haven't opened the PR.

````markdown
## Summary

Adds the **saved filter** (ADR 0003): a named set of task criteria, shared across the workspace, that anyone can run again with `GET /tasks?filter=<id>`.

```text
POST /saved-filters { name, criteria: { projectId?, status? } }
  require a name and a criteria object; reject an unknown status
  store the criteria (not the tasks they match) → 201

GET /tasks?filter=<id>
  start from the saved filter's criteria
  let ?projectId / ?status in the query override them
  list the tasks that match
```

```diff
 src/
 ├── routes/
+│   ├── saved-filters.ts     # POST /saved-filters
 │   └── tasks.ts             # GET /tasks reads ?filter=<id>
 ├── store/memory.ts          # + savedFilters map, create/find
 └── server.ts                # registers savedFilterRoutes
+docs/adr/0003-saved-filters-are-shared.md
 GLOSSARY.md                  # + Workspace, Saved filter
+scripts/probe.sh             # SessionStart hook in .claude/settings.json
```

## Evidence

Test: `returns only the tasks a saved filter matches`. It saves `{ projectId: Roadmap, status: doing }` and then runs it. The Roadmap project has one task in `doing` and one queued, and another project has one task in `doing`.

- **Before** (the new test run against `main`): `POST /saved-filters` returns `404`, not `201`. The test fails.
  **After** (`npm run check` on `module-2`): typecheck passes, all 4 rule checks pass, 25/25 tests pass. `GET /tasks?filter=<id>` returns exactly `[match.id]`.

## Merge Danger

**Door:** two-way

The store is in memory and nothing is migrated. Reverting the PR removes the route and the saved filters with it.

**Blast Radius:** small

- `GET /tasks` changed. Calls without `?filter` behave as before.
- An **unknown or stale `?filter=<id>` is silently ignored**, so the call returns every task (narrowed only by any other query params) and does not return a 404. A shared link to a deleted filter would show the whole board.
- ADR 0003 promises unique names and list/delete for saved filters. None of these are built yet. Two filters can share a name.
- The branch also adds a `SessionStart` hook that runs `scripts/probe.sh` for everyone who opens the repo in Claude Code. It is unrelated to saved filters, so consider splitting it into its own PR.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
````

**Problems the body flags:**
- **Unknown filter id:** `src/routes/tasks.ts:46` treats a missing saved filter as no filter at all, so the call returns every task. Returning a 404 would be safer. The fix is a few lines plus a test, and I can make it.
- **Missing pieces:** the ADR promises unique names and list/delete, but only creating and running a saved filter are built. Either add them to this PR or narrow the ADR's wording for now.
- **Unrelated hook:** commit `fcbb2c4` adds the `probe.sh` hook, which has nothing to do with saved filters.

**Not included:** the untracked `.claude/agents/reviewer.md` isn't committed, so it isn't in the PR.

Say the word if you want me to fix the unknown-id case or open the PR with `gh pr create`.

## Check this PR against our five rules…

I checked the PR body against the five rules. Two were missing, so I filled them in below.

| Rule | Before | Fix |
|---|---|---|
| **Why** | Missing. The body said what changed, not why anyone wants it. | Taken from `briefs/brief-2.md`, so I didn't need to ask you. |
| **How it was checked** | Present (failing test before, passing after) | Now says exactly what ran and what didn't. AGENTS.md asks for `npm run lint` and `npm run tests`, but neither script exists. |
| **What could break** | Present | No change |
| **One topic** | **Fails.** Commit `fcbb2c4` adds a `SessionStart` hook and `scripts/probe.sh`, which have nothing to do with saved filters. | Move that commit to its own PR. It only touches those two files, so it comes out cleanly. |
| **Safe to undo** | Present (two-way door) | Reworded to cover both the code and the data. |

The body below assumes the probe commit is gone from `module-2`. That needs a history rewrite, so I haven't done it. Say go and I'll move `fcbb2c4` to its own branch and drop it from `module-2`.

````markdown
## Why

The team keeps typing the same filters into `GET /tasks`, like "everything in
Support". A **saved filter** lets them save the criteria once under a name and
run them again. Sharing a filter is just sending its link (`briefs/brief-2.md`).

This is the first slice. It covers the two criteria `GET /tasks` already takes,
project and status. The brief's other examples ("high priority work that is not
done", "last week") need new task criteria first.

## Summary

Saved filters belong to the whole workspace, not to one person (ADR 0003).

```text
POST /saved-filters { name, criteria: { projectId?, status? } }
  require a name and a criteria object; reject an unknown status
  store the criteria (not the tasks they match) → 201

GET /tasks?filter=<id>
  start from the saved filter's criteria
  let ?projectId / ?status in the query override them
  list the tasks that match
```

```diff
 src/
 ├── routes/
+│   ├── saved-filters.ts     # POST /saved-filters
 │   └── tasks.ts             # GET /tasks reads ?filter=<id>
 ├── store/memory.ts          # + savedFilters map, create/find
 └── server.ts                # registers savedFilterRoutes
+docs/adr/0003-saved-filters-are-shared.md
 GLOSSARY.md                  # + Workspace, Saved filter
```

## Evidence

Test: `returns only the tasks a saved filter matches`. It saves `{ projectId:
Roadmap, status: doing }` and then runs it. The Roadmap project has one task in
`doing` and one queued, and another project has one task in `doing`.

- **Before** (the new test run against `main`): `POST /saved-filters` returns
  `404`, not `201`. The test fails.
  **After** (`npm run check` on this branch): typecheck passes, all 4 rule
  checks pass, 25/25 tests pass. `GET /tasks?filter=<id>` returns exactly
  `[match.id]`.

Not run: `npm run lint` and `npm run tests`, which AGENTS.md asks for. Neither
script exists in `package.json`. `npm test` ran as part of `npm run check`.

Not tested: an unknown filter id, a missing name, a bad status, or query
parameters overriding a saved filter's criteria.

## Merge Danger

**Door:** two-way

Reverting this PR removes the route. Saved filters live only in process memory,
so nothing is migrated and nothing stays behind.

**Blast Radius:** small

- `GET /tasks` changed. Calls without `?filter` behave as before.
- An **unknown or stale `?filter=<id>` is silently ignored**, so the call
  returns every task (narrowed only by any other query params) and does not
  return a 404. A shared link to a deleted filter would show the whole board.
- ADR 0003 promises unique names and list/delete for saved filters. None of
  these are built yet. Two filters can share a name.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
````

**Still open:**
- **Probe commit:** I need your go-ahead to split `fcbb2c4` out of `module-2`.
- **Unknown filter id:** if I fix this to return a 404 before the PR opens, that risk bullet goes away and the fix adds one test to "Not tested".
- **AGENTS.md:** it names `npm run lint` and `npm run tests`, which don't exist. Fixing that belongs in a separate small PR, not this one.
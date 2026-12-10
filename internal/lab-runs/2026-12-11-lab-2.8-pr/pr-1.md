# /pr run 1 (39 s)

`git log --oneline main..module-2` before:

```text
ba0e704 fix: reword comment that tripped the no-"as" guardrail
5afae6c add saved filters and run them through GET /tasks?filter=<id>
222f4a8 docs: glossary and ADR for saved filters (Lab 2.2)
fcbb2c4 chore: probe the repo at session start
```

Finished the checks. Here's the PR body:

````markdown
## Summary

Adds **saved filters**: named, workspace-wide task criteria (ADR 0003). Create one with `POST /saved-filters`, then run it with `GET /tasks?filter=<id>`.

```diff
 GET /tasks
   validate projectId, status
+  savedFilter = store.findSavedFilter(query.filter)
+  filter = { ...savedFilter.criteria }     # stored criteria first
   if projectId → filter.projectId          # query params override
   if status    → filter.status
   store.listTasks(filter)

+POST /saved-filters { name, criteria: { projectId?, status? } }
+  reject: non-object body, blank name, non-object criteria, bad status
+  → 201 { id: "flt_…", name, criteria, createdAt }
```

```diff
 src/
 ├── routes/
+│   ├── saved-filters.ts   # POST /saved-filters
 │   └── tasks.ts           # reads ?filter=<id>
 ├── store/memory.ts        # + savedFilters map, create/find
 └── server.ts              # registers savedFilterRoutes
+docs/adr/0003-saved-filters-are-shared.md
 GLOSSARY.md                # + Workspace, Open, Overdue, Week, Saved filter
+scripts/probe.sh           # SessionStart hook (.claude/settings.json)
```

## Evidence

- **Before** (new test run against `main`'s `src/`):
  `returns only the tasks a saved filter matches` fails: `POST /saved-filters` expected 201, got **404**
- **After** (`npm run check` on `module-2`): typecheck passes, all 4 check-rules pass, **25/25 tests pass**

```text
test: returns only the tasks a saved filter matches
  Roadmap: "Roadmap in progress" (doing), "Roadmap queued" (todo)
  Support: "Support in progress" (doing)
  save filter { projectId: Roadmap, status: doing }
  GET /tasks?filter=<id>  →  [ "Roadmap in progress" ]
```

## Merge Danger

**Door:** two-way

Additive endpoint and in-memory store. Nothing is persisted, so a revert loses nothing.

**Blast Radius:** small

- An **unknown `?filter=<id>` is silently ignored**, so `GET /tasks` returns *every* task instead of a 404. A mistyped or stale link shows the wrong data without any error.
- ADR 0003 says callers can **list, run and delete** filters and that **names are unique** across the workspace. This PR only adds create and run. There is no list, no delete and no uniqueness check, so two filters with the same name are both accepted.
- `scripts/probe.sh` adds a `SessionStart` hook to `.claude/settings.json` in the same PR. It only touches dev tooling and has no API impact, but it is out of scope for saved filters.
````

- **To get the "before" result:** I put back `main`'s versions of `server.ts`, `tasks.ts` and `memory.ts` just long enough to run the new test, then restored them. The working tree is back as it was; the only uncommitted item is `.claude/agents/`, which was already there and isn't in the PR.
- **Before you open the PR:** the unknown-filter fallback and the missing list, delete and name-uniqueness parts are worth fixing, or listing as follow-ups. You might also move the probe hook into its own PR.

I haven't pushed `module-2` or opened the PR. Tell me if you want me to.
# /pr run 2 (38 s)

`git log --oneline main..module-2` before:

```text
ba0e704 fix: reword comment that tripped the no-"as" guardrail
5afae6c add saved filters and run them through GET /tasks?filter=<id>
222f4a8 docs: glossary and ADR for saved filters (Lab 2.2)
fcbb2c4 chore: probe the repo at session start
```

Here's the PR body for `module-2` → `main`:

````markdown
## Summary

Adds the **saved filter**: a named set of task criteria that belongs to the **workspace**, not to a person (ADR 0003). You run one with `GET /tasks?filter=<id>`.

```diff
 POST /saved-filters                      # new: src/routes/saved-filters.ts
+  validate name (non-empty), criteria { projectId?, status? }
+  store.createSavedFilter(name, criteria)   → 201 { id: "flt_…", name, criteria, createdAt }

 GET /tasks
+  if ?filter=<id>
+    start from the saved filter's stored criteria
   ?projectId / ?status override the matching field
   list tasks matching filter
```

Also in this branch:

- `GLOSSARY.md`: adds **Workspace**, **Open**, **Overdue**, **Week** and **Saved filter**
- `docs/adr/0003-saved-filters-are-shared.md`
- `.claude/settings.json` + `scripts/probe.sh`: a SessionStart hook that runs a repo probe (dev tooling only, not part of the app)

## Evidence

New test: `tasks > returns only the tasks a saved filter matches`

```text
create "Roadmap in progress" (Roadmap, doing)   ← should match
create "Roadmap queued"      (Roadmap, todo)
create "Support in progress" (Support, doing)
POST /saved-filters { criteria: { projectId: Roadmap, status: doing } }  → 201
GET /tasks?filter=<id>  → only "Roadmap in progress"
```

- **Before** (test run against `main`'s `src/`):
  `FAIL … expected 404 to be 201` (`POST /saved-filters` does not exist)
- **After** (`npm test` on `module-2`):
  `Test Files 4 passed (4) · Tests 25 passed (25)`

## Merge Danger

**Door:** two-way

The new route and query param only add to the API. Saved filters live in the in-memory store, so there is no migration and a revert loses nothing that lasts.

**Blast Radius:** small

- `GET /tasks` without `?filter` behaves as before.
- `GET /tasks?filter=<unknown id>` **ignores the filter quietly and returns every task**. It does not return 404. A client with a stale link will see unfiltered results.
- The SessionStart hook runs `bash scripts/probe.sh` for anyone who opens the repo in Claude Code.
````

Things you may want to fix before opening the PR. I left them out of the body so it describes what the branch does now:

1. **An unknown filter id returns every task.** In `src/routes/tasks.ts:46`, an id that isn't found leaves `savedFilter` undefined, so the request runs with no saved criteria. A 404 is probably what you want, and no test covers this case.
2. **The ADR promises more than the code does.** ADR 0003 says every caller can **list, run and delete** saved filters, and that names are **unique across the workspace**. Only create and run are built, and nothing stops two filters having the same name.
3. **Unrelated change in the branch.** The probe hook (`fcbb2c4`) isn't part of saved filters. It could go in its own PR.

To get the "before" result, I temporarily checked out `main`'s `src/` and then put the branch's files back. `git status` shows only the untracked `.claude/agents/` folder, which was already there.
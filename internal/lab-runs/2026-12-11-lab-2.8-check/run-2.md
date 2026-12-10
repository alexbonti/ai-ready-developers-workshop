# Run 2: /pr (51 s), then the check prompt (30 s)

```text
b1669cd reject unsupported or non-string saved filter criteria
4fa86ed add saved filters applied via GET /tasks?filter=<id>
c40fd51 docs: glossary and ADR for saved filters (Lab 2.2)
db1dad3 chore: probe the repo at session start
```

## /pr

Here's the PR body for `module-2` → `main`:

````markdown
## Summary

A **saved filter** stores task criteria (not tasks) and belongs to the **workspace** (ADR 0003). You create one with `POST /filters` and run it with `GET /tasks?filter=<id>`.

```diff
 GET /tasks
+  if ?filter=<id>
+    saved filter not found → 404
+    return listTasks(saved.criteria)
   read ?projectId, ?status
   return listTasks(...)
```

```text
POST /filters  { name, criteria }
  body not an object          → 400
  name blank                  → 400
  criteria not an object      → 400
  key ∉ {projectId, status}   → 400 "unsupported criteria: …"   # rejected, never silently dropped
  value not a string          → 400
  status ∉ todo|doing|done    → 400
  → 201 SavedFilter { id: flt_…, name, criteria, createdAt }
```

```diff
 src/
 ├── routes/
+│   └── filters.ts        # POST /filters
 │   └── tasks.ts          # GET /tasks?filter=<id>
 ├── store/memory.ts       # + savedFilters map, create/find
 └── server.ts             # registers filterRoutes
+docs/adr/0003-saved-filters-are-shared.md
 GLOSSARY.md               # + Workspace, Open, Overdue, Week, Saved filter
+scripts/probe.sh          # SessionStart hook in .claude/settings.json
```

## Evidence

- **Before:** the branch's tests run against `main`'s `src/`
  ```text
  × lists only the tasks a saved filter matches
  × rejects a saved filter with an unsupported criterion
  × rejects a saved filter whose status is not a string
  × rejects a saved filter whose projectId is not a string
  Tests  4 failed | 24 passed (28)
  ```
  **After:** `npm run check` on `module-2`
  ```text
  typecheck ✓   check-rules: All rules passed.
  Tests  28 passed (28)
  ```

## Merge Danger

**Door:** two-way

Additive only. No existing route changes behaviour unless the caller sends `?filter=`. Saved filters live in the in-memory store, so a revert loses nothing durable.

**Blast Radius:** small

- `GET /tasks?filter=…` now takes priority: any `projectId`/`status` sent with it is ignored.
- The new `SessionStart` hook runs `scripts/probe.sh` in every contributor's Claude Code session.
````

I ran the "before" evidence for real: I put the branch's tests on `main`'s source in a temporary worktree, which I then removed. The "after" is a real `npm run check`.

The code doesn't yet do everything ADR 0003 says. You may want to fix this or mention it before opening the PR:
- **No way to list or delete:** the ADR says every caller can list, run and delete every saved filter. This PR only adds create and run, with no `GET /filters` or `DELETE /filters/:id`.
- **Names aren't unique:** the ADR says names are unique across the workspace, but `createSavedFilter` doesn't check for duplicates, and no test covers it.
- **Unrelated changes:** the branch also carries `scripts/probe.sh` and the hook that runs it at session start. They have nothing to do with saved filters, so consider splitting them out.

I haven't opened the PR. Tell me if you want me to push `module-2` and create it with `gh pr create`.

## Check this PR against our five rules…

Checked against your five rules. Four were missing or incomplete. I didn't need to ask you about the why, because `briefs/brief-2.md` states it.

| Rule | Status in the draft |
|---|---|
| **Why** | **Missing.** The body says what the PR does but not why anyone wants it. |
| **How it was checked** | Present. The new tests fail on `main` and pass on this branch, and `npm run check` is green. |
| **What could break** | **Incomplete.** It left out four things. Saved filters vanish on restart, which breaks shared links. A typo in `projectId` is accepted and quietly returns `[]`. Duplicate names are allowed even though ADR 0003 forbids them. And `?filter=` overrides `projectId`/`status`. |
| **One topic** | **Fails.** Commit `db1dad3` adds `scripts/probe.sh` and a `SessionStart` hook for everyone's sessions. That has nothing to do with saved filters. |
| **Safe to undo** | **Incomplete.** "Two-way door" is right, but the draft didn't say that shared filter links stop working after a revert. |

There's also a gap in the why. The brief gives three filters the team keeps retyping, and this PR covers only one of them. "High priority work that is not done" needs priority and open criteria, and "last week" needs a date criterion. The body should say so plainly.

Revised body. It assumes `db1dad3` is moved to its own PR:

````markdown
## Why

The team keeps retyping the same `GET /tasks` filters (brief 2). This PR lets them save the criteria once, give them a name, and run them again by id. ADR 0003 makes saved filters workspace-wide, so sharing one means sending its link.

This slice covers one of the brief's three examples:

| Example from brief 2 | Covered? |
|---|---|
| "everything in Support" | ✅ `{ projectId }` |
| "high priority work that is not done" | ❌ needs `priority` and **open** criteria |
| "the tasks I meant to finish last week" | ❌ needs a due-date / **week** criterion |

Unsupported criteria get a 400, so nobody saves a filter that matches more tasks than they meant.

## Summary

Create a saved filter with `POST /filters`. Run it with `GET /tasks?filter=<id>`.

```diff
 GET /tasks
+  if ?filter=<id>
+    saved filter not found → 404
+    return listTasks(saved.criteria)
   read ?projectId, ?status
   return listTasks(...)
```

```text
POST /filters  { name, criteria }
  body not an object          → 400
  name blank                  → 400
  criteria not an object      → 400
  key ∉ {projectId, status}   → 400 "unsupported criteria: …"
  value not a string          → 400
  status ∉ todo|doing|done    → 400
  → 201 SavedFilter { id: flt_…, name, criteria, createdAt }
```

```diff
 src/
 ├── routes/
+│   └── filters.ts        # POST /filters
 │   └── tasks.ts          # GET /tasks?filter=<id>
 ├── store/memory.ts       # + savedFilters map, create/find
 └── server.ts             # registers filterRoutes
+docs/adr/0003-saved-filters-are-shared.md
 GLOSSARY.md               # + Workspace, Open, Overdue, Week, Saved filter
```

## Evidence

- **Before:** this branch's tests run against `main`'s `src/`
  ```text
  × lists only the tasks a saved filter matches
  × rejects a saved filter with an unsupported criterion
  × rejects a saved filter whose status is not a string
  × rejects a saved filter whose projectId is not a string
  Tests  4 failed | 24 passed (28)
  ```
  **After:** `npm run check` on this branch
  ```text
  typecheck ✓   check-rules: All rules passed.
  Tests  28 passed (28)
  ```

## Merge Danger

**Door:** two-way

Additive only. Nothing changes unless a caller sends `?filter=` or calls `/filters`. A revert deletes the routes, and any links people have shared then return 404.

**Blast Radius:** small

What could break:
- **Filters don't survive a restart.** They live in the in-memory store, so every restart wipes them and shared links return 404.
- **A wrong `projectId` fails silently.** `POST /filters` doesn't check that the project exists, so a typo saves fine and always returns `[]`.
- **Duplicate names are allowed.** ADR 0003 says names are unique across the workspace, but this PR doesn't enforce that.
- **`?filter=` wins over other parameters.** If a call sends `projectId` or `status` alongside it, they're ignored without a warning.
- **Listing and deleting aren't here yet.** ADR 0003 promises both. This PR adds only create and run.
````

To make "one topic" true, the branch itself has to change, not just the body. `db1dad3` (probe script + hook) is its own commit, so the fix is to rebase it out of `module-2` and open it as a separate PR. That rewrites the branch history, so I haven't done it. Should I?
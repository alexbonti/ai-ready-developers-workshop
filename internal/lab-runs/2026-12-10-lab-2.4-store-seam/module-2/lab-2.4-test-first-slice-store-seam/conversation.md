# Lab 2.4 · Test-first slice (store seam): the conversation

Every prompt (typed by the attendee, or a scripted answer) and what Claude said back, in order.
Tool calls are left out; the step pages and transcripts have them.

## Step 2: build

**Prompt:**

```text
/tdd Save a filter, then GET /tasks?filter=<id> returns only the tasks it matches.
```

**Claude:**

I'll start by reading the codebase, the glossary and the saved-filters ADR, then propose seams.
Saved filters don't exist yet. I'll check the brief and workbook for the expected API shape.
I read the code, `GLOSSARY.md` and ADR 0003 (saved filters are shared across the workspace and store the same criteria `GET /tasks` accepts). Saved filters don't exist in the code yet. So this slice needs a create endpoint, a store for saved filters, and a `filter` parameter on `GET /tasks`.

The skill says no test gets written until we agree where the tests go, so here's my proposal.

## Proposed seams

**1. HTTP, end to end: create a saved filter, then `GET /tasks?filter=<id>`** (recommended, primary)
- The test starts the real app on a random port, like `tests/tasks.test.ts`. It creates two projects and tasks in mixed statuses, then calls `POST /saved-filters` with `{ "name": "Roadmap todo", "criteria": { "projectId": "...", "status": "todo" } }`. Finally it checks that `GET /tasks?filter=<id>` returns exactly the matching task IDs.
- **Catches:** the route wiring, that the criteria are stored rather than the matching tasks (per the glossary), and that running the filter uses the same matching as `GET /tasks`. It also catches a filter that silently returns every task.
- **Misses:** criteria validation edge cases and name uniqueness. Those are later slices.

**2. HTTP failure path: `GET /tasks?filter=<unknown-id>` returns 404** with `{ error: { code, message } }`
- `AGENTS.md` asks for at least one failure path per endpoint.
- **Catches:** an unknown ID falling through to the unfiltered list, which is the dangerous silent failure.
- **Misses:** nothing else in this slice.

**Not proposed:** a unit seam on the store or a pure matching function. The HTTP seam already covers that behaviour. Testing the store directly would tie the tests to the implementation, which is what ADR 0001 wants to keep swappable.

## Decisions I need from you before the first test

1. **Path and payload:** I suggest `POST /saved-filters` with `{ name, criteria }`. `/saved-filters` matches the glossary term; it says to avoid "view" and "preset". Or would you rather use `/filters` with the criteria as top-level fields?
2. **Unknown filter ID:** should it return 404 `not_found` (my suggestion) or 400?
3. **`filter` combined with other parameters**, e.g. `?filter=x&status=done`: should I leave it out of this slice? If it has to be handled now, I'd return 400.

Once you confirm the seams and these three answers, I'll write the first test (seam 1), run it to see it fail, and make it pass. Then I'll do seam 2 the same way.

--- turn: 26 s, 4 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0

---

## Step 2: the pair picks the store seam (scripted) (same session)

**Prompt:**

```text
Test at the store function. It's quicker to run, and we want the matching logic pinned first. Write the one test, show it failing, and wait.
```

**Claude:**

I'll write the test in the store's existing style. It seeds tasks through the store's public functions, saves a filter, and runs it by ID.
I wrote one store-level test, and it fails as expected. I haven't written any code to make it pass yet.

**Test:** `tests/saved-filters.test.ts` — "running a saved filter returns only the tasks its criteria match"
- It adds three tasks: Roadmap/todo, Roadmap/done and Support/todo.
- It saves a filter with criteria `{ projectId: Roadmap, status: 'todo' }`.
- It expects `store.runSavedFilter(id)` to return exactly `[match]`, the Roadmap/todo task. Each of the other two tasks fails one criterion, so a filter that checks only project or only status would fail the test.

**Red:**
```
× saved filters > running a saved filter returns only the tasks its criteria match
  → TypeError: store.createSavedFilter is not a function
```

It fails because saved filters don't exist yet, not because the matching is wrong. Once the two functions exist, the `toEqual([match])` assertion is what tests the matching.

This test sets the store's API: `createSavedFilter({ name, criteria })` returns a record with an `id`, and `runSavedFilter(id)` returns the matching tasks.

One conflict: `AGENTS.md` says tests "start the real HTTP app on a random port", and this test calls the store directly. That's your call and fine for this slice, but `GET /tasks?filter=<id>` still has no test. When it's time I'd add the HTTP test as its own slice.

Next is the smallest store change to make it pass, on your word.

--- turn: 23 s, 3 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0

---

## Step 2: go (same session)

**Prompt:**

```text
go
```

**Claude:**

The test passes now, and so does everything else: the full suite (25 tests in 5 files) and `npm run typecheck`.

**Change (all in `src/store/memory.ts`):**
- I added a `SavedFilter` type: `{ id, name, criteria }`, where `criteria` uses the same `TaskFilter` type that `GET /tasks` uses.
- I added a third map for saved filters, which `reset()` now clears too.
- `createSavedFilter({ name, criteria })` stores a copy of the criteria under a new `flt_` ID.
- `runSavedFilter(id)` looks up the saved filter and runs its criteria through the existing `listTasks`. Saved filters and `GET /tasks` therefore share one matching path, as ADR 0003 asks.

**Untested choice:** `runSavedFilter` returns `undefined` for an unknown ID rather than `[]`. I did that so the route can return a 404 later instead of silently sending back an empty list. No test checks it yet.

**Not done yet:** there's no HTTP route (`POST /saved-filters` or `GET /tasks?filter=<id>`), and no name validation or uniqueness check. Nothing is committed.

I'd make the next slice the HTTP end-to-end test for `GET /tasks?filter=<id>`, which is your original goal. The unknown-ID 404 would come after that. Should I write that test and show it failing?

--- turn: 27 s, 6 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0

---

## Step 2: go (same session)

**Prompt:**

```text
go
```

**Claude:**

I'll add the HTTP test next to the store test, using the same server setup as `tests/tasks.test.ts`.
I added the HTTP test, and it fails. I haven't written any code to make it pass yet.

**Test:** in `tests/saved-filters.test.ts`, "GET /tasks?filter=<id> returns only the tasks the saved filter matches". It runs against the real app on a random port and sets everything up through the API:
- It creates the same three tasks as the store test, using `POST /projects`, `POST /tasks` and `PATCH /tasks/:id`.
- It saves the filter with `POST /saved-filters`, sending `{ name, criteria }`.
- It expects `GET /tasks?filter=<id>` to return status 200 and only the Roadmap/todo task.

**Red:**
```
AssertionError: expected [ Array(3) ] to deeply equal [ 'tsk_399e79da' ]
+   "tsk_641f0c4b",
+   "tsk_44bf3dbf",
```

All three tasks came back for two reasons. `POST /saved-filters` doesn't exist, so the saved filter's ID is undefined. And `GET /tasks` ignores a `filter` parameter it doesn't recognise, so it returned the full list. That's the silent failure I flagged earlier: today, a bad filter ID gets every task back.

**One unconfirmed choice:** the test uses `POST /saved-filters` with `{ name, criteria: { projectId, status } }`. You never picked between that and `/filters`, so tell me if you want the other.

To make it pass I'd add the minimal route, `POST /saved-filters`, in a new `src/routes/saved-filters.ts` and register it in `src/server.ts`. Then `GET /tasks` would read `filter` and call `store.runSavedFilter`. Say go and I'll do it.

--- turn: 29 s, 5 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0

---

## Step 2: go (same session)

**Prompt:**

```text
go
```

**Claude:**

`GET /tasks?filter=<id>` now returns only the tasks the saved filter matches. Both saved-filter tests pass, along with the full suite (26 tests), `npm run typecheck` and `npm run check:rules`.

**Changes:**
- **New `src/routes/saved-filters.ts`:** adds `POST /saved-filters`. It reads `name` and `criteria` (`projectId` and `status`), calls `store.createSavedFilter`, and returns 201.
- **`src/server.ts`:** registers the new route.
- **`src/routes/tasks.ts`:** when the request has `?filter=<id>`, `GET /tasks` runs `store.runSavedFilter` and returns its tasks. The existing `projectId` and `status` handling is unchanged.

**Code no test covers yet:**
- **Unknown filter ID:** `GET /tasks` returns 404 `not_found` with "saved filter not found". The handler had to do something when `runSavedFilter` returns `undefined`. This is the planned next slice, and it's where the old silent "return everything" behaviour gets locked out.
- **Input checks in `POST /saved-filters`:** it rejects a body that isn't an object, a missing `name`, a `criteria` that isn't an object, and an invalid `status`. That's more than the test needed, but `AGENTS.md` says to validate payloads before touching the store. Each check needs a failing test of its own.
- **`filter` combined with other parameters:** with `?filter=x&status=done`, the saved filter wins and the other parameters are silently ignored. You haven't decided on this yet.

**Still open for this feature:** name uniqueness (ADR 0003), listing and deleting saved filters, and adding the endpoint to `fixtures/sample-requests.http` as `AGENTS.md` asks. Nothing is committed.

Next I'd write the test for the unknown-ID 404 (it will pass straight away since the handler already does it; I'd break the code briefly to see it fail) and stop there. Or I can commit this slice first if you'd rather.

--- turn: 35 s, 8 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0

---

## Step 3: commit the slice (same session)

**Prompt:**

```text
Commit this slice with a conventional commit message.
```

**Claude:**

I'm committing only the five files from this slice. `.claude/settings.json` was already modified before this session, so I'm leaving it out.
I committed the slice on the `slice` branch as `0dba192`: **feat: add saved filters and run them via GET /tasks?filter=<id>**.

- **Files in the commit:** `src/routes/saved-filters.ts`, `src/routes/tasks.ts`, `src/server.ts`, `src/store/memory.ts` and `tests/saved-filters.test.ts`.
- **Left out:** `.claude/settings.json`, which had uncommitted changes before this session. It's still modified in your working tree.
- **Untested claim:** the commit message says an unknown ID returns 404. The code does that, but no test covers it yet. The next slice adds that test.

Nothing has been pushed.

--- turn: 12 s, 3 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0

---

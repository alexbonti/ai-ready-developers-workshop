# Step 2: the pair picks the store seam (scripted) (same session)

Step 008 of the run · Claude prompt · exit 0

## Prompt

```text
Test at the store function. It's quicker to run, and we want the matching logic pinned first. Write the one test, show it failing, and wait.
```

## What Claude did and said

```text
I'll write the test in the store's existing style. It seeds tasks through the store's public functions, saves a filter, and runs it by ID.
[tool] Write {"file_path":"<scratch>
[tool] Bash cd "<scratch>" && npx vitest run tests/sav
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
```

Full transcript (stream-json): `transcripts/008.jsonl.gz`

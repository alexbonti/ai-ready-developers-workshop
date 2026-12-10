# Step 2: go (same session)

Step 010 of the run · Claude prompt · exit 0

## Prompt

```text
go
```

## What Claude did and said

```text
[tool] Read {"file_path":"<scratch>
[tool] Edit {"replace_all":false,"file_path":"<home>/AppData/Local/Temp/claude/s/470042222178/scratchp
[tool] Edit {"replace_all":false,"file_path":"<home>/AppData/Local/Temp/claude/s/470042222178/scratchp
[tool] Edit {"replace_all":false,"file_path":"<home>/AppData/Local/Temp/claude/s/470042222178/scratchp
[tool] Bash cd "<scratch>" && npx vitest run tests/sav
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
```

Full transcript (stream-json): `transcripts/010.jsonl.gz`

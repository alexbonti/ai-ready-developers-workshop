# Step 2: go (same session)

Step 012 of the run · Claude prompt · exit 0

## Prompt

```text
go
```

## What Claude did and said

```text
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Write {"file_path":"<scratch>
[tool] Edit {"replace_all":false,"file_path":"<home>/AppData/Local/Temp/claude/s/470042222178/scratchp
[tool] Edit {"replace_all":false,"file_path":"<home>/AppData/Local/Temp/claude/s/470042222178/scratchp
[tool] Edit {"replace_all":false,"file_path":"<home>/AppData/Local/Temp/claude/s/470042222178/scratchp
[tool] Bash cd "<scratch>" && npx vitest run tests/sav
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
```

Full transcript (stream-json): `transcripts/012.jsonl.gz`

# Step 2: go (same session)

Step 011 of the run · Claude prompt · exit 0

## Prompt

```text
go
```

## What Claude did and said

```text
I'll add the HTTP test next to the store test, using the same server setup as `tests/tasks.test.ts`.
[tool] Read {"file_path":"<scratch>
[tool] Edit {"replace_all":false,"file_path":"<home>/AppData/Local/Temp/claude/s/470042222178/scratchp
[tool] Edit {"replace_all":false,"file_path":"<home>/AppData/Local/Temp/claude/s/470042222178/scratchp
[tool] Bash cd "<scratch>" && npx vitest run tests/sav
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
```

Full transcript (stream-json): `transcripts/011.jsonl.gz`

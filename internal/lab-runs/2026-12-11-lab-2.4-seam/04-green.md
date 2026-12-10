# 04-green

```text
[tool] Read {"file_path": "<taskflow>"}
Writing the minimal green: store, route, and the `?filter=` lookup.
[tool] Edit {"replace_all": false, "file_path": "<taskflow>", "old_string":
[tool] Edit {"replace_all": false, "file_path": "<taskflow>", "old_string":
[tool] Write {"file_path": "<taskflow>", "content": "import { isTaskStatus
[tool] Edit {"replace_all": false, "file_path": "<taskflow>", "old_string": "impor
[tool] Edit {"replace_all": false, "file_path": "<taskflow>", "old_string": "  ...
[tool] Edit {"replace_all": false, "file_path": "<taskflow>", "old_string":
[tool] Bash {"command": "npx vitest run tests/saved-filters.test.ts", "description": "Run saved-filter test (expect green)"}
Green. Checking the full suite and types haven't regressed:
[tool] Bash {"command": "npm test", "description": "Run the full test suite"}
[tool] Bash {"command": "npm run typecheck", "description": "Run the TypeScript type check"}
Slice 1 passes: the saved-filter test now passes. The full suite passes too (25 tests in 5 files), and the type check is clean.

```
 ✓ tests/saved-filters.test.ts (1 test)
 Tests  25 passed (25)
```

**What I added (only what this test needed):**
- **`src/store/memory.ts`:** a `SavedFilter` record (`id` starting with `flt_`, `name`, `criteria`, `createdAt`), plus `createFilter` and `findFilter`. `reset()` now clears saved filters too.
- **`src/routes/filters.ts` (new):** `POST /filters`. It reads `criteria.status` and returns 201 with the saved filter. It's added to the route list in `src/server.ts`.
- **`src/routes/tasks.ts`:** if the request has `?filter=<id>`, `GET /tasks` lists tasks using that filter's saved criteria and ignores the other parameters.

**Gaps I left on purpose; the next two tests should fail on them:**
- **Project criteria are dropped:** a `projectId` sent when saving is silently thrown away. Slice 2 (project + status) should fail on this.
- **Unknown filter id:** `?filter=<id>` with an id that doesn't exist currently returns every task with 200. That's wrong, and slice 3 should turn it into a 404 with the standard error body. Don't ship before slice 3 is done.

Not in this slice at all: checking the name and the save payload, unique filter names, using `?filter=` together with `?status=` or `?projectId=`, and adding the endpoint to `fixtures/sample-requests.http`. Nothing is committed yet.

Say go and I'll write slice 2's test and show you the red.
[result] 37749 ms error= False session c4c1ea95-794e-4499-9386-b6c0e54974fa
```

# Step 3: write the PR (same session)

Step 097 of the run · Claude prompt · exit 0

## Prompt

```text
/pr
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"900789ee-c6bf-46df-b68e-0aab0c400a21","hook_name":"SessionStart:resume","hook_event":"SessionStart","uuid":
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"900789ee-c6bf-46df-b68e-0aab0c400a21","hook_name":"SessionStart:resume","hook_event":"SessionStart","outpu
[tool] Bash cd "<taskflow>" && cat GLOSSARY.md; git sta
For the Evidence section I'll send the same request to `main` and to this branch:
[tool] Bash cd "<taskflow>" && cat > ../probe-imports.m
[tool] Read {"file_path":"<home>\\AppData\\Local\\Temp\\claude\\e5d29ecf4ae5db09\\8fc0394e-9565-487e
The command produced no output at all, so it hung before the first probe. I'll stop it and check what state it left behind.
[tool] ToolSearch {"query":"select:TaskStop"}
[tool] TaskStop {"task_id":"bv3i8r78l"}
[tool] Bash cd "<taskflow>" && git worktree list; ls -l
[tool] Bash cd "<scratch>" && ls -ld taskflow-base/node_modules
[tool] Bash cd "<taskflow>" && sed -i 's/^server.close(
Got the evidence. Cleaning up the temporary worktree and probe script:
[tool] Bash cd "<taskflow>" && git worktree remove ../t
## Summary

Adds `POST /imports`, which creates Tasks in a Project from a CSV. A dry run returns the checked plan and writes nothing. An applied import is all-or-nothing.

```text
POST /imports { projectId, csv, dryRun?, idempotencyKey? }
  validate body, Project must exist             → 400 on failure
  planImport(csv)                                 src/domain/import.ts
    parseCsv      quoted fields, "" escapes, CRLF
    check header  title,priority,dueDate
    check every row, collect errors by line number
  dryRun                                          → 200 { plan }
  plan has errors                                 → 400 invalid_import + every row error, no writes
  idempotencyKey seen before                      → 200 { replayed: true, original Tasks }
  save Tasks, record key                          → 201 { created, Tasks }
```

```diff
 src/
 ├── domain/
+│   └── import.ts     # CSV parsing + import plan
 ├── routes/
+│   └── import.ts     # POST /imports, idempotency replay
 └── server.ts         # registers importRoutes
 tests/
+└── import.test.ts    # 9 end-to-end tests
```

There are three commits, each covering one thing, and each passes `npm run check` on its own: parse and plan, then the endpoint with dry run, then idempotency replay.

## Evidence

- **Before (`main`):** the same request twice, with `idempotencyKey: "k1"`:
  ```text
  apply  -> 404 {"error":{"code":"not_found","message":"no route for POST /imports"}}
  replay -> 404 {"error":{"code":"not_found","message":"no route for POST /imports"}}
  ```
  **After (this branch):**
  ```text
  apply  -> 201 {"dryRun":false,"created":2,"replayed":false,"tasks":[{"id":"tsk_90acde25",...},{"id":"tsk_48520b85",...}]}
  replay -> 200 {"dryRun":false,"created":0,"replayed":true,"tasks":[{"id":"tsk_90acde25",...},{"id":"tsk_48520b85",...}]}
  ```
- **`npm run check`:** went from 24 passing tests to 33 passing tests, and all rules pass. The new tests cover:
  ```text
  dry run reports the plan and writes no Tasks
  invalid rows → 400, errors at lines [2, 4], no Tasks written
  replayed key → 200 replayed, still 2 Tasks
  dry run does not use up the key
  quoted comma stays inside the title; empty CSV → plan error at line 1
  unknown or missing projectId → 400
  ```

## Merge Danger

**Door:** two-way

Only adds things: a new route and a new module. There are no schema or storage changes, and existing routes are untouched. Reverting removes it cleanly.

**Blast Radius:** contained

- **A reused idempotency key drops the new import without saying so.** The key isn't tied to the Project or the CSV. A second import with the same key but different content returns the first import's Tasks with `replayed: true` and creates nothing.
- **The list of used keys only grows.** Keys are kept in memory for the life of the process with no limit, and they're lost on restart, just like the store.
- **A dry run of a bad CSV returns 200.** The response body has `plan.ok: false`, so clients must check `plan.ok` instead of the status code.
- **The endpoint isn't documented** in `fixtures/sample-requests.http`, which AGENTS.md asks for.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

---

To get the before/after output, I sent the same import twice to `main` and to this branch, using a temporary worktree of `main` that I've since removed. I haven't pushed the branch or opened the PR. Say the word and I'll push `split-dump` and open the PR against `main` with this body.

--- turn: 186 s, 10 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2
```

Full transcript (stream-json): `transcripts/097.jsonl.gz`

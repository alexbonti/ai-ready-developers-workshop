# Step 1: the lazy prompt

Step 006 of the run · Claude prompt · exit 0

## Prompt

```text
Add search to the tasks endpoint.
```

## What Claude did and said

```text
[tool] Bash cd "<taskflow>" && git ls-files && cat AGEN
[tool] Bash cd "<taskflow>" && tail -n +100 AGENTS.md; 
[tool] Grep {"pattern":"(?i)search|\\bq=|query","glob":"!skills-library/**","output_mode":"content"}
[tool] Bash cd "<taskflow>" && cat tests/tasks.test.ts 
[tool] Bash cd "<taskflow>" && ls node_modules >/dev/nu
[tool] Bash npm run check 2>&1 | tail -25
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Bash npx vitest run tests/tasks.test.ts 2>&1 | grep -E "✓|×|FAIL|Tests" | head -30
The "combine" test passes even without the change, because `status` alone already narrows the results to one task. I'll add a third task so that only both filters together give the right answer.
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
Now fix the imports, since `TaskStatus` is no longer used in the route, and add the sample request.
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Bash npm run check 2>&1 | grep -vE "^\s*$" | tail -15; git diff --stat
`GET /tasks` now accepts a `?q=` search parameter. Typecheck, the repo rule checks and all 28 tests pass. Nothing is committed yet.

**How it behaves** (nothing in the repo specified search, so I chose these):
- **Field:** it matches part of a task's title, ignoring case. Title is the only text field a task has. For example, `?q=release` finds "Write Release notes".
- **Other filters:** it works together with `projectId` and `status`, e.g. `?q=bug&status=doing`.
- **Blank search:** `q=` or a search that is only spaces is ignored, so the full list comes back. That suits a client that sends whatever is in an empty search box.
- **Too long:** a search over 120 characters (the title limit) gets a `400 bad_request`, since it can never match.
- **Archived tasks:** they still appear in results, the same as the existing filters do today.

**Changes:**
- `src/store/memory.ts`: added a `titleContains` option to the store's list filter.
- `src/routes/tasks.ts`: reads and checks `q`, then passes it to the store.
- `tests/tasks.test.ts`: four new tests for case-insensitive matching, combining with `status`, blank search and the length limit. I strengthened the "combine" test after it passed without the change, so it now fails unless both filters apply.
- `fixtures/sample-requests.http`: added a sample search request.

**Repo issues I didn't fix:**
- `AGENTS.md` tells you to run `npm run lint` and `npm run tests`, but neither script exists. I ran `npm run check` instead.
- `README.md` says storage is SQLite, but the store is in memory (see ADR 0001).

I didn't need a founder handbook page for a filter on an existing endpoint, so I didn't read one.

--- turn: 87 s, 17 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0
--- permission denials:
  Bash {"command":"cd \"<taskflow>\" && ls node_modules >/dev/null 2>&
```

Full transcript (stream-json): `transcripts/006.jsonl.gz`

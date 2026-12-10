# Step 2: build

Step 057 of the run · Claude prompt · exit 0

## Prompt

```text
/tdd Save a filter, then GET /tasks?filter=<id> returns only the tasks it matches.
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"889deb5a-8866-42e2-bf3b-1d7491f82bbd","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid"
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"889deb5a-8866-42e2-bf3b-1d7491f82bbd","hook_name":"SessionStart:startup","hook_event":"SessionStart","outp
[tool] Bash cd "<taskflow>" && git ls-files && cat GLOS
[tool] Bash cd "<taskflow>" && cat AGENTS.md docs/adr/0
[tool] Bash cd "<home>/Documents/GitHub/founder-handbook" 2>/dev/null && grep -n -i "test" reference/coverage.md | head -2
[tool] Read {"file_path":"<home>/Documents/GitHub/founder-handbook/04-engineering/testing-strategy.md"
[HOOK] 1 # Testing strategy 2 3 Read this when deciding what to test, at which layer, and when it runs. 4 5 **Rule: a green check proves only what it measured. Ask wha
Before I write any test, the TDD skill asks me to confirm with you where the tests go. I've read `GLOSSARY.md`, ADR 0003, `AGENTS.md` and the task routes and tests. I also read the handbook's testing page (`04-engineering/testing-strategy.md`). Its rule "test what the real client does" matches the repo's own policy: start the real app and call it with `fetch`. I'm following both.

## Proposed seams

The public interface is the HTTP API, so every test calls the running app over HTTP. No test reads the store directly, and no test mocks anything.

| # | Seam | What it catches | What it misses |
|---|---|---|---|
| 1 | **Save, then apply:** `POST /saved-filters` with `{name, criteria: {status}}`, then `GET /tasks?filter=<id>` returns only the matching tasks | The core path: the filter is stored, found by its id, and its criteria are applied. This is your request and the first slice. | Bad input, and `projectId` criteria |
| 2 | **`GET /tasks?filter=` errors:** an unknown or empty id returns `400`, and `filter` sent with `status` or `projectId` returns `400` | The ADR rules for applying a filter, so a bad id can't quietly return every task | How saved criteria are checked |
| 3 | **`POST /saved-filters` checks:** empty `criteria`, an unknown key, a bad `status` or an unknown `projectId` return `400`. A duplicate name returns `409`. | That saving reuses the `GET /tasks` criteria checks (ADR: "same parser") | Applying the filter |
| 4 | **Applying works out tasks afresh:** a task created or changed after the filter was saved shows up when the filter is applied. Archived tasks still match. | The ADR rule that a filter stores criteria, not results | — |

## Order

One test, then just enough code to pass it, then the next: 1 → 2 → 3 → 4. Slice 1 adds the saved-filter store methods, the new routes and the `filter` branch on `GET /tasks`. I'll pull the criteria parser out of the current `GET /tasks` handler only when slice 3 needs it, not before.

## Questions

1. **Are seams 1–4 right?** Should I drop or add any?
2. **`GET /saved-filters`** is in the ADR's first slice but not in your request. Should I add it as seam 5, or leave it for later?
3. **New file:** I plan to put these tests in a new `tests/saved-filters.test.ts` and leave `tests/tasks.test.ts` alone. Is that OK?

One more thing: `AGENTS.md` says to run `npm run lint` and `npm run tests`, but `package.json` has neither script (it has `test` and `check`). I'll use `npm test`, `npm run typecheck` and `npm run check:rules` unless you say otherwise.

--- turn: 27 s, 5 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 3
```

Full transcript (stream-json): `transcripts/057.jsonl.gz`

# Step 3: new session, a feature request without naming the skill

Step 016 of the run · Claude prompt · exit 0

## Prompt

```text
Add pagination to the search results.
```

## What Claude did and said

```text
[SKILL LOADED] spec-first
[tool] Bash cd "<taskflow>" && git ls-files && cat AGEN
[tool] Grep {"pattern":"search|limit|offset|cursor|page","-i":true,"path":"<home>/AppData/Local/Temp/c
[tool] Bash cd "<taskflow>" && cat src/routes/tasks.ts 
[tool] Bash cd "<taskflow>" && grep -n -i "search\|pagi
Still reading the code. There's no "search" endpoint, so I'm checking the tasks list tests to see how far `GET /tasks` would change.
[tool] Grep {"pattern":"search|paginat|/tasks\\?|toHaveLength|toEqual\\(\\[","-i":true,"path":"<home>/
I found no search endpoint or search feature anywhere in the repo. The closest thing is `GET /tasks`, which filters by `projectId` and `status` and returns every match as a plain array. This spec treats that as "the search results". If you meant something else, tell me before anything gets built.

## Spec: paginate `GET /tasks`

**GOAL**
Clients can fetch task list results one page at a time instead of all at once. Existing clients that send no paging parameters keep working.

**WHERE**
- `src/routes/tasks.ts:31-51`: parse and check `limit` and `offset` in the `GET /tasks` handler.
- `src/store/memory.ts:55`: `listTasks` stays as it is. The route slices its result, so the store's other callers (like the archive sweep) don't change.
- `src/http/respond.ts`: add an optional `headers` field to `ResponseSpec` and have `writeResponse` send it. This is needed only for the total-count header (rule 3).
- `tests/tasks.test.ts`: add tests. No existing test is edited.
- `fixtures/sample-requests.http` and README: document the new parameters, as AGENTS.md asks.

**RULES** (choices the request left open, with my recommendation)
1. **Which list:** `GET /tasks` only. `GET /projects` stays unpaginated.
2. **Style:** `?limit=&offset=` rather than cursors. The store is an in-memory Map, and offset is simpler to use and to test.
3. **Response shape:** keep the body a bare array and send the total as an `X-Total-Count` header. Wrapping the body as `{ items, total }` would break `tests/tasks.test.ts:117,135`, and AGENTS.md forbids editing tests to make a change pass. The header needs the small `ResponseSpec` change listed above.
4. **Default limit:** none. With no `limit`, all results come back, exactly as today. A default page size would quietly cut off results for current clients.
5. **Max limit:** 100. A higher value returns 400 rather than being silently lowered.
6. **Bad input:** `limit` must be a whole number from 1 to 100 and `offset` a whole number from 0 up. Anything else returns 400 `bad_request`, the same way an unknown `status` is handled now.
7. **Order:** creation order, which is the Map's insertion order. No new sort parameter. Offset paging can skip or repeat a row if tasks are deleted between requests, which is acceptable for this in-memory store.
8. **Filters first:** `projectId` and `status` filter the list, then paging applies. `X-Total-Count` is the filtered total.
9. **Offset past the end:** 200 with `[]`, not an error.

**EXAMPLE**
With 5 tasks in a project:
```
GET /tasks?projectId=prj_1&limit=2&offset=2
→ 200, X-Total-Count: 5
[ {task 3}, {task 4} ]

GET /tasks?limit=0        → 400 {"error":{"code":"bad_request","message":"limit must be an integer between 1 and 100"}}
GET /tasks?offset=10      → 200, X-Total-Count: 5, []
```

**VERIFICATION**
- New tests in `tests/tasks.test.ts` fail before the change and pass after it. They cover:
  - limit and offset slicing the right rows
  - `X-Total-Count` with a filter applied
  - 400 for each bad `limit` and `offset`
  - `[]` past the end
  - no parameters returning everything
- `npm test`, `npm run typecheck`, `npm run lint` and `npm run check:rules` all pass, with the existing tests unchanged.

Build it?

--- turn: 45 s, 8 turns
--- skills loaded: spec-first · subagent tool calls: 0 · hook messages: 0
--- permission denials:
  Bash {"command":"cd \"<taskflow>\" && grep -n -i \"search\\|paginat\
```

Full transcript (stream-json): `transcripts/016.jsonl.gz`

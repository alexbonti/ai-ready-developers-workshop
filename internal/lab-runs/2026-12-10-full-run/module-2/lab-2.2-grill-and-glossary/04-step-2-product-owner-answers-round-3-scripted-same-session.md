# Step 2: product owner answers, round 3 (scripted) (same session)

Step 043 of the run · Claude prompt · exit 0

## Prompt

```text
Yes to every recommended answer, except two: a saved filter is applied with GET /tasks?filter=<id>; and what wins when the request also sends status or projectId, leave it open, we'll prototype it. Next round.
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"d3f99329-c8a8-486b-ad2b-8f066341ff6b","hook_name":"SessionStart:resume","hook_event":"SessionStart","uuid":
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"d3f99329-c8a8-486b-ad2b-8f066341ff6b","hook_name":"SessionStart:resume","hook_event":"SessionStart","outpu
Your answers repeat the two changes from round 1, and round 2 already builds them in. Filters are applied with `GET /tasks?filter=<id>` (Q11, Q17). The conflict rule stays open: until the prototype decides it, the slice returns `400` for that case (Q9), and the prototype runs after the slice (Q10). I'm taking that as yes to Q9–Q17. If you meant the conflict case to do something other than return `400` until the prototype, say so and I'll reopen Q9.

Round 3 is below. It's the last round, because everything is decided except how the work is built.

---

❓ **Q18** - **Where the code goes**:
- `src/domain/saved-filter.ts` holds the `SavedFilter` type, the `criteria` type, the name check and the shared criteria parser from Q13. The parser lives in the domain layer so the tasks route and the saved-filters route can both import it without importing each other.
- `src/routes/saved-filters.ts` holds `savedFilterRoutes`, which is added to the route table in `src/server.ts`.
- `src/store/memory.ts` gets four methods: `listSavedFilters`, `findSavedFilter`, `findSavedFilterByName` and `createSavedFilter`. `reset()` clears the new Map too. The store keeps its own copy of `criteria`, so a caller can't change a saved filter after saving it.

➡️ Yes.

---

❓ **Q19** - **Four commits, docs first**:
1. `docs: add saved filter to glossary and ADR 0003`
2. `refactor: move GET /tasks query parsing into a shared criteria parser`. Behaviour doesn't change, and the existing `tests/tasks.test.ts` must pass untouched.
3. `add saved filters create and list endpoints` (store, domain, routes, tests)
4. `apply saved filters with GET /tasks?filter=<id>` (tests included)

Each commit is built test-first with the `tdd` skill: a failing test, then the code to pass it.

➡️ Yes. Commit 2 on its own shows reviewers that the parser move changed nothing.

---

❓ **Q20** - **End-to-end tests in `tests/saved-filters.test.ts`**:

Create:
- valid filter → `201` with `{ id: /^flt_/, name, criteria, createdAt }`
- duplicate name → `409 conflict`
- name missing, blank, or longer than 120 characters → `400`
- `criteria` missing, not an object, or `{}` → `400`
- unknown key such as `priority` → `400` naming the key
- bad `status` → `400` with the same message `GET /tasks` uses
- `projectId` that doesn't exist → `400`

List:
- an empty store returns `[]`
- filters come back in the order they were created

Apply:
- `?filter=<id>` returns the same tasks as the equivalent `GET /tasks?projectId=…&status=…`
- unknown id → `400`
- empty `?filter=` → `400`
- `?filter=` together with `status` → `400`; together with `projectId` → `400`

➡️ Yes. The "same tasks as the equivalent query" test is the important one, because it pins down that a saved filter is only a saved query (Q2).

---

❓ **Q21** - **What ADR 0003 covers**: Title "Saved filters are stored `GET /tasks` queries". It records:
- filters are shared, because there are no users yet
- each filter has an id and a unique name
- `criteria` can only hold conditions `GET /tasks` accepts, and unknown keys are rejected
- filters are applied through `?filter=`, and combining that with explicit parameters returns `400` until the prototype ADR settles it
- filters are kept in memory under ADR 0001

It lists the follow-ups too: the conflict rule, personal filters once users exist, editing and deleting filters, what happens when a project is deleted, and adding priority, "not done" and date conditions to `GET /tasks`.

➡️ Yes.

---

If you say yes to all four, the frontier is empty and every branch has been covered. I'll wait for your confirmation before building anything.

I also found two problems outside this brief and left both alone:
- `POST /tasks/:id/archive` is defined twice, in `src/routes/tasks.ts` and in `src/routes/archive.ts`. The router uses whichever is registered first.
- AGENTS.md tells agents to run `npm run tests`, but the test command it lists is `npm test`.

--- turn: 21 s, 1 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2
```

Full transcript (stream-json): `transcripts/043.jsonl.gz`

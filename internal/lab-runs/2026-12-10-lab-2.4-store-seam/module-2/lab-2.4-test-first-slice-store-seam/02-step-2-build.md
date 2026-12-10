# Step 2: build

Step 007 of the run · Claude prompt · exit 0

## Prompt

```text
/tdd Save a filter, then GET /tasks?filter=<id> returns only the tasks it matches.
```

## What Claude did and said

```text
I'll start by reading the codebase, the glossary and the saved-filters ADR, then propose seams.
[tool] Bash cd "<scratch>" && git ls-files | grep -v '
[tool] Bash cd "<scratch>" && cat AGENTS.md GLOSSARY.m
Saved filters don't exist yet. I'll check the brief and workbook for the expected API shape.
[tool] Grep {"pattern":"(?i)saved filter|/filters|filter=","path":"<home>/AppData/Local/Temp/claude/s/
I read the code, `GLOSSARY.md` and ADR 0003 (saved filters are shared across the workspace and store the same criteria `GET /tasks` accepts). Saved filters don't exist in the code yet. So this slice needs a create endpoint, a store for saved filters, and a `filter` parameter on `GET /tasks`.

The skill says no test gets written until we agree where the tests go, so here's my proposal.

## Proposed seams

**1. HTTP, end to end: create a saved filter, then `GET /tasks?filter=<id>`** (recommended, primary)
- The test starts the real app on a random port, like `tests/tasks.test.ts`. It creates two projects and tasks in mixed statuses, then calls `POST /saved-filters` with `{ "name": "Roadmap todo", "criteria": { "projectId": "...", "status": "todo" } }`. Finally it checks that `GET /tasks?filter=<id>` returns exactly the matching task IDs.
- **Catches:** the route wiring, that the criteria are stored rather than the matching tasks (per the glossary), and that running the filter uses the same matching as `GET /tasks`. It also catches a filter that silently returns every task.
- **Misses:** criteria validation edge cases and name uniqueness. Those are later slices.

**2. HTTP failure path: `GET /tasks?filter=<unknown-id>` returns 404** with `{ error: { code, message } }`
- `AGENTS.md` asks for at least one failure path per endpoint.
- **Catches:** an unknown ID falling through to the unfiltered list, which is the dangerous silent failure.
- **Misses:** nothing else in this slice.

**Not proposed:** a unit seam on the store or a pure matching function. The HTTP seam already covers that behaviour. Testing the store directly would tie the tests to the implementation, which is what ADR 0001 wants to keep swappable.

## Decisions I need from you before the first test

1. **Path and payload:** I suggest `POST /saved-filters` with `{ name, criteria }`. `/saved-filters` matches the glossary term; it says to avoid "view" and "preset". Or would you rather use `/filters` with the criteria as top-level fields?
2. **Unknown filter ID:** should it return 404 `not_found` (my suggestion) or 400?
3. **`filter` combined with other parameters**, e.g. `?filter=x&status=done`: should I leave it out of this slice? If it has to be handled now, I'd return 400.

Once you confirm the seams and these three answers, I'll write the first test (seam 1), run it to see it fail, and make it pass. Then I'll do seam 2 the same way.

--- turn: 26 s, 4 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0
```

Full transcript (stream-json): `transcripts/007.jsonl.gz`

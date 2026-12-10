# Step 2: run it (new session)

Step 068 of the run · Claude prompt · exit 0

## Prompt

```text
@agent-reviewer review my slice
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"8d4217e1-ebe5-43f6-a0c7-3cbafc7cfc3d","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid"
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"8d4217e1-ebe5-43f6-a0c7-3cbafc7cfc3d","hook_name":"SessionStart:startup","hook_event":"SessionStart","outp
[tool] Glob {"pattern":".claude/agents/*.md"}
[tool] Bash git log --oneline main..slice; git diff --stat main...slice
[tool] Glob {"pattern":"*.md","path":"<home>/.claude/agents"}
There's no `reviewer` agent defined in this repo or in your user config, so I'll use a general-purpose agent as a fresh reviewer.
[SUBAGENT STARTED] Review slice branch diff 
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
The slice can merge. The reviewer found no correctness bugs, and `npm run check` passes: typecheck, all 4 rules, and 39/39 tests, 15 of them for saved filters. Two small issues are worth fixing first, and I confirmed both by reading the code.

**Fix before merging**
1. **The `filter` conflict check will go stale** (`src/routes/tasks.ts:42`). The check that blocks combining `?filter=` with other criteria names `projectId` and `status` by hand. Line 52 builds the criteria from the same two names. If someone later adds a criterion such as `priority`, `?filter=flt_x&priority=high` will return 200 and quietly drop `priority`. Your ADR's "400 for now" rule exists to prevent exactly that. Build both from `CRITERIA_KEYS` instead.
2. **The checks run in the wrong order** (`src/routes/saved-filters.ts:28-31`). The duplicate-name check comes before criteria validation. So a POST with an existing name and `criteria: {}` gets a 409 when it should get a 400. Move the name lookup after line 45.

**Missing tests**
- No test runs a saved filter on `projectId`. One is saved but never applied.
- No test covers name comparison being case-sensitive.
- No test checks the error `code` in responses, which your AGENTS.md review checklist asks about.

**Nits**
- The same type has two names: `TaskCriteria` (`src/domain/criteria.ts:7`) and `TaskFilter` (`src/store/memory.ts:10`). The glossary says "filter" on its own means a saved filter, so keeping `TaskCriteria` would match it.
- The saved-filter store methods return the stored objects themselves. The store's own comment says it doesn't do that, but projects already do the same and nothing changes the returned objects today.
- IDs are 8 hex characters and nothing checks for an existing one. That matches projects and tasks, and the risk is low for an in-memory store.

The reviewer also checked the edge cases and found them correct. `GET /tasks` behaves as it did before. Unknown or empty filter IDs return 400, as the ADR says. Unknown keys (including `__proto__`), `null` values and empty criteria are rejected. Saved criteria are copied, so later changes to the request body don't affect them. The AGENTS.md fix points at scripts that exist.

There's no `reviewer` agent in this repo's `.claude/agents/` or in your user config, so a general-purpose agent with a reviewer brief did this review. If you want `@agent-reviewer` to work, I can add one. I can also make the two fixes and add the `projectId` test.

--- turn: 82 s, 7 turns
--- skills loaded: none · subagent tool calls: 4 · hook messages: 2
```

Full transcript (stream-json): `transcripts/068.jsonl.gz`

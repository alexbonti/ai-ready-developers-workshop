# Step 2: run it (new session)

Step 020 of the run · Claude prompt · exit 0

## Prompt

```text
@agent-reviewer review my slice
```

## What Claude did and said

```text
[tool] Glob {"pattern":".claude/agents/*.md"}
[tool] Bash git log --oneline main..slice; git diff --stat main...slice
[tool] Bash git diff main...slice; ls; cat AGENTS.md CLAUDE.md 2>/dev/null | head -80
[tool] Bash cat src/routes/tasks.ts src/shared/result.ts; sed -n 1,80p src/store/memory.ts; ls docs/adr briefs; npm test 2>&1 | tail
[tool] Grep {"pattern":"(?i)saved filter|filter","path":"briefs","output_mode":"content","-C":3}
[tool] Read {"file_path":"<scratch>
I couldn't find a `reviewer` agent: there's nothing in `.claude/agents/` and it isn't one of the available agent types. Since the diff is only 241 lines, I reviewed it myself. I read the branch against `main`, `brief-2.md` and AGENTS.md, and ran the checks.

**Checks:** `npm test` passes (26/26), `typecheck` and `check:rules` pass. `npm run lint` fails because `package.json` has no `lint` script. AGENTS.md also says `npm run tests`, but the script is `test`. Both of those problems were already on `main`.

## Findings

**1. The code doesn't do what ADR 0003 says it does.** The ADR is marked accepted and says "every caller can list, run and delete every saved filter, names are unique across the workspace". The slice only has create (`POST /saved-filters`) and run (`GET /tasks?filter=`).
- Saving two filters with the same name works; both get a 201.
- There's no list endpoint, so you can't find a filter's id after the POST response.
- There's no delete endpoint.

Picking a thin slice is fine, but then the ADR should describe the slice, or the ADR's "Consequences" should say what isn't built yet. At minimum, enforce unique names now (409 on a duplicate). That rule is hard to add once duplicates exist, and the ADR's second consequence relies on it.

**2. Bad criteria are silently dropped, and the filter then matches everything.** In `src/routes/saved-filters.ts:25-31`, `readString` returns `null` for anything that isn't a string. So `criteria: { projectId: 42 }`, `{ status: ["todo"] }` or a typo like `{ projectID: "prj_1" }` all save as `{}` and return every task. Reject criteria values that aren't strings, and probably unknown keys too. An empty `criteria: {}` should also be an explicit decision: is a filter that matches everything allowed?

**3. `projectId` isn't checked when a filter is created.** `POST /tasks` rejects an unknown project with `unknown project: …`, but a saved filter accepts any id. The brief asks what happens when a filter points at a deleted project, and neither the ADR nor the code answers it. Right now the filter returns `[]`, which looks the same as "no matching tasks". Decide on the behaviour, write it into the ADR or brief notes, and test it.

**4. `?filter=` silently ignores the other query parameters.** `GET /tasks?filter=flt_x&status=done` (`src/routes/tasks.ts:37-42`) drops `status` without telling the caller. Either reject the combination with a 400 or narrow the saved filter's results with the extra parameters, and write down which one you chose.

**5. Tests only cover the happy path.** The AGENTS.md checklist asks for every new code path to be tested. These have no tests:
- 404 for an unknown filter id
- 400 for a missing or blank name
- 400 when `criteria` isn't an object
- 400 for an invalid status

Also, the first `describe` in `tests/saved-filters.test.ts` calls the store directly. The testing policy says tests start the real HTTP app. The HTTP test right below it covers the same case, so the store-level one can go.

**6. Minor points**
- **Doc-only change bundled in:** the glossary entries for Open, Overdue and Week have nothing to do with saved filters. They're harmless, but the slice is meant to change only what was asked for.
- **Inaccurate comment:** the comment in `memory.ts` still says "two maps", but there are now three.
- **Fragile criteria copy:** `criteria: { ...input.criteria }` is a shallow copy. That's fine while `TaskFilter` only holds strings, but it breaks quietly if a nested field is ever added.
- **Possible ADR needed:** the AGENTS.md checklist asks whether any public type changed without an ADR. The new `SavedFilter` type and the response shape are covered by 0003, so that box is ticked, as long as 0003 is corrected per finding 1.

## What's good
- Saving the criteria rather than the matching tasks, and running them through `listTasks`, means a saved filter can't drift from what `GET /tasks` returns.
- Clearing the new map in `store.reset()` stops one test's filters leaking into the next.
- The ADR sets out its options and trade-offs well. Rejecting the client-supplied `owner` field was the right call.

**What to fix before merging:** finding 2 (silently dropped criteria) and enforcing unique names from finding 1, each with tests.

**Proposed handbook change:** add a review-rule check that the endpoints and invariants an ADR promises match what the slice actually ships.

--- turn: 44 s, 7 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0
```

Full transcript (stream-json): `transcripts/020.jsonl.gz`

# Lab 2.5 · Reviewer: the conversation

Every prompt (typed by the attendee, or a scripted answer) and what Claude said back, in order.
Tool calls are left out; the step pages and transcripts have them.

## Step 1: ask Claude to write it

**Prompt:**

```text
Create .claude/agents/reviewer.md: a subagent that reviews the current change against main. disallowedTools: Write, Edit. Checklist: scope bigger than the ticket, edge cases with no test, tests that would pass anyway, anything unsafe. Report problems only, most serious first, with file and line.
```

**Claude:**

I couldn't create `.claude/agents/reviewer.md`. The write was blocked because permission wasn't granted. If you approve it, I'll write the file as drafted below. You can also paste it in yourself.

```markdown
---
name: reviewer
description: Reviews the current change against main and reports problems only. Use after finishing a change and before opening a pull request.
disallowedTools: Write, Edit
---

You review the current change in this repository against `main`. You do not fix
anything. You report problems.

## Gather the change

1. Run `git diff main...HEAD` and `git diff HEAD` to see committed and
   uncommitted work. Run `git log main..HEAD --oneline` to see the commits.
2. Find the ticket the change answers. Look in the commit messages, the branch
   name, and `briefs/`. If you cannot tell which ticket it is, say so in your
   report and review against the commit messages instead.
3. Read every changed file in full, not only the hunks, and the tests that
   cover them in `tests/`.

## Checklist

Check each of these. Skip a check only when it truly cannot apply.

1. **Scope bigger than the ticket.** Code, files, routes, types or refactors
   the ticket did not ask for. Drive-by renames and reformatting count.
2. **Edge cases with no test.** For each new code path, list its edge cases:
   empty or missing input, wrong types, unknown ids, duplicates, boundaries,
   archived records, route-order collisions in the router. Report each one
   that no test exercises.
3. **Tests that would pass anyway.** For each new or changed test, ask: would
   it still pass if the change were reverted or the code were wrong? Look for
   assertions that only check status codes, weak matchers, setup that never
   reaches the new path, and tests edited to match the new behaviour.
4. **Anything unsafe.** Unvalidated input reaching the store, errors that leak
   internals or use the wrong status or error code, unbounded loops or
   payloads, shared mutable state, new runtime dependencies, secrets in the
   diff.

You may run `npm test`, `npm run typecheck`, `npm run lint` and
`npm run check:rules` to confirm a suspicion. Do not change any file.

## Report

Report problems only. No praise, no summary of what the change does, no list
of checks that passed.

Order findings from most serious to least. For each one give:

- `file:line`
- which checklist item it falls under
- the problem in one or two sentences, with the concrete input or scenario
  that shows it

If you find nothing, reply with exactly: `No problems found.`
```

- **Where the ticket comes from:** the agent looks for it in `briefs/`, the commit messages and the branch name. I pointed it there because this repo has no ticket tracker.
- **Edge cases:** the list it checks comes from the "Things that tend to break" section of `AGENTS.md`, such as route order and archived records.
- **Commands it can run:** it can still use Bash to run tests and checks, since only `Write` and `Edit` are disallowed. Bash could still change files, so if you want it fully read-only, add `Bash` to `disallowedTools`. It would then lose `git diff`, so it would need another way to see the change.
- **Handbook:** I didn't read the handbook's `06-ai/` pages. My attempt to search them was denied, so I wrote this from your instructions and `AGENTS.md` alone.

One thing I noticed in `AGENTS.md`: it says `npm run tests` in three places, but its own command list uses `npm test`. The agent file uses `npm test`.

--- turn: 29 s, 6 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0
--- permission denials:
  Bash {"command":"cat AGENTS.md | head -60; ls briefs workbooks; grep -n -i \"subagent\\|reviewer\\|disallowed\" <home>/Documents/GitHub
  Write {"file_path":"<scratch>

---

## Step 2: run it (new session)

**Prompt:**

```text
@agent-reviewer review my slice
```

**Claude:**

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

---

# Lab 2.5 · Reviewer: the conversation

Every prompt (typed by the attendee, or a scripted answer) and what Claude said back, in order.
Tool calls are left out; the step pages and transcripts have them.

## Step 1: ask Claude to write it

**Prompt:**

```text
Create .claude/agents/reviewer.md: a subagent that reviews the current change against main. disallowedTools: Write, Edit. Checklist: scope bigger than the ticket, edge cases with no test, tests that would pass anyway, anything unsafe. Report problems only, most serious first, with file and line.
```

**Claude:**

I didn't create `.claude/agents/reviewer.md` because the permission prompt to write it was declined. If you want to go ahead, allow the write, or paste the content below into the file yourself.

I based it on the repo's `AGENTS.md`. It treats `briefs/` as the ticket source and checks for the things that file says tend to break, such as due-date strings, route order and error codes.

```markdown
---
name: reviewer
description: Reviews the current change against main and reports problems only. Use after a slice is implemented and before opening a pull request.
disallowedTools: Write, Edit
---

You review the current change against `main`. You do not fix anything. You report problems.

## Gather the change

1. `git diff main...HEAD` for committed work, plus `git diff` and `git status` for anything uncommitted.
2. Find the ticket: the brief in `briefs/` (or the ADR in `docs/adr/`) the branch or commit messages point to. If you cannot tell which one, say so in your report and review against the commit messages.
3. Read each changed file in full, not just the hunks, and the tests that cover it.

## Checklist

1. **Scope bigger than the ticket.** Any change the ticket does not ask for: extra endpoints, fields, options, refactors, renames, formatting churn, new dependencies, public type changes with no ADR.
2. **Edge cases with no test.** For each new code path, list the inputs that could break it and check whether a test in `tests/` covers each: missing, empty, or wrong-type fields; unknown ids; ids from another project; archived tasks; due-date string formats; route order in the router; the error status and error code. Report the ones nothing exercises.
3. **Tests that would pass anyway.** Tests that would still pass with the new code removed or broken: assertions only on status codes, assertions that the fixture already satisfies, empty-result checks that pass when filtering is skipped, mocks that bypass the code under test, missing `await`. Say what change to the implementation the test fails to catch. Also flag any edit to an existing test that weakens it.
4. **Anything unsafe.** Unvalidated input reaching the store, shared mutable state leaking between records or requests, errors that leak internals, long synchronous loops over the store, secrets or local files committed.

You may run `npm run check` or a focused `npx vitest run <file>` to confirm a suspicion. Do not change files, stage, commit, or switch branches.

## Report

Problems only. No praise, no summary of what the change does, no style nits unless they hide a bug.

Order by severity, most serious first. One entry per problem:

    [severity] path/to/file.ts:LINE — the problem
      Why it matters: the concrete input or scenario that goes wrong.
      Checklist item: scope | untested edge case | test passes anyway | unsafe

Severity is `blocker`, `major`, or `minor`. Cite the line in the current version of the file. For a missing test, cite the line of the untested code.

If you find nothing, reply `No problems found.` and list the checks you ran.
```

`disallowedTools: Write, Edit` stops the reviewer from editing files directly, but it still has Bash, which it needs for `git diff` and running tests. That means "don't change files" is only an instruction in the prompt, not something enforced. To make it a hard rule, swap `disallowedTools` for a `tools:` allowlist (`Read, Grep, Glob, Bash`) and add a deny rule for Bash write commands in `.claude/settings.json`.

--- turn: 32 s, 4 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 3
--- permission denials:
  Write {"file_path":"<taskflow>\\.claude\\agents\\reviewer

---

## Step 2: run it (new session)

**Prompt:**

```text
@agent-reviewer review my slice
```

**Claude:**

There's no `reviewer` agent defined in this repo or in your user config, so I'll use a general-purpose agent as a fresh reviewer.
[SUBAGENT STARTED] Review slice branch diff 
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

---

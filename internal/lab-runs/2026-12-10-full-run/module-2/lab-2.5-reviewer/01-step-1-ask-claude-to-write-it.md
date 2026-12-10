# Step 1: ask Claude to write it

Step 065 of the run · Claude prompt · exit 0

## Prompt

```text
Create .claude/agents/reviewer.md: a subagent that reviews the current change against main. disallowedTools: Write, Edit. Checklist: scope bigger than the ticket, edge cases with no test, tests that would pass anyway, anything unsafe. Report problems only, most serious first, with file and line.
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"28ea5b57-0ee4-45f6-bca5-1a4e44ae0155","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid"
[HOOK EVENT] hook_progress {"type":"system","subtype":"hook_progress","hook_id":"28ea5b57-0ee4-45f6-bca5-1a4e44ae0155","hook_name":"SessionStart:startup","hook_event":"SessionStart","stdo
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"28ea5b57-0ee4-45f6-bca5-1a4e44ae0155","hook_name":"SessionStart:startup","hook_event":"SessionStart","outp
[tool] Bash ls .claude .claude/agents 2>/dev/null; ls; cat AGENTS.md 2>/dev/null | head -60
[tool] Bash sed -n '60,200p' AGENTS.md; ls briefs docs
[tool] Write {"file_path":"<scratch>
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
```

Full transcript (stream-json): `transcripts/065.jsonl.gz`

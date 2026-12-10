# Step 1: ask Claude to write it

Step 017 of the run · Claude prompt · exit 0

## Prompt

```text
Create .claude/agents/reviewer.md: a subagent that reviews the current change against main. disallowedTools: Write, Edit. Checklist: scope bigger than the ticket, edge cases with no test, tests that would pass anyway, anything unsafe. Report problems only, most serious first, with file and line.
```

## What Claude did and said

```text
[tool] Bash ls -a .claude .claude/* 2>/dev/null; ls; grep -n -i "agent\|subagent\|review" <home>/Documents/GitHub/founder-
[tool] Bash cat AGENTS.md | head -60; ls briefs workbooks; grep -n -i "subagent\|reviewer\|disallowed" <home>/Documents/Gi
[tool] Read {"file_path":"<scratch>
[tool] Glob {"pattern":"briefs/**"}
[tool] Write {"file_path":"<scratch>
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
```

Full transcript (stream-json): `transcripts/017.jsonl.gz`

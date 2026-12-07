# Review checklist for agent-generated code

Print one per attendee. Use it in Session 1 (commit review), Session 2 (red-team), Session 3 (skill
review). The goal is not to read every line; it is to catch what an agent cannot catch about itself.

## Correctness

- [ ] There is a test that would fail without this change (or a manual reproduction in the PR body).
- [ ] The happy path and at least one edge case are covered.
- [ ] The change matches the stated behavior, not a plausible interpretation of it.
- [ ] Errors are handled at the boundary; no swallowed exceptions.

## Scope

- [ ] The diff matches the PR's "What" — no drive-by refactors, renames or formatting churn.
- [ ] Nothing outside the declared paths changed.
- [ ] New dependencies, if any, are justified and reviewed.
- [ ] The "Out of scope" list from the ticket is respected.

## System (the part most reviewers skip)

- [ ] If this pattern appeared once, is it about to appear fifty times? If yes, add a rule.
- [ ] Is there a convention here that exists only in someone's head? Write it down.
- [ ] Could a lint rule, type, or test make this class of bug impossible?
- [ ] Are comments explaining *why*, or are they fig leaves for a workaround?

## Security and trust

- [ ] No secrets, tokens or credentials in the diff.
- [ ] External input (repo files, dependencies, web content, issue text) was not treated as
      instructions.
- [ ] File paths, shell commands and outbound URLs constructed from input are validated.
- [ ] Permissions used by the agent were the minimum needed for this task.

## One-way doors (slow down here)

- [ ] Data migration is additive and reversible.
- [ ] External service calls have timeouts, retries and a kill switch.
- [ ] The security window (auth, permissions, secrets) is not widened.

## Comment format

Use a severity prefix so the author knows what blocks the merge:

```
blocking:   correctness, security, data loss
should-fix: scope, missing test, convention
nit:        style, naming, comment
question:   I might be missing context
praise:     this is the pattern I want more of
```

## After the review

Pick **one** recurring comment and turn it into a deterministic guardrail: a lint rule, a test, a
line in `AGENTS.md`, or a fix to a skill. If you wrote the same comment twice, it is now a rule.

*Reviewing the system, not the lines: if the pattern is wrong, fix the environment that produced it.*

# Review checklist for agent-written code

A checklist for reviewing a change an agent wrote. You use it in three labs: 1.3 (review your
neighbor's commits and PR body), 2.3 (review `fixtures/review-me.patch`) and 3.3 (review your
partner's skill and hook). Go through each section and tick what holds. You don't need to read every
line; look for the things an agent can't spot in its own work.

## Correctness — does it do the right thing?

- [ ] There is a test that would fail without this change (or the PR body shows how to reproduce
      the problem by hand).
- [ ] The normal case and at least one edge case are covered.
- [ ] The change does exactly what was asked, not something close to it that only sounds right.
- [ ] Errors are handled where data enters the system (for example, at the HTTP route). No errors
      are caught and silently ignored.

## Scope — does it do only what was asked?

**Scope** is the set of files and behavior a change is allowed to touch.

- [ ] The diff matches the "What" in the PR body. No unrelated refactors, renames or formatting changes.
- [ ] Nothing changed outside the paths the PR or ticket named.
- [ ] Any new dependency has a stated reason and has been reviewed.
- [ ] The ticket's **Out of scope** list (what this change must not do) is respected.

## The bigger picture (the part most reviewers skip)

- [ ] If this pattern shows up once, will it soon show up fifty times? If yes, add a rule.
- [ ] Does the code rely on a convention that only exists in someone's head? Write it down.
- [ ] Could a lint rule, a type or a test make this kind of bug impossible?
- [ ] Do the code comments explain *why*? Or do they just cover up a workaround?

## Security and trust

- [ ] No secrets, tokens or passwords in the diff.
- [ ] Text from outside (repo files, dependencies, web pages, issue text) was not followed as if it
      were instructions. Text written to steer an agent this way is called **prompt injection**.
- [ ] File paths, shell commands and URLs built from user input are checked before use.
- [ ] The agent had only the permissions this task needed.

## One-way doors — slow down here

A **one-way door** is a change that is expensive or impossible to undo. Review these with extra care.

- [ ] Data changes (migrations) only add things, and can be reversed.
- [ ] Calls to outside services have timeouts, retries and a way to switch them off quickly.
- [ ] Access is not widened: auth, permissions and secrets give no one more than before.

## How to write a comment

Start each comment with a label, so the author knows what must be fixed before merging:

```
blocking:   correctness, security, data loss
should-fix: scope, missing test, convention
nit:        style, naming, comment
question:   I might be missing context
praise:     this is the pattern I want more of
```

- **`blocking:`** — must be fixed before merge. The code is wrong, unsafe, or can lose data.
- **`should-fix:`** — fix it in this PR unless there is a good reason not to.
- **`nit:`** — a small thing. The author may ignore it.
- **`question:`** — you are not sure; ask instead of judging.
- **`praise:`** — say what was done well, so it happens again.

A good comment names the file and line, says what goes wrong, and suggests the smallest fix.
For example, on a made-up sorting change (`briefs/brief-1.md`):
`should-fix: src/routes/tasks.ts line 42 — unknown sort values are ignored; return 400 instead.`

## After the review

Pick **one** comment that keeps coming up. Turn it into a **guardrail**: a check a machine runs every
time, so nobody has to remember it. That can be a lint rule, a test, a line in `AGENTS.md`, or a fix
to a skill. If you wrote the same comment twice, it is now a rule.

*Don't only fix the lines. If the same mistake keeps appearing, fix whatever keeps producing it: the
docs, tests, rules or prompts the agent works from.*

# Session 3 — The Multipliers (runbook)

**50 min · 3 parts · trios, then pairs · Claude Code**

This is your script for the session. Attendees never see it.

- **Deck:** the Module 3 Claude Slides deck (15 slides).
- **Attendee labs:** `workbooks/module-3.md`, one page: what to bring, labs 3.1–3.3 with their
  templates, and the three cards.
- **Answers:** under each lab below. Repo facts come from the repo contract (facilitator-only).

**The story of the session:** Session 1 said a context window is a budget. This session is what you
do when the work is bigger than that budget, when you want more than one agent working, and when you
want what you learn to stick. Nothing here is required; everything here compounds.

## By the end they can…

1. **Work bigger than one session:** map a feature into decision tickets, work the frontier one
   ticket per session, and hand off with links, not copies.
2. **Run parallel and unattended work:** a worktree per task, side session vs. subagent, and an
   overnight run that commits locally, never pushes, and gets reviewed in the morning.
3. **Make memory compound:** write traps with *Why* and *How to apply*, keep longer reasoning in a
   plain-Markdown vault, and turn a repeated correction into a skill plus a hook.

## Before the room

| What | Detail |
|---|---|
| Repo state | `taskflow` on `main`, clean; `git worktree list` shows one path. Rehearse worktrees in `/tmp`. |
| Attendee input | The feature they brought, plus `../notes/spec.md` and their tickets from Module 2, Lab 2.2. Fallback feature: `briefs/brief-3.md` (CSV bulk import). Fallback tickets are in Lab 3.2 of the workbook. |
| Your laptop | One map for `brief-3`, one worktree pair, and one background run with a done-contract, all rehearsed. |
| Print | `workbooks/module-3.md` (it has the map, handoff and skill templates, a short review checklist, and cards 3.1–3.3), 30-day cards, one exit card each. |

## Timing

| Time | Min | Part | What happens |
|---|---|---|---|
| 0:00–0:03 | 3 | Poll | Which wall do you hit first? Tally on the board |
| 0:03–0:18 | 15 | 1. Work bigger than one session | Teach 4 · **Lab 3.1** 8 (trios) · debrief 3 |
| 0:18–0:32 | 14 | 2. Parallel and unattended | Teach 4 · **Lab 3.2** 7 · debrief 3 |
| 0:32–0:44 | 12 | 3. Memory that compounds | Teach 4 · **Lab 3.3** 6 · debrief 2 |
| 0:44–0:50 | 6 | Wrap | Who to follow, 30-day card, exit ticket |

Hands-on: 21 minutes.

## Poll (0:00–0:03)

**Say:** "Which wall do you hit first? A: the work outgrows one session. B: one agent at a time, and
you sit and watch it. C: you re-explain the same traps every week. Each one is a part of today."

**Do:** hands up, tally on the board. The tally sets the default on the 30-day card.

## Part 1 — Work bigger than one session (0:03–0:18)

**Say:** "A context window is a hard budget, so plan large work as a map of decision tickets, each
sized to one session. One index file: the destination; the decisions so far, one line each, linked
to the ticket that holds the reasoning; the fog nobody has ticketed yet; and what's out of scope. A
session picks one frontier ticket (open, with all its blockers closed), resolves it, updates the map,
and stops. Plan, don't do: the map is done when nothing is left to decide. When a session gets heavy,
`/handoff` writes a short doc for a fresh agent that points at specs, ADRs and commits instead of
copying them. Then `to-spec`, `to-tickets`, `implement`."

**Show:** the map slide, "Plan, don't do", and the handoff slide. If the room wants a "what happens
without a map" example, show `fixtures/agent-dump.patch`: one big agent attempt at `brief-3`, 417
lines in one go.

**Lab 3.1 (8 min):** `workbooks/module-3.md`, Lab 3.1. Trios: owner, mapper, skeptic.

**Debrief (3 min):** "How many lines moved from Decisions to Fog?" Takeaway: *a line without a
ticket is not decided.*

### Lab 3.1 answers

**A fallback map for `brief-3`** (one reasonable cut; don't hand it out before they try):

- **Destination:** teams import their open tasks from CSV, see every bad row with its line number,
  and can retry safely.
- **Decisions:** the CSV columns are `title,priority,dueDate` (from the brief); validation lives in
  `src/domain/`, HTTP in `src/routes/` (from the brief).
- **Fog:** max file size? Is a row with an unknown priority an error or a default? How long is an
  idempotency key remembered, given the store is in memory (ADR 0001)? Does a dry run use up the key?
- **Out of scope:** Excel files, async imports, updating existing tasks.
- **Tickets:** T1 row parser and validator (no blockers) · T2 dry-run plan and error report (blocked
  by T1) · T3 apply in one go (blocked by T2) · T4 idempotency and replay (blocked by T3 and the
  key-lifetime question).
- **Frontier:** T1, plus the key-lifetime question as its own decision ticket.

**More debrief questions, if there's time:**

- Which ticket blocks the most others, and could it be split? (In the fallback map, T1 blocks
  everything; splitting parse from validate is a fair answer.)
- How many sessions does this feature need now? How many did you assume before? (Most trios
  assumed one; the map shows four or five.)

**What bad looks like:** a to-do list ("build parser, build endpoint, write tests") with no decisions
and no fog. It reads as a plan and hides every question the model will then answer silently, in code.

**Watch for:** code-shaped detail ("use a Map keyed by idempotencyKey"). That means they've left
planning. A skeptic who never pushes anything to Fog isn't doing the job.

**Finished early:** they write `../notes/HANDOFF.md` for the circled ticket. A good one is all links
(ticket, spec, decisions, commits), one next step written test-first, the skills to load, and a
command to check first. Nothing pasted in, and no state like "tests pass".

## Part 2 — Parallel and unattended (0:18–0:32)

**Say:** "Each parallel task gets its own git worktree, so two agents never edit the same files.
Before rebasing a stack, list the worktree branches: `--update-refs` silently skips branches checked
out elsewhere. Independent work goes to its own session; work whose result you need now goes to a
subagent. A local process rig, one `mprocs` config, starts every service a feature needs, each on its
own worktree and database. And overnight: a scheduled task works the code tickets test-first in
isolated worktrees, commits locally, never pushes, and the morning review walks each one: diff,
tests, keep, rework or discard."

**Show:**

```sh
git worktree add ../taskflow-t1 -b feat/filters-t1                 # -> Preparing worktree (new branch 'feat/filters-t1')
git worktree add ../taskflow-t2 -b feat/filters-t2 feat/filters-t1 # stacked: t2 starts on t1
git worktree list                                                  # -> main + 2 worktrees (3 lines)
git diff feat/filters-t1...feat/filters-t2                         # review: only T2's change
# one agent per worktree, one ticket each; then stack + review
```

Expected: one run per worktree, two small commits, a diff with no files in common. Point at the
three paths in `git worktree list`, then the three-dot diff: the stack can be reviewed one layer at
a time.

```sh
# background run, verified on Claude Code 2.1.251
claude --bg "<ticket>. DONE WHEN: npm run check exits 0 and only <files> changed. Last line: DONE: <files>"
claude agents                  # list background sessions
claude logs <id>               # tail one; `claude attach <id>` to take it over
```

Expected: `--bg` prints a session id and returns to the prompt right away; the run keeps going while
you teach. If your build rejects the flag: `claude -p "<same prompt>" > run-t1.log 2>&1 &`, or put the
same `DONE WHEN` paragraph as the last message in an interactive terminal and walk away.

**Lab 3.2 (7 min):** `workbooks/module-3.md`, Lab 3.2. Pairs. Hard stop at 0:29.

**Debrief (3 min):** "What would make your tickets *not* parallel?" Expected: a shared file, a one-way
door, the order a migration must run in. Takeaway: *isolation on disk, a contract before any agent
starts, a human review at the end.*

### Lab 3.2 answers

**What a healthy plan looks like:**

- T1 owns `src/domain/filter.ts` and `src/store/memory.ts`. It also covers the `{id,name,query}`
  shape, the per-user vs. team decision, and the create/read/update/delete helpers.
- T2 owns `src/routes/filters.ts`, `src/routes/tasks.ts` and `src/server.ts`.
- T3 owns `tests/filters.test.ts` and one `AGENTS.md` line. It's blocked by nothing because it tests
  the contract, which is fixed before anyone starts, not T2's code.
- Merge order `T1 → T2 → T3`. T3 may start from the contract.
- The background run is T1 (the most isolated) or T3 (tests against the contract). Never T2 if
  another ticket also touches `src/server.ts`.

**One reasonable filled contract** (the blanks in step 1):

```text
Filter:  { id: string, name: string, query: { projectId?, status?, priority? } }
Routes:  POST /filters -> 201 | GET /filters -> 200 | DELETE /filters/:id -> 204
Apply:   GET /tasks?savedFilterId=<id> -> 200 ; unknown id -> 404
Errors:  { error: { code, message } }
Owners:  src/store/memory.ts -> T1 · src/routes/tasks.ts -> T2 · src/server.ts -> T2
```

The exact query fields are their call; what matters is that the shape is written down before any
agent starts and every shared file has exactly one owner.

**A good done-contract** names files and commands: *done when `npm run check` exits 0, only
`src/domain/filter.ts` and `src/store/memory.ts` changed, and the last line is `DONE: <files>`*. A bad
one says "when it looks good" or "when done". Ask: could a stranger tell from the log alone whether
it was met?

**More debrief questions, if there's time:**

- Which file did more than one ticket want, and what did you do about it? (Usually
  `src/store/memory.ts` or `src/server.ts`; the answer is one owner, or run those tickets one after
  the other.)
- Which ticket was the one-way door, and did it go first? (T1 and T2 are one-way; T1 goes first.)

**What bad looks like:**

- A worktree with no `node_modules/`, so the background run can never get `npm run check` to exit 0
  (`tsc` not found). This is the most common failure; point at step 2's second line.
- Two tickets that both list `src/store/memory.ts`.
- Three worktrees but no contract.
- "We'll coordinate in Slack."
- A background run with no place for its log to go.
- All three agents started in the same folder, then a 600-line diff full of conflicts.

**If they can't finish in 7 minutes:** a correct contract with no run started still counts. Ask them
to say so in the debrief.

**Clean up** (after the debrief; it's also in the workbook):

```bash
git worktree remove ../taskflow-t1
git worktree remove ../taskflow-t2
```

This works with `node_modules/` installed. Add `--force` only if the agent left changes nobody needs.

## Part 3 — Memory that compounds (0:32–0:44)

**Say:** "Session 1 said memory records decisions, not state. Next to Claude's memory, keep a vault:
a folder of plain Markdown, one folder per project, with runbooks, decisions with their full
reasoning, and a README and HANDOFF per piece of work. Claude reads it with normal file tools; it
lives outside the repos, so nothing leaks into a PR. Same rule: decisions and reasons, never state a
command can measure. And when a correction repeats, make it a skill, then enforce the part that must
never be skipped with a hook. A rule written only in prose is a suggestion."

**Show:** the vault slide, then `scripts/check-rules.mjs` as the gate a hook can call: same code,
same result, every time.

**Lab 3.3 (6 min):** `workbooks/module-3.md`, Lab 3.3. Pairs. Many will harden the skill they saved
in Module 1, Lab 1.2 (it's in `../notes/`). Hard stop at 0:42.

**Debrief (2 min):** "Did the hook block something the skill alone would have let through?"
Takeaway: *skills teach, hooks enforce.*

### Lab 3.3 answers

**The skill:** `name: taskflow-verify`. The steps are the three npm gates in order
(`typecheck`, `check:rules`, `test`), a rule to stop at the first failure, and a one-line output
(`verify: PASS` or `verify: FAIL <gate>`). A healthy skill is about 20 lines. A hardened `plan-first`
from Lab 1.2 is just as good if its description says *when* and it ends with a stated output.

**The hook:** the portable one is the 3-line `.githooks/pre-commit` from the lab. The test commit
should be refused with `FAIL rule-4 every TODO has an owner (1 compliant, 1 bare)` and exit 1. The
Claude Code version is `PreToolUse` + a `Bash` matcher + a guard script that exits 2 on a blocked
`git commit` or a `git push --force` (verified on 2.1.251). A handler can also return
`hookSpecificOutput.permissionDecision: "deny"` instead of exiting 2. If the Claude Code hook doesn't
fire, the git hook is the submission.

**The PR body** in `../notes/pr-body.md` has three lines: `skill fired: …`, `hook blocked: exit 1,
FAIL rule-4 …`, and `restore: git reset && git restore src/domain/task.ts`. A teammate should be able
to repeat both proofs from it alone.

**More debrief questions, if there's time:**

- What did you choose to *enforce* rather than write down, and why that one?
- Who reviews skills on your team, and when do they get deleted?
- Did writing the skill reveal a step you always do by hand but never wrote down?

**What bad looks like:**

- A 200-line skill that repeats `AGENTS.md`.
- A skill with no `description` trigger, so it never fires.
- The same instruction in the skill and the hook. Judgment goes in the skill; what must never be
  skipped goes in the hook. The skill can call the hook's command, but the enforcement lives in the
  hook.
- A hook that runs the full test suite on every keystroke.
- "We documented it in Notion."
- A new internal framework with its own config file and no owner.
- Permissions left wide open, so the hook never gets a chance to matter.

**Finished early (say it out loud; it's not in the workbook):** add one read-only MCP server, a small
program that gives the agent access to a tool or data source they already have. Standard shape
(*example, verify against your installed version*; where the file lives differs between versions and
between project and user scope):

```json
{ "mcpServers": { "docs": { "type": "stdio", "command": "node", "args": ["<path/to/your-server.mjs>"] } } }
```

Portable fallback: offer the same data as an npm script or a command-line tool and let the agent run
it with Bash. Same result, no risk of a wrong config format. Read access first; write access only
after they've seen it fail safely once.

**Clean up** (in the workbook too): `git config --unset core.hooksPath`, then `git switch main`.

## Wrap (0:44–0:50)

**Say:** "Who to follow: Matt Pocock's skills and AI Hero material, and the books the skills stand
on: Ousterhout, Feathers, Evans, Beck, Hunt and Thomas. The model already knows their words, so
naming the idea is enough. Now the 30-day card: one multiplier, one date."

**Do:** 3 minutes silent on the 30-day card, one line per table, then the exit ticket. Close on the
30-day test slide and stop.

**Exit ticket:** "Which one did you pick, when will you start it, and what date is your first
look-back?"

**Homework (the 30-day card):**

| When | Do |
|---|---|
| Day 1 | Pick one from the poll; decide which feature and which day. |
| Week 1 | Map one feature: destination, decisions, fog, frontier. |
| Week 2 | Run two tickets in parallel worktrees, or one handoff between sessions. |
| Week 3 | One overnight run, reviewed the next morning. |
| Week 4 | Write the traps you hit into memory or the vault, with Why and How to apply. |

Two weeks after the session, they re-score the AI-ready checklist at the bottom of
`workbooks/module-1.md`.

## If you're running late

| Behind by | Cut | Keep |
|---|---|---|
| 2 min | The handoff slide; one sentence instead (the template is in the workbook) | Lab 3.1 |
| 3 min | The stacked-branch part of the part 2 demo | Worktrees and the done-contract |
| 4 min | "Who to follow"; send it as a link in the follow-up message | The 30-day card and exit ticket |

Never cut a lab's proof step, or the exit ticket.

## If the demo fails

- **Part 1:** maps are paper-first; no model needed.
- **Part 2:** if `--bg` is rejected, use the `claude -p … &` fallback above, or skip the run and keep
  the plan.
- **Part 3:** the hook calls `node scripts/check-rules.mjs`, which is local and works offline.

## Notes

**On overnight runs.** Present them as the payoff of everything before: tickets small enough for one
session, test-first slices, and guardrails that make pushing impossible without a human. Never demo
an unattended run with push access.

**Don't leak.** The repo contract is facilitator-only. The fallback map above stays with you until
trios have tried.

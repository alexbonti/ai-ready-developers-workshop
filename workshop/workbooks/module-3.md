# Module 3 · Big features, parallel agents and memory that sticks

Everything you need for Session 3 is on this page: three labs, with every template you fill in. Work
top to bottom.

**Bring with you:** `../notes/spec.md` and your three tickets from Module 2, Lab 2.2, and a feature
from your own work that is too big for one agent session. No feature? Use `briefs/brief-3.md` in the
repo (CSV bulk import). Missed Module 2? Lab 3.2 has tickets you can use.

| Lab | Time |
|---|---|
| [3.1 Map a feature](#lab-31--map-a-feature) | 8 min |
| [3.2 Parallel tickets](#lab-32--parallel-tickets) | 7 min |
| [3.3 Skill and hook](#lab-33--skill-and-hook) | 6 min |

Setup is in [module-1.md](module-1.md), in this folder. Run every command from the `taskflow` folder
unless a step says otherwise.

**To undo all changes in the repo** (between labs, or when you get stuck):

```bash
git restore . && git clean -fd
```

## How every lab works

- Lab 3.1 is in **groups of three**, each with a role. Labs 3.2 and 3.3 are in **pairs**: one person
  types (the driver), the other reads, checks and says what's next (the navigator).
- Each lab has the same parts: **What and why**, **Steps**, **Done when**, and **Stuck?**
- Everything you write goes in `../notes/`, so undoing the repo never deletes it.

---

## Lab 3.1 · Map a feature

**8 min · groups of three: owner (knows the feature), mapper (writes), skeptic (asks "decided, or
fog?")**

### What and why

Some features are too big for one session: the context window fills, and the session drifts. In this
lab you plan one as a **map** of decision tickets, then find the **frontier**: the open tickets whose
blockers are all closed. A session picks one frontier ticket, resolves it, updates the map, and stops.

### Steps

1. **Set up** (before the clock). The mapper copies the template below into `../notes/map.md`. Use
   your own feature and your `spec.md`, or `briefs/brief-3.md`.

2. **Destination** (1 min). One or two lines: what is true when this is done, from the user's side.

3. **Decisions so far** (2 min). One line each, each linked to the ticket that holds the reasoning
   (`→ #3`). A line with no ticket is not decided yet: move it to **Fog**.

4. **Fog** (2 min). Every question nobody has answered. The skeptic's job is to push lines here.

5. **Out of scope** (1 min). At least two lines. This is what stops the build from wandering.

6. **Tickets and blockers** (1 min). One question per ticket. Mark which ticket blocks which.

7. **Find the frontier** (1 min). Circle (or bold) every open ticket whose blockers are all closed.
   That's what a session may pick up next. Everything else waits.

### The map template

```markdown
# Map: <feature>

## Destination
<What is true for the user when this is done. One or two lines.>

## Decisions
- <decision, one line> → #<ticket>
- <decision, one line> → #<ticket>

## Fog
- <open question nobody has answered>
- <open question>

## Out of scope
- <thing we will not do>
- <thing we will not do>

## Tickets
| # | Question this ticket answers | Blocked by | Status |
|---|---|---|---|
| 1 | | — | open |
| 2 | | 1 | open |

## Frontier
<Open tickets whose blockers are all closed. A session picks one of these.>
```

Rules for the map:

- One question per ticket.
- A line in Decisions without a link is not decided. Move it to Fog.
- A session picks one frontier ticket, resolves it, updates the map, and stops.

### Done when

- [ ] The map has Destination, Decisions, Fog and Out of scope, plus a ticket list with blockers.
- [ ] Nothing in Decisions is missing a link.
- [ ] A teammate could open `map.md` cold, pick the circled ticket, and know what to decide without
      asking you.

### Stuck?

- Writing code-shaped detail ("use a Map keyed by …")? You've left planning. The map is done when
  nothing is left to decide, not when the design is complete.
- Finished early? Write `../notes/HANDOFF.md` for a fresh session that will resolve the circled
  ticket. Use the handoff template below.

### The handoff template

Write a handoff when a session reaches its budget (about 150–200k tokens) and the work isn't done.
The next session starts lean: point at things, don't copy them.

```markdown
# HANDOFF: <ticket or feature>

Ticket: <link>
Spec: <path>
Decisions: <ADR or ticket links>
Done so far: <commit shas, one line each>
Next: <the one next step, test-first>
Open questions: <only the ones the next session must decide>
Load these skills: <names>
Check first: <the command that shows the real state, e.g. npm run check, git status>
```

Rules for the handoff:

- Links, not pasted content. The spec and commits already exist.
- No state the next session can measure ("tests pass", "branch is pushed"). Give the command instead.
- One next step, not a plan. The plan lives in the map and tickets.

---

## Lab 3.2 · Parallel tickets

**7 min · pairs: the driver writes the plan, the navigator questions the contract**

### What and why

Agents working in parallel only save time if they never edit the same file. That's decided in the
plan, not fixed afterwards. In this lab you plan three tickets so three agents could work at the same
time, each in its own **worktree** (a second folder checked out from the same repo, on its own
branch). Then you start one agent in the background and walk away.

### Your tickets

Use your three from Module 2, Lab 2.2, or these (*new* = the file doesn't exist yet). A **one-way
door** is a decision that's expensive to undo (data shape, public API); a **two-way door** is one you
can simply change later.

| # | Ticket | Files it touches | Blocked by | Door |
|---|---|---|---|---|
| T1 | Filter model + in-memory store | `src/domain/filter.ts` *(new)*, `src/store/memory.ts` | none | one-way |
| T2 | `GET/POST/DELETE /filters`, and apply a filter on `GET /tasks?savedFilterId=` | `src/routes/filters.ts` *(new)*, `src/routes/tasks.ts`, `src/server.ts` | T1 | one-way |
| T3 | Tests for the agreed behavior + error responses (400/404) | `tests/filters.test.ts` *(new)*, `AGENTS.md` | none | two-way |

### Steps

1. **Check the repo is clean** (before the clock):

   ```bash
   git status --porcelain   # prints nothing
   git worktree list        # one line
   ```

2. **Agree the contract first** (1 min). At the top of `../notes/parallel-plan.md`, write five lines
   that every ticket can rely on. Fill in the blanks. No agent starts until these exist:

   ```text
   Filter:  { id: string, name: string, query: ____ }
   Routes:  POST /filters -> ___ | GET /filters -> ___ | DELETE /filters/:id -> ___
   Apply:   GET /tasks?savedFilterId=<id> -> ___ ; unknown id -> ___
   Errors:  { error: { code, message } }
   Owners:  src/store/memory.ts -> T_ · src/routes/tasks.ts -> T_ · src/server.ts -> T_
   ```

3. **Give T1 its own folder** (2 min). In your plan, write one row per ticket:
   `ticket | branch | worktree | owner (agent or subagent) | files`. (A **subagent** is a separate
   agent that does a side task and returns only the answer.) Then create T1's worktree next to the
   repo, never inside it:

   ```bash
   git worktree add ../taskflow-t1 -b feat/filters-t1
   npm --prefix ../taskflow-t1 ci --offline
   ```

   The second line installs packages in the new folder (about 5 seconds, no internet needed).
   **Don't skip it:** without it, `npm run check` fails in that folder with `tsc` not found.

4. **Decide the merge order** (1 min). T2 needs T1's code, so build it on top of T1's branch:

   ```bash
   git worktree add ../taskflow-t2 -b feat/filters-t2 feat/filters-t1
   git worktree list      # you should see three lines: the repo, t1, t2
   ```

   In your plan, write the order as arrows: `T1 → T2 → T3`.

5. **Start one agent and walk away** (2 min). Go into T1's folder:

   ```bash
   cd ../taskflow-t1
   ```

   Write a prompt for T1 that ends with this **done-contract** (the last paragraph, which says
   exactly how the agent knows it's finished):

   ```text
   You are done when `npm run check` exits 0, you have changed only src/domain/filter.ts and
   src/store/memory.ts, and your last line is `DONE: <files you changed>`.
   ```

   Then start it in the background (verified on Claude Code 2.1.251):

   ```bash
   claude --bg "<your prompt>"
   claude agents          # lists background runs
   claude logs <id>       # shows what one is doing
   ```

   If your version rejects `--bg`:

   ```bash
   claude -p "<your prompt>" > run.log 2>&1 &
   ```

   Then go back to the main repo:

   ```bash
   cd -
   ```

6. **Name the risk** (1 min). One sentence in your plan: what would make these tickets *not* safe to
   run in parallel?

7. **Note where things stand** (as you leave). Write down where the background run's log is and its
   first line of output.

Your plan has four parts: **Contract** (5 lines), **Tickets** (the table), **Merge order** (arrows),
**Why not parallel** (one sentence). Keep it under 40 lines.

### Done when

- [ ] No file appears under two tickets in your plan.
- [ ] The merge order is written as arrows and never loops back.
- [ ] The background run has shown some progress, or printed `DONE:`.

### Stuck?

- Two tickets need the same file? Merge them into one ticket, or run them one after the other. Don't
  plan to "coordinate".
- Out of time? A correct contract with no run started still counts. Say so in the debrief.
- Finished early? Review the stack the way a reviewer would. This should show only T2's change:

  ```bash
  git diff feat/filters-t1...feat/filters-t2
  ```

**Clean up** (after the debrief):

```bash
git worktree remove ../taskflow-t1
git worktree remove ../taskflow-t2
```

If git refuses because the agent left changes you don't need, add `--force`.

---

## Lab 3.3 · Skill and hook

**6 min · pairs: one writes the skill, one writes the hook, then swap and review**

### What and why

A **skill** teaches the agent what to do. A **hook** is a script that runs at a fixed moment (here,
before a commit) and blocks the action when a check fails, so the part that matters happens every
time, whoever forgets. In this lab you save a task you keep re-explaining as a skill, and enforce its
must-never-skip part with a hook.

### Steps

1. **Make a branch:**

   ```bash
   git switch -c skill-and-hook
   ```

2. **Write the skill** (2 min). Either harden the skill you saved in Module 1, Lab 1.2:

   ```bash
   mkdir -p .claude/skills
   cp -r ../notes/<name> .claude/skills/
   ```

   …or create a new `.claude/skills/<name>/SKILL.md`, 40 lines or fewer, from the template below.

   The `description:` line is the trigger: it says what the skill does *and* when to use it. Either
   way, the skill must say exactly what it prints at the end. (This format is verified on Claude Code
   2.1.251. If your version ignores it, the same steps still work pasted as a normal prompt.)

3. **Write the hook** (2 min). This one blocks any commit that breaks the repo's rules:

   ```bash
   mkdir -p .githooks
   printf '#!/bin/sh\nnode scripts/check-rules.mjs || exit 1\n' > .githooks/pre-commit
   chmod +x .githooks/pre-commit
   git config core.hooksPath .githooks
   ```

   *Optional, Claude Code version* (verified on 2.1.251): add a `hooks` key to
   `.claude/settings.json` that runs your own guard script before every Bash command:

   ```json
   "hooks": { "PreToolUse": [ { "matcher": "Bash",
     "hooks": [ { "type": "command", "command": "node .claude/hooks/guard-commit.mjs" } ] } ] }
   ```

   `.claude/hooks/guard-commit.mjs` *(new, you write it)* reads the tool call as JSON on stdin and
   exits 2 to block. If the format differs in your version, keep the git hook and say so in your PR
   body.

4. **Prove both work** (1 min).
   - *Skill:* start a **new** `claude` session so it picks up the file, and ask for the task in plain
     words, without naming the skill. You should see it follow the skill's steps and end with the
     output the skill promises.
   - *Hook:* try to commit a line that breaks a rule:

     ```bash
     echo "// TODO later" >> src/domain/task.ts
     git add -A
     git commit -m wip
     ```

     You should see `FAIL rule-4 every TODO has an owner (1 compliant, 1 bare)`, and **no commit is
     made**. Undo it:

     ```bash
     git reset && git restore src/domain/task.ts
     ```

5. **Commit and write it up** (30 s):

   ```bash
   git add .claude/skills .githooks
   git commit -m "chore: add skill and pre-commit rules hook"
   ```

   In `../notes/pr-body.md`, write three lines:

   ```text
   skill fired: <how you saw it>
   hook blocked: <exit code + the message you saw>
   restore: <the command that undid the test change>
   ```

   Swap with your partner and review each other's work with the checklist below. A skill is code:
   check the trigger, the steps, and the output it promises.

### The skill template

```markdown
---
name: <three-words-max>
description: Use when <the situation, in the words you would actually type>. <What it makes Claude do.>
---

1. <First step. A verb: read, ask, run, write.>
2. <Next step.>
3. <Next step.>

Stop when <the condition that means the skill is done>.

Never <the one shortcut the model will be tempted to take>.

Last line: <exactly what it prints at the end>.
```

No idea what to write? Use this one:

```markdown
---
name: taskflow-verify
description: Run the three repo gates before a commit or PR and report pass/fail. Use when asked to verify, before commit, or before opening a PR.
---

1. Run `npm run typecheck`.
2. Run `npm run check:rules`.
3. Run `npm test`.
Stop at the first failure and report the file and line.
Last line: `verify: PASS` or `verify: FAIL <which gate>`.
```

Check before you save it:

- [ ] The description says **when**, not what it is. "Use when I ask to verify" beats "A verify
      skill".
- [ ] Every line changes what Claude does. Advice ("write clean code") gets cut.
- [ ] There's a stop condition and a stated last line.

### Review checklist (short)

Tick what holds. Look for the things an agent can't spot in its own work.

- [ ] **Trigger:** the skill's `description:` says when to use it, in words you'd really type.
- [ ] **Steps:** every step is an action, there's a stop condition, and the last line is stated.
- [ ] **Scope:** the commit holds only the skill and the hook. No unrelated changes, no new packages.
- [ ] **Enforcement:** the hook really blocked a bad commit, with a message a person can understand.
- [ ] **No double rules:** judgment lives in the skill; what must never be skipped lives in the hook.
- [ ] **Security:** no secrets in the diff, and the agent's permissions weren't widened.
- [ ] **Repeatable:** your partner can redo both proofs from your PR body alone.

Start each comment with a label so the author knows what must be fixed:

```text
blocking:   correctness, security, data loss
should-fix: scope, missing test, convention
nit:        style, naming, comment
question:   I might be missing context
praise:     this is the pattern I want more of
```

A good comment names the file and line, says what goes wrong, and suggests the smallest fix.

### Done when

- [ ] The skill is 40 lines or fewer, has a clear trigger line, and says exactly what it prints at
      the end.
- [ ] The hook refused a bad commit with a message a person can understand.
- [ ] Your partner could repeat both proofs from your PR body alone.

### Stuck?

- Not sure where a line goes? If it needs judgment, it goes in the skill. If it must never be
  skipped, it goes in the hook. Don't put the same instruction in both.
- Skill didn't load? Check the path is exactly `.claude/skills/<name>/SKILL.md`, that you started a
  new session, and that the description says *when*.

**Clean up** (to switch the hook off afterwards):

```bash
git config --unset core.hooksPath
git switch main
```

---

## Cards

The three ideas of this module, one card each. The rules behind all of them: **you own the review;
small diffs; verify, don't trust.**

### 3.1 · Work bigger than one session

**Idea:** a context window is a hard budget, so plan large work as a map of decision tickets, each
small enough for one session.

**Use it when:** a feature will not fit in one session, or a session is getting heavy.

**Three moves:** one map file (destination, decisions linked to tickets, fog, out of scope); work the
frontier, one ticket per session; hand off with links, not copies.

**Failure mode:** starting to code halfway through planning, so half-made decisions get made by the
model.

**Monday action:** map one feature with the map template from Lab 3.1.

---

### 3.2 · Parallel and unattended

**Idea:** more than one agent works only when each has its own files, its own done-contract, and a
human review at the end.

**Use it when:** you have independent tickets, or work that can run overnight.

**Three moves:** a git worktree per task; independent work to a side session, results you need now to
a subagent; overnight runs commit locally, never push, and get reviewed in the morning.

**Failure mode:** two agents editing the same file, or an unattended run that pushed.

**Monday action:** run two tickets in parallel worktrees and merge them in order.

---

### 3.3 · Memory that compounds

**Idea:** what you learn should make the next feature cheaper. Short facts go in memory; longer
reasoning goes in a vault; repeated mechanics become a skill plus a hook.

**Use it when:** you correct the agent the same way twice, or a trap costs you an afternoon.

**Three moves:** write each trap with *Why* and *How to apply*; keep runbooks, decisions and handoffs
in a plain-Markdown vault outside the repos; enforce the mechanical part of a skill with a hook.

**Failure mode:** memory used as a status board, full of state that went stale.

**Monday action:** write the three traps you hit this month, with Why and How to apply.

---

## Two weeks from now

Re-score yourself on the [AI-ready checklist](module-1.md#ai-ready-checklist) at the bottom of
`module-1.md`. Tick only what you've done in a real repo since, and compare with your first score.

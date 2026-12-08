# S3 · Parallel tickets

**Time:** 7 min (hard stop at 0:15) · **Who:** pairs. The driver writes the plan; the navigator
questions the contract. Solo is fine if the room has an odd number. · **You'll hand in:**
`../notes/parallel-plan.md`, plus one agent running in the background with a written done-contract.

## Goal

Plan the three saved-filters tickets from Session 2 so three agents could work on them at the same
time without their changes colliding when you merge them. Each ticket gets:

- its own **worktree** and branch (a worktree is a second folder checked out from the same git repo,
  on its own branch, so two agents never edit the same files),
- one owner for every file that more than one ticket might want,
- the **contract**: the shapes and routes the tickets agree on, so each one can rely on the others,
- a **merge order**: which branch gets merged first, second and third.

Then start the ticket that waits on nothing else as a **background run** (an agent working on its
own while you do something else), and leave it alone.

## What you need

- Your three tickets from `exercises/s2-grill-to-tickets.md`. Missed Session 2? Use the fallback
  tickets below. They are the standard way to split `briefs/brief-2.md`.
- The repo: `starter-repo/` (`taskflow`). Run every command from its root. Before you start,
  `git status --porcelain` prints nothing and `git worktree list` shows one path.
- `handouts/concept-cards.md` (card 3.2). `handouts/map-template.md` if you mapped the feature first.

**Fallback tickets.** Use these only if you don't have your Session 2 tickets. *New* means the file
doesn't exist yet. The **Door** column follows the Session 2 ticket shape: a **one-way door** is a
decision that is expensive to undo (data shape, public API); a **two-way door** is one you can simply
change later.

| # | Ticket | Files it touches | Blocked by | Door |
|---|---|---|---|---|
| T1 | Filter model + in-memory store | `src/domain/filter.ts` *(new)*, `src/store/memory.ts` | none | one-way |
| T2 | `GET/POST/DELETE /filters`, and apply a filter on `GET /tasks?savedFilterId=` | `src/routes/filters.ts` *(new)*, `src/routes/tasks.ts`, `src/server.ts` | T1 | one-way |
| T3 | Tests for the agreed behavior + error responses (400/404) | `tests/filters.test.ts` *(new)*, `AGENTS.md` | none | two-way |

This table matches the one in `handouts/lab-steps.md`. Two details it leaves out:

- T1 also covers the `{id,name,query}` shape, the per-user vs. team decision, and the
  create/read/update/delete helpers.
- T3 adds one `AGENTS.md` line. It is blocked by nothing because it tests the contract, which is
  fixed before anyone starts, not T2's code.

## Steps

1. **Write the contract first (1 min).** Write 5 lines at the top of `../notes/parallel-plan.md`:
   - the filter object shape,
   - the routes and their status codes,
   - who owns each shared file: `src/store/memory.ts`, `src/routes/tasks.ts`, `src/server.ts`.

   No agent starts until these lines exist.

2. **Give each ticket its own folder (2 min).** Write one row per ticket:
   `ticket | branch | worktree | owner (agent or subagent) | files`.
   A **subagent** is a separate agent that does a side task and returns only the answer.
   Put worktrees next to the repo, never inside it:

   ```bash
   git worktree add ../taskflow-t1 -b feat/filters-t1
   ```

   Worktrees do not share `node_modules/`. After each `git worktree add`, install packages in the new
   folder:

   ```bash
   npm --prefix ../taskflow-t1 ci --offline
   ```

   This takes about 5 s. It uses the npm cache your setup install filled, so it needs no network.
   Skip it and `npm run check` fails in the worktree with `tsc` not found. Then the done-contract can
   never pass.

3. **Decide the merge order (1 min).** If T2 needs T1's types, build T2's branch on top of T1's
   branch. This is called **stacking** branches:

   ```bash
   git worktree add ../taskflow-t2 -b feat/filters-t2 feat/filters-t1
   ```

   If T2 doesn't need T1's types, both branch off `main` and you merge T1 → T2 → T3. Write the order
   as arrows, not sentences.

4. **Start one background run (2 min).** Pick the ticket that waits on the fewest others. End its
   prompt with a **done-contract**: a last paragraph that says exactly how the agent knows it is
   finished. For example: *done when `npm run check` exits 0, the diff touches only its own files,
   and the last line is `DONE: <files>`*.

   Start the run from inside that ticket's worktree (packages were installed in step 2):

   ```bash
   cd ../taskflow-t1
   ```

   ```bash
   claude --bg "<prompt>"
   ```

   This, and the two commands below, are verified on 2.1.251. To check on the run:

   ```bash
   claude agents          # lists background runs
   claude logs <id>       # shows the output of one run
   ```

   Fallback if your version has no `--bg`:

   ```bash
   claude -p "<prompt>" > run.log 2>&1 &
   ```

   Or open an interactive terminal, start the agent there, and then ignore it.

5. **Name the risk (1 min).** Write one sentence: what would make these tickets *not* safe to run in
   parallel? Examples: a shared file, a one-way door, the order a migration must run in.

6. **Note where things stand (as you leave).** Write down where the background run writes its log and
   what its first line of output was.

## What you'll have at the end

`../notes/parallel-plan.md` with four sections:

- **Contract** (5 lines),
- **Tickets** (the table),
- **Merge order** (arrows),
- **Why not parallel** (one sentence).

Keep it under 40 lines. It is a plan, not a document.

## How you know it worked

- No shared file appears under two tickets.
- The merge order never loops back on itself.
- Before the debrief, the background run has either logged progress or printed `DONE:`.

If you can't get there in 7 minutes, a correct contract with no run started still counts. Say so in
the debrief.

## If people get stuck

If two tickets need the same file, don't plan to "coordinate". Either merge them into one ticket or
run them one after the other. The contract is what lets T3 write tests before T2's code exists: T3
tests the agreed shape, which no longer changes, not the code that implements it.

## If they finish early

Make the stack real and review it the way a reviewer would:

```bash
git diff feat/filters-t1...feat/filters-t2
```

This should show only T2's change. If T1's files show up in it, the branches were not stacked
correctly.

## Questions for the debrief

1. Which file did more than one ticket want, and what did you do about it?
2. What did you write in the done-contract? Could a stranger tell from the log alone whether it was
   met?
3. Which ticket was the one-way door, and did it go first?

## Facilitator notes

**Solution sketch.** A healthy plan looks like this:

- T1 owns `src/domain/filter.ts` + `src/store/memory.ts`.
- T2 owns `src/routes/filters.ts` + `src/routes/tasks.ts` + `src/server.ts`.
- T3 owns `tests/filters.test.ts` + one `AGENTS.md` line.
- Merge order T1 → T2 → T3. T3 may start from the contract.
- The background run is T3 (tests against the contract) or T1 (the most isolated). Never T2 if
  another ticket also touches `src/server.ts`.
- A good done-contract names files and commands. A bad one says "when it looks good" or "when done".

**What bad looks like.**

- A worktree with no `node_modules/`, so the background run can never get `npm run check` to exit 0.
- Two tickets that both list `src/store/memory.ts`.
- A plan with three worktrees but no contract.
- "We will coordinate in Slack."
- A background run with no place where its log goes.
- Someone starting all three agents in the same folder, then asking why the diff is 600 lines of
  conflicts.

**Clean up** (after the debrief):

```bash
git worktree remove ../taskflow-t1
git worktree remove ../taskflow-t2
```

This works even with `node_modules/` installed. Add `--force` only if the agent left changes you
don't need.

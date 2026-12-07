# S3 · Parallel tickets

**Timebox:** 7 min (hard stop at 0:15) · **Grouping:** pairs — driver plans, navigator challenges the contract; solo works if the room is odd · **Output artifact:** `parallel-plan.md` at the repo root, plus one agent run started in the background with a written done-contract.

## Goal

Turn the three saved-filters tickets you wrote in Session 2 into a plan three agents could execute without merge hell: each ticket gets a worktree and branch, a single owner for every shared file, the interface contract that crosses the boundary, and a merge order. Then start the least-blocked ticket as a background run and walk away from it.

## Inputs

- Your three tickets from `exercises/s2-grill-to-tickets.md`. If you missed Session 2, use the fallback below — it is the canonical decomposition of `briefs/brief-2.md`.
- Repo: `starter-repo/` (`taskflow`), every command runs from its root. `git status --porcelain` is empty and `git worktree list` shows one path.
- `handouts/concept-cards.md` (card 3.1), `handouts/eval-template.md` (only if you want the plan to double as an eval case).

**Fallback tickets** (use only if you do not have your Session 2 ones; paths marked *new* do not exist yet; doors follow the Session 2 ticket shape):

| # | Ticket | Touches | Blocked by | Door |
|---|---|---|---|---|
| T1 | Filter model + in-memory store: `{id,name,query}`, per-user vs team decision, CRUD helpers | `src/domain/filter.ts` *(new)*, `src/store/memory.ts` | none | one-way |
| T2 | HTTP surface: `GET/POST/DELETE /filters`, apply on `GET /tasks?savedFilterId=` | `src/routes/filters.ts` *(new)*, `src/routes/tasks.ts`, `src/server.ts` | T1 | one-way |
| T3 | Behavioral tests from the contract + error shapes (400/404) + one `AGENTS.md` line | `tests/filters.test.ts` *(new)*, `AGENTS.md` | none — tests the frozen contract | two-way |

## Steps

1. **Contract first (1 min).** Write 5 lines at the top of `parallel-plan.md`: the filter object shape, the routes plus status codes, and who owns each shared file (`src/store/memory.ts`, `src/routes/tasks.ts`, `src/server.ts`). No agent starts until these lines exist.
2. **Map tickets to isolation (2 min).** One row per ticket: `ticket | branch | worktree | owner (agent or subagent) | files`. Sibling directories, never nested: `git worktree add ../taskflow-t1 -b feat/filters-t1`. Worktrees do not share `node_modules/` — the agent edits in the worktree, you verify in the main tree (`npm run check`).
3. **Order the merges (1 min).** If T2 needs T1's types, stack it: `git worktree add ../taskflow-t2 -b feat/filters-t2 feat/filters-t1`; otherwise both branch off `main` and merge T1 → T2 → T3. Write the order as an arrow chain, not prose.
4. **Start one background run (2 min).** Pick the least-blocked ticket and give the agent a done-contract as its last paragraph: *done when `npm run check` exits 0, the diff touches only its own files, and the last line is `DONE: <files>`*. Start it with `claude --bg "<prompt>"` (verified on 2.1.251; `claude agents` lists it, `claude logs <id>` tails it). Fallback: `claude -p "<prompt>" > run.log 2>&1 &`, or an interactive terminal you then ignore.
5. **Name the risk (1 min).** One sentence: what would make these tickets *not* parallel? (shared file, one-way door, migration order.)
6. **Hand off state (as you leave).** Record where the background run logs to and what its first line of output was.

## Output artifact

`parallel-plan.md` with four sections: **Contract** (5 lines), **Tickets** (table), **Merge order** (arrow chain), **Why not parallel** (one sentence). Keep it under 40 lines — it is a plan, not a document.

## Success signal

No shared file appears under two tickets; the merge order has no cycles; the background run has either logged progress or printed `DONE:` before the debrief. If you cannot reach that in 7 minutes, a correct contract with no run started still counts — say so in the debrief.

## Hint

If two tickets need the same file, do not add coordination. Either merge them into one ticket or serialize them. The contract is what lets T3 write tests before T2's code exists: it tests the frozen shape, not the implementation.

## Stretch

Make the stack real and review it as a reviewer would: `git diff feat/filters-t1...feat/filters-t2` should contain only T2's concern. If the diff leaks T1's files, the branches were not stacked correctly.

## Debrief questions

1. Which file did more than one ticket want, and what did you do about it?
2. What did you write in the done-contract, and could a stranger tell from the log alone whether it was met?
3. Which ticket was the one-way door, and did it go first?

## Facilitator notes

**Solution sketch.** A healthy plan looks like: T1 owns `src/domain/filter.ts` + `src/store/memory.ts`; T2 owns `src/routes/filters.ts` + `src/routes/tasks.ts` + `src/server.ts`; T3 owns `tests/filters.test.ts` + one `AGENTS.md` line. Merge order T1 → T2 → T3; T3 may start from the contract. The background run is T3 (tests against the contract) or T1 (most isolated), never T2 if `src/server.ts` is also touched by another ticket. A good done-contract names files and commands; a bad one says "when it looks good" or "when done".
**What bad looks like.** Two tickets listing `src/store/memory.ts`; a plan with three worktrees but no contract; "we will coordinate in Slack"; a background run with no log destination; someone starting all three agents in the same folder and then asking why the diff is 600 lines of conflict.

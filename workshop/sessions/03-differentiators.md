# Session 3 — The Multipliers

**50 min · 3 concepts · optional and compounding · reference tool: Claude Code**

Run sheet for the facilitator. Deck: the Module 3 Claude Slides deck (15 slides; the HTML deck in `slides/session-3.html` reflects the previous flow). Exercises: `exercises/s3-map-a-feature.md`, `exercises/s3-parallel-tickets.md`, `exercises/s3-skill-and-hook.md`. Repo facts come only from the repo contract (facilitator-only).

The arc: Session 1 said a context window is a budget. This session is what you do when the work is bigger than that budget, when you want more than one agent working, and when you want what you learn to stick. Nothing here is required; everything here compounds.

## By the end you can…

1. **Work bigger than one session** — map a feature into decision tickets, work the frontier one ticket per session, and hand off with links, not copies.
2. **Run parallel and unattended work** — a worktree per task, side session vs subagent, and an overnight run that commits locally, never pushes, and gets reviewed in the morning.
3. **Make memory compound** — record traps with Why and How to apply, keep longer reasoning in a plain-Markdown vault, and turn a repeated correction into a skill plus a hook.

## Before the room

| Item | Detail |
|---|---|
| Repo state | `taskflow` on `main`, clean; `git worktree list` shows one path. Rehearse worktrees in `/tmp`. |
| Printouts | `handouts/map-template.md`, `handouts/handoff-template.md`, `handouts/skill-template.md`, `handouts/review-checklist.md`, `handouts/concept-cards.md` (cards 3.1–3.3); 30-day cards; exit cards. |
| Attendee input | The feature they brought, plus their Session 2 spec and tickets. Fallback: `briefs/brief-3.md`. |
| Rehearse | One map for `brief-3`; one worktree pair; one background run with a done-contract. |

## Timing at a glance

| Time | Min | Segment | Mode | Output |
|---|---|---|---|---|
| 0:00–0:03 | 3 | Poll: which wall do you hit first? | group | Tally on the board |
| 0:03–0:18 | 15 | **C1 Work bigger than one session** | teach 4 · trio 8 · debrief 3 | `map.md` with the frontier circled |
| 0:18–0:32 | 14 | **C2 Parallel and unattended** | teach 4 · pair 7 · debrief 3 | `parallel-plan.md` + one background run |
| 0:32–0:44 | 12 | **C3 Memory that compounds** | teach 4 · pair 6 · debrief 2 | a skill, a hook, two proof lines |
| 0:44–0:50 | 6 | Who to follow · 30-day card · exit ticket | group | 30-day cards, exit cards |

Hands-on: 21 minutes.

## Poll — 0:00–0:03 (3 min)

**Say.** "Which wall do you hit first? A: the work outgrows one session. B: one agent at a time, and you watch it. C: you re-explain the same traps every week. Each is one part of today."

**Do.** Hands up, tally on the board. The tally sets the default on the 30-day card.

## C1 — Work bigger than one session — 0:03–0:18 (15 min)

**Objective.** Trios map their feature into decision tickets and find the frontier.

**Say.** "A context window is a hard budget, so plan large work as a map of decision tickets, each sized to one session. One index file: the destination, the decisions so far, one line each and linked to the ticket that holds the reasoning, the fog not yet ticketed, and what is out of scope. A session picks one frontier ticket — open, with all its blockers closed — resolves it, updates the map, and stops. Plan, don't do: the map is done when nothing is left to decide. When a session gets heavy, `/handoff` writes a short doc for a fresh agent that points at specs, ADRs and commits instead of copying them. Then `to-spec`, `to-tickets`, `implement`."

**Show.** The map slide, "Plan, don't do", the handoff slide. If useful, `fixtures/agent-dump.patch` (417 lines in one go) as what happens without a map.

**Do.** `exercises/s3-map-a-feature.md`, 8 min, trios: owner, mapper, skeptic.

**Debrief.** "How many lines moved from Decisions to Fog?" **Takeaway:** a line without a ticket is not decided.

## C2 — Parallel and unattended — 0:18–0:32 (14 min)

**Objective.** Pairs plan their tickets to run at once without collisions and start one background run.

**Say.** "Each parallel task gets its own git worktree, so two agents never edit the same files. Before rebasing a stack, list the worktree branches: `--update-refs` silently skips branches checked out elsewhere. Independent work goes to its own session; work whose result you need now goes to a subagent. A local process rig — one `mprocs` config — starts every service a feature needs, each on its own worktree and database. And overnight: a scheduled task works the code tickets test-first in isolated worktrees, commits locally, never pushes, and the morning review walks each one: diff, tests, keep, rework or discard."

**Show.**
```sh
git worktree add ../taskflow-t1 -b feat/filters-t1                 # -> Preparing worktree (new branch 'feat/filters-t1')
git worktree add ../taskflow-t2 -b feat/filters-t2 feat/filters-t1 # stacked: t2 starts on t1
git worktree list                                                  # -> main + 2 worktrees (3 lines)
git diff feat/filters-t1...feat/filters-t2                         # review: only T2's concern
# one agent per worktree, one ticket each; then stack + review
```
Expected: one run per worktree, two small commits, diff with zero overlap in files. Point at: the three paths in `git worktree list`, then the three-dot diff — the stack is reviewable one layer at a time.
```sh
# background run — verified on Claude Code 2.1.251
claude --bg "<ticket>. DONE WHEN: npm run check exits 0 and only <files> changed. Last line: DONE: <files>"
claude agents                  # list background sessions
claude logs <id>               # tail one; `claude attach <id>` to take it over
```
Expected: `--bg` prints a session id and returns to the prompt immediately; the run keeps going while you teach. Fallback if the flag is rejected on your build: `claude -p "<same prompt>" > run-t1.log 2>&1 &`, or the same `DONE WHEN` paragraph as the last message in an interactive terminal, then walk away.

**Do.** `exercises/s3-parallel-tickets.md`, 7 min, pairs.

**Debrief.** "What would make your tickets not parallel?" Expected: a shared file, a one-way door, a migration order. **Takeaway:** isolation on disk, a contract before any agent starts, a human review at the end.

## C3 — Memory that compounds — 0:32–0:44 (12 min)

**Objective.** Pairs turn one repeated correction into a skill and enforce its mechanical part with a hook.

**Say.** "Session 1 said memory records decisions, not state. Next to Claude's memory, keep a vault: a folder of plain Markdown, one folder per project, with runbooks, decisions with their full reasoning, and a README and HANDOFF per piece of work. Claude reads it with normal file tools; it lives outside the repos so nothing leaks into a PR. Same rule: decisions and reasons, never state a command can measure. And when a correction repeats, make it a skill — then enforce the part that must never be skipped with a hook. A rule written only in prose is a suggestion."

**Show.** The vault slide; then `scripts/check-rules.mjs` as the deterministic gate a hook can call.

**Do.** `exercises/s3-skill-and-hook.md`, 6 min, pairs. Many will harden the skill they wrote in Session 1.

**Debrief.** "Did the hook block something the skill alone would have let through?" **Takeaway:** skills teach, hooks enforce.

## Close — 0:44–0:50 (6 min)

**Say.** "Who to follow: Matt Pocock's skills and AI Hero material, and the books the skills stand on — Ousterhout, Feathers, Evans, Beck, Hunt and Thomas. The model already knows their words, so naming the idea is enough. Now the 30-day card: one multiplier, one date."

**Do.** 3 minutes silent on the 30-day card, one line per table, then the exit ticket. Close on the 30-day test slide and stop.

## Cut list if you are behind

| Behind by | Drop | Keep |
|---|---|---|
| ~2 min | Handoff slide becomes one sentence; the template is on the handout | the map exercise |
| ~3 min | The stacked-branch part of the C2 demo | worktrees and the done-contract |
| ~4 min | "Who to follow" becomes a link in the follow-up message | the 30-day card and exit ticket |

## If the demo fails

- **C1:** maps are paper-first; no model needed.
- **C2:** if `--bg` is rejected, use the `claude -p … &` fallback in the Show block, or skip the run and keep the plan.
- **C3:** the hook calls `npm run check:rules`, which is local.

## Homework / 30-day card

| When | Do |
|---|---|
| Day 1 | Pick one from the poll; decide which feature and which day. |
| Week 1 | Map one feature: destination, decisions, fog, frontier. |
| Week 2 | Run two tickets in parallel worktrees, or one handoff between sessions. |
| Week 3 | One overnight run, reviewed the next morning. |
| Week 4 | Write the traps you hit into memory or the vault, with Why and How to apply. |

## Exit ticket question

"Which one did you pick, when will you start it, and what date is your first look-back?"

## Facilitator notes

**Map answer key.** A fallback map for `brief-3` is in `exercises/s3-map-a-feature.md`.

**On overnight runs.** Present them as the payoff of everything before: tickets small enough for one session, test-first slices, and guardrails that make pushing impossible without a human. Never demo an unattended run with push access.

**Do not leak.** The repo contract is facilitator-only.

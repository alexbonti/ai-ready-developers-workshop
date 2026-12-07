# Session 1 — Foundations

**50 min · 3 concepts · in-person, hands-on · room for 10–25 developers · reference tool: Claude Code**

Run sheet for the facilitator. Deck: `slides/session-1.html` (outline: `slides/session-1.md`; present from `slides/index.html`). The deck's four audience stops are taken from the teach and debrief windows below — no extra minutes. Exercises: `exercises/s1-prompt-makeover.md`, `exercises/s1-agents-md.md`, `exercises/s1-split-the-dump.md`. Repo facts come only from `internal/repo-spec.md`. Never hand the internal folder to attendees.

## By the end you can…

1. **Spec a request** — write a prompt with goal, context, constraints, examples and a definition of done, get a plan before code, and keep one change per turn.
2. **Keep project memory in the repo** — say what belongs in `AGENTS.md`, cut the bloated file to ≤80 lines, and add three gotchas the agent surfaces.
3. **Keep every change revertable** — split a ≥400-line patch into three logical commits with conventional messages and a reviewable PR body, and name what you would revert first.

## Before the room

| Item | Detail |
|---|---|
| Pre-work (attendees) | Node ≥22, npm, git, Claude Code installed and signed in; repo cloned; `npm ci` run once; `npm test` green. See the facilitator guide for the exact pre-work message. |
| Repo state | `taskflow` on `main`, `git status --porcelain` empty. If dirty, reset before doors open. |
| Printouts | `handouts/prompt-template.md`, `handouts/pr-template.md`, `handouts/review-checklist.md`, `handouts/concept-cards.md`, `handouts/ai-ready-checklist.md`; one card per attendee for the exit ticket. |
| Board | Pre-work "failed prompts" board. If empty, pairs use the examples inside `exercises/s1-prompt-makeover.md`. |
| Screen | `slides/overture.html` open on the projector before the doors open: 3 slides on the method, the nine-concept arc and the artifacts. It runs before the clock; leave slide 2 up while people settle. |
| Rehearse | C1 vague-vs-spec end to end once; save both `git diff --stat` outputs as the offline fallback. Print the two C1 diffs and `fixtures/agent-dump.patch`. |

## Timing at a glance

| Time | Min | Segment | Mode | Output |
|---|---|---|---|---|
| 0:00–0:04 | 4 | Open: rules, poll, `taskflow` | group | Shared baseline, repo running |
| 0:04–0:18 | 14 | **C1 Prompting as specification** | teach 2 · demo 3 · pair 6 · debrief 3 | `prompt-v2.md`, two diff stat lines |
| 0:18–0:32 | 14 | **C2 The repo is the agent's memory** | teach 2 · demo 3 · pair 6 · debrief 3 | `AGENTS.md` ≤80 lines, three gotchas |
| 0:32–0:46 | 14 | **C3 Git as the safety net** | teach 2 · demo 3 · pair 6 · debrief 3 | 3 commits, PR body, 2 review notes |
| 0:46–0:50 | 4 | Wrap: baseline, homework, exit ticket | group | Filled exit cards |

## Open — 0:00–0:04 (4 min)

**Objective.** Set the room norms, measure current AI usage, and get `taskflow` green on every laptop.

**Say.** "Three rules for the next 50 minutes. One: hands on the wheel — laptops open for exercises, half-closed while I talk. Two: scratch repo only — everything today runs in `taskflow`; no client repos, no production code, no secrets. Three: the 90-second rule — stuck for 90 seconds, raise a hand; we debug in public. Quick poll, hands up: who uses an AI coding tool daily? weekly? tried it and stopped? Good — that is the real distribution. This is `taskflow`: a small task API, Node 22 plus TypeScript strict, vitest, in-memory store, port 4310. Three concepts: how you ask, where the agent keeps its memory, how you keep every change undoable. Reference tool is Claude Code; the ideas are tool-agnostic."

**Show.** Overture first, before the clock: `slides/overture.html` slides 1–2 while people settle; if the room is already seated at 0:00, show slide 2 for 40 seconds and start the timer afterwards. Then the rules slide.

```bash
npm test                 # 4 test files, ≥14 tests, 0 failing
npm run check            # typecheck + check:rules + test, all green
```

Point at `package.json` scripts, not `README.md`: the README is deliberately stale, a preview of the memory problem in C2. Do not debug installs on the clock.

**Do.** Poll on a whiteboard and keep the counts for the wrap. Everyone runs `npm test` (60 s). Move anyone red next to a working laptop.

**Debrief.** Bridge one-liner: "The repo already documents itself for humans; today we make it legible to an agent." No discussion yet.

**If it goes wrong.** Someone's setup is broken: pair them, do not reinstall in the room.

## C1 — Prompting as specification — 0:04–0:18 (14 min)

**Objective.** Pairs rewrite one bad prompt into a spec, run the best version, and see the difference in diff size and first-try success.

**Say.** "A prompt is a specification, not a wish. 'Add sorting to tasks' leaves the agent guessing: sort by what, which direction, what about missing dates, do tests change? It does not ask — it picks, confidently. Five parts fix that: goal, context, constraints, examples, definition of done. Give the why — 'the dashboard needs priority order' changes what the agent optimizes for. Ask for a plan before code: plans are cheap, diffs are not. And one change per turn, so you can tell which change broke the tests."

**Show.**

```bash
cat briefs/brief-1.md
git status --porcelain        # must be empty
```

Run 1, in Claude Code on clean `main`: **"Add sorting to the tasks endpoint."** Then:

```bash
git diff --stat              # record file count
npm test                     # green? did anything cover sorting?
git restore .                # restore before run 2; remove any new files shown by git status
```

Run 2, same brief, spec prompt:

```text
Goal: add sorting to GET /tasks.
Context: taskflow, Node ≥22, TypeScript strict, vitest, in-memory store. Read AGENTS.md and briefs/brief-1.md.
Constraints: support ?sort=priority|dueDate; priority high first; keep default order when the parameter
is absent; unknown sort → 400 in the usual error shape; compose with projectId and status filters; no new
dependencies; one change per turn.
Examples: ?sort=priority → high, normal, low. ?sort=dueDate → earliest first, undated last; cover the same-priority tie case with a test.
Done: npm test green (both sorts, tie case, filter composition), npm run typecheck clean, npm run check:rules green.
Show me the plan before editing.
```

Then `git diff --stat`, `npm test`, `npm run typecheck`.

Expected shape, not exact counts:

| Run | Files changed | Tests | First try? |
|---|---|---|---|
| Vague | usually 1–3, often no test file | green but sorting uncovered | no: one sort key, wrong priority order, or a default sort nobody asked for |
| Spec | `src/routes/tasks.ts` + `tests/tasks.test.ts` | green, both keys covered | yes: plan matches brief |

Point at the diff size, whether a test file appears, and whether the plan names both `?sort=` values before any edit.

**Do.** `exercises/s1-prompt-makeover.md`, 6 min, pairs driver/navigator with a swap at 3:00. Output: `prompt-v2.md` plus one diff stat line. Call "3 minutes left" and "swap" out loud.

**Debrief.** "What did the vague prompt actually build?" Expected: a different feature, one sort key, a response-shape change, or no tests. **Takeaway:** the agent is rarely under-specified about code; it is under-specified about intent.

**If it goes wrong.** Failure mode: the agent confidently solves a different problem. Recovery: stop, ask for the plan only, restate the definition of done, `git restore .`, rerun. If the model is slow, pair reviews the prompt against the five parts before running it.

---

## C2 — The repo is the agent's memory — 0:18–0:32 (14 min)

**Objective.** Pairs prune `AGENTS.md` from ~120 to ≤80 lines, delete false commands, and add three gotchas the agent surfaces.

**Say.** "Chat history is not memory. Every session starts empty; the repo starts full. Durable knowledge — how to run tests, what the architecture is, which conventions are non-negotiable, which traps the build has — belongs in a file the agent reads every time. `AGENTS.md` is the vendor-neutral name; `CLAUDE.md` is the reference tool's conventional name. Same job: a short, current, project-specific map. This repo's `AGENTS.md` is about 120 lines, mixes generic advice with an invented `npm run lint`, and reads as never edit tests — three different ways to waste a session. We will make it true and short. `/init` can draft one from the repo (verified on 2.1.251: `/init` is a built-in skill) — treat the output as a first pass, not the answer."

**Show.**

```bash
wc -l AGENTS.md                 # ~120
grep -n "npm run\|npm test\|lint" AGENTS.md
npm run lint                    # fails: Missing script: "lint"
npm test                        # green — the file is wrong, the repo is fine
cat .claude/settings.json       # permissions allowlist example
sed -n "1,40p" scripts/check-rules.mjs     # the four guardrail rules
```

Expected: `wc -l` around 120; `grep` shows the invented lint command; `npm run lint` exits non-zero with `Missing script: "lint"`. The file also reads as "never edit tests", which fights the work; `sed` shows the four guardrail rules. Point at the three kinds of waste: wrong commands, generic advice that is true in any repo, and a rule that fights the work. Show `docs/adr/0001-in-memory-store.md` and `docs/adr/0002-dates-are-calendar-days.md` as the source of two real gotchas.

**Do.** `exercises/s1-agents-md.md`, 6 min, pairs. Output: `AGENTS.md` at ≤80 lines, three gotchas, and the `wc -l` number on the board.

**Debrief.** "Which gotcha would have cost you a full session?" Expected: the store resets on restart (ADR 0001); due dates are local calendar days (ADR 0002); `npm run check` runs three gates; no `as` casts outside `src/shared/`; no bare `TODO`; comment ratio under 15%; tests are expected to change. **Takeaway:** write the file for the next session, not for today's reader.

**If it goes wrong.** Failure mode: the file rots into documentation nobody reads. Recovery: cut generic advice first, then compress commands into a table. If time is short, prune only and assign the three gotchas as homework; announce it so the debrief stays honest.

## C3 — Git as the safety net — 0:32–0:46 (14 min)

**Objective.** Pairs split `fixtures/agent-dump.patch` into three commits, write a PR body, and review a neighbor's branch with the checklist.

**Say.** "Agent speed is real; the risk is not bad code, it is unrecoverable history. A 400-line change as one commit cannot be bisected, cannot be reverted halfway, and cannot be reviewed in the time a reviewer actually has. So: trunk-based work, reviewable PRs under 400 lines, one logical change per commit, conventional commit messages, and a PR body that says what, why, and how you verified. Stacked diffs let reviewers take slices. Two-way doors — renaming a helper — merge fast; one-way doors — a new endpoint or data contract — get the review. Git is the net: every step revertable."

**Show.**

```bash
git apply --stat fixtures/agent-dump.patch    # 4 files, ~400 added lines
git apply fixtures/agent-dump.patch
git status --short                            # 3 new files, 1 modified: src/server.ts
```

Then stage by concern, one commit each:

```bash
git add src/domain/import.ts
git commit -m "feat(import): parse and validate CSV rows"
git add src/routes/import.ts src/server.ts
git commit -m "feat(import): add POST /imports dry-run and apply"
git add tests/import.test.ts
git commit -m "test(import): cover parse, apply, and error paths"
git log --oneline -3
npm test && npm run typecheck && npm run check:rules
```

Expected: three subjects that each name one concern; all gates green. Point at `briefs/brief-3.md` as the source of the three concerns, the <400-line reviewer budget, and the PR body: what changed, why, how verified. The patch is about 400 lines, at the edge of the reviewer budget even when split: ask where the cut line would be, or whether it should be stacked.

**Do.** `exercises/s1-split-the-dump.md`, 6 min: 4 min split and write the PR body, 2 min swap and review with `handouts/review-checklist.md`. Output: three commits, a PR body, two review comments.

**Debrief.** "If `POST /imports` misbehaved in production, which commit do you revert?" Expected: the route and wiring commit; the domain parser and tests survive, so the revert is surgical. **Takeaway:** a commit is a unit of revert, not a unit of typing.

**If it goes wrong.** Failure mode: one giant commit that cannot be bisected. Recovery: `git reset --soft HEAD~1`, then re-stage by concern. Patch will not apply: `git status --porcelain` is not empty — `git stash -u` or restore, then retry.

---

## Wrap — 0:46–0:50 (4 min)

**Objective.** Leave every attendee with a five-item baseline, homework, and a named next step.

**Say.** "Five things make you AI-ready at baseline. One: you can turn a request into a spec with a definition of done. Two: you ask for a plan before code and keep one change per turn. Three: your repo has a short, true `AGENTS.md` with commands and gotchas. Four: every change is a small commit on a branch you can revert. Five: you run the gates and read the diff before you merge. Homework is under an hour: one rewritten prompt, one pruned memory file, one commit-split plan. Next session: ambiguity, context, and review at scale."

**Show.** `slides/session-1.html`, slides 13–14: the five-item baseline, then the homework line. Repeat the poll counts from the open and compare.

**Do.** Hand out cards. Two lines: the baseline item you will fix first with its smallest step; one question you still have. Collect at the door.

**Debrief.** Read three cards aloud, answer the cheapest question, park the rest in the follow-up channel.

**If it goes wrong.** Running over: keep the baseline and homework, cut the card read-out.

## Cut list if you are behind

| Behind by | Drop | Keep |
|---|---|---|
| ~2 min | C1: run only the spec prompt live; show the vague run from the printout | C1 exercise and debrief |
| ~4 min | C3 swap review; pairs self-review with the checklist | three commits and PR body |
| ~6 min | C2 exercise becomes a 2-min demo; gotchas move to homework | C1 and C3 exercises in full |

Never cut: the spec prompt in C1, the three-commit split in C3, and the exit ticket.

## If the demo fails

- **C1 (model slow or unavailable):** show the two pre-captured `git diff --stat` printouts, ask pairs which one came from the spec prompt and why. Run the exercise as prompt-and-plan on paper, execute only if the model returns. No API needed to learn the concept.
- **C2 and C3:** every command is local. Skip `/init`; the failing `npm run lint` carries the point, and patch, git, and tests work offline after pre-work `npm ci`.
- **Projector dead:** timings on the whiteboard, exercise briefs are on every laptop, demo runs on one attendee screen.

## Homework

1. Rewrite one real prompt with the five parts using `handouts/prompt-template.md`; post it before Session 2 (15 min).
2. Prune your team's `AGENTS.md` or draft one at ≤80 lines; run every command in it once (20 min).
3. Take one change you shipped as a single commit; write the split you would do today, then self-assess with `handouts/ai-ready-checklist.md` and bring one gap (15 min).

## Exit ticket question

"Which of the five baseline items will you fix first, and what is the smallest first step?" Plus, optionally, "one question you still have."

## Facilitator notes

**What to watch for.** One person driving both laptops; pairs skipping the plan and letting the agent code; `AGENTS.md` getting longer instead of shorter; commits made before staging by concern; review comments about style instead of risk. Fix by naming the behavior out loud, not by taking the keyboard.

**Common mistakes.** A prompt with no definition of done, so "done" becomes whatever the agent produced. A memory file full of generic best practice and missing the one command that matters. A PR body that describes the diff instead of the verification. Reviewing a 400-line patch top to bottom instead of asking what could break.

**Exercise answers — prompt makeover.** A good v2 names the endpoint, both sort keys, priority order, the no-parameter default, no new dependencies, a test requirement, and asks for a plan; bad v2 is a longer version of the same wish with no constraints or done criteria.

**Exercise answers — AGENTS.md.** The answer is roughly 60–75 lines with a commands table, a five-line architecture map, conventions, three gotchas (in-memory reset, calendar-day dates, three gates in `check`), and never-do rules; delete `npm run lint`, delete "never edit tests", delete anything true in every repo.

**Exercise answers — split the dump.** Commits are domain parser, route plus `src/server.ts` wiring, tests; messages are conventional and concern-scoped; the PR body states what, why, how verified, and the review checklist catches a commit that mixes concerns and a PR body that lists files instead of verification. Full sketches are in each exercise file.

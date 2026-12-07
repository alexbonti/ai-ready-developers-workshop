# Session 3 — The Multipliers · 50 min · 3 concepts · in-person · 10–25 devs · laptops · reference tool: Claude Code

Deck: `slides/session-3.html` (outline: `slides/session-3.md`; present from `slides/index.html`). The deck's four audience stops are taken from the teach and debrief windows below — no extra minutes.

**Optional, not compulsory — the clear difference.** Sessions 1–2 give every developer the floor. This one compounds: every artifact here (a parallel plan, an eval scorecard, a skill, a hook) is reused on the next ticket and by the team. If the room is low on energy, run C1 + capstone and send C2/C3 home as homework (see cut list).

## By the end you can…

1. Split one feature across two agents in two git worktrees, with the interface contract and merge order written down before either agent starts.
2. Write 5 evals for one workflow, score a prompt change before/after, and turn one retro finding into a deterministic guardrail that runs as a command.
3. Ship one reusable skill and one enforced hook for a task your team repeats weekly, as a reviewed PR.

## Before the room

- **Facilitator:** read `facilitator-guide.md` (room plan, per-session keys, failure drills) and this sheet's answer keys; rehearse C1 and C2 once, they are the ones that overrun.
- **Repo state:** `starter-repo/` (`taskflow`, port 4310) on `main`, one commit (`chore: initial commit`), clean tree, `node_modules/` installed. Demos that write files run in `cp -r starter-repo /tmp/taskflow-demo`; `starter-repo/` stays clean.
- **Attendees need:** laptop with the agent CLI authenticated and their **Session 2 outputs**: the three saved-filters tickets from `exercises/s2-grill-to-tickets.md` and their exported session transcript (used for the C2 retro).
- **Screen:** two terminals visible (or 2-up split) for C1; one terminal + editor for C2/C3. Git with `git worktree` (2.5+).
- **Print/queue:** `handouts/eval-template.md`, `handouts/retro-prompt.md`, `handouts/review-checklist.md`, `handouts/concept-cards.md` (cards 3.1–3.3, one set per table), blank commitment cards.
- **Repo facts used:** `npm run check`, `npm run check:rules`, `scripts/check-rules.mjs`, `briefs/brief-2.md`, `fixtures/review-me.patch`, `POST /archive/run` — nothing outside `internal/repo-spec.md`.

## Timing at a glance

| Time | Min | Segment | Mode | Output |
|---|---|---|---|---|
| 0:00–0:03 | 3 | Framing: three multipliers, pick one | Talk + poll | Poll tally |
| 0:03–0:08 | 5 | C1 teach + demo: worktrees, stack, review | Talk + demo | Two worktrees, one stacked branch |
| 0:08–0:15 | 7 | C1 exercise: map tickets, freeze contract, start a run | Hands-on | `parallel-plan.md` + background run |
| 0:15–0:18 | 3 | C1 debrief: where parallelism breaks | Discussion | Named collision points |
| 0:18–0:23 | 5 | C2 teach + demo: 5 evals before/after + one rule | Talk + demo | Scorecard 2/5 → 5/5, rule 5 |
| 0:23–0:30 | 7 | C2 exercise: 5 evals, retro, pick a guardrail | Hands-on | `evals/<workflow>.md`, `retro.md` |
| 0:30–0:33 | 3 | C2 debrief: what the eval caught | Discussion | One repeat root cause |
| 0:33–0:37 | 4 | C3 teach + demo: skill + hook | Talk + demo | Skill fires, hook blocks |
| 0:37–0:43 | 6 | C3 exercise: skill + hook + PR | Hands-on | PR with skill, hook, proof |
| 0:43–0:46 | 3 | C3 debrief: what deserves enforcement | Discussion | One enforced rule |
| 0:46–0:50 | 4 | Capstone: 3 habits + 1 team change | Write + share | Commitment card |

Hands-on: 7 + 7 + 6 = **20 min**. Never cut below 18; cut talk instead.

## 0:00–0:03 · Framing — multipliers, not requirements

**Objective.** Name the three multipliers, get a baseline poll, and set the exit contract (one pick, one card at 0:46).
**Say (60 s).** "Three things separate a team that uses AI from a team that ships with it. First, more than one agent working at once without stepping on each other. Second, measurement, so you can tell whether a change made things better or just different. Third, leverage — writing the prompt once, as a skill or a hook, instead of retyping it every Tuesday. None of these is required to be productive. All three compound: today's plan is next month's 20 minutes saved, every ticket. We will spend 50 minutes building one small version of each, then you pick the one you will still be doing in 30 days."
**Show.** Slides 2–3: the three names, then the poll question. Flash overture slide 2 first only if the room needs the map; the arc is the same picture from Session 1.
**Do.** Poll by show of hands: "which of the three would save you the most time this month?" Tally on the board. Ask two people for one sentence of why.
**Debrief.** Read the tally back. "Most votes = the one most people will try — good default if you are torn. If you voted differently, that is your card at 0:46."
**If it goes wrong.** Silent room: take a one-word answer per table and tally those. Running late: skip the two whys, keep the tally.

## 0:03–0:18 · C1 — Orchestration and parallel delivery

**Objective.** By 0:18 each pair has a contract-first parallel plan for their three saved-filters tickets and one agent running in the background with a done-contract.
**Say (60 s).** "Parallelism is not typing faster. Two agents in one folder will fight over the same files; that failure is boring and expensive. A git worktree gives each agent its own checkout and branch on the same repo, one shared history. The second half is the contract: before any agent starts you write what crosses the boundary — the types, the routes, and the order the branches merge. If two tickets edit the same file they are not parallel tickets; they are one ticket with a queue. And a background run only works if 'done' is written down before you walk away."
**Teach beats.** Subagent = isolated context (it does not read your conversation); worktree = isolation on disk; stack = branch-on-branch, review each layer alone; spend = pick model/effort per ticket, and cap **concurrent runs**, not tokens.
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

**Do.** `exercises/s3-parallel-tickets.md` · 7 min · pairs (driver plans, navigator challenges the contract) · solo is fine. Output: `parallel-plan.md` + one background run started.
**Debrief.** "Where did your tickets collide?" Expect: same `src/store/memory.ts`, same `src/server.ts` wiring, same test file. Takeaway: one owner per shared file; one-way doors (data model, route shape) go first and go serial. If collision is unavoidable, merge the tickets — do not add a coordination meeting.
**If it goes wrong.** Worktree add fails: `git worktree list`, remove the stale path with `git worktree remove <path> --force`, commit the dirty tree first. If both terminals are in the same folder, stop the agents before they edit.

## 0:18–0:33 · C2 — Evals and the retro loop

**Objective.** By 0:33 each pair has 5 evals for one workflow with a before/after score, and one retro finding converted into a deterministic guardrail.
**Say (60 s).** "You cannot improve what you do not measure. A prompt change is an experiment: five cases, a scorecard before, a scorecard after, and a number instead of a feeling. Five cases beat zero cases; this is not a research project. Then the retro loop: read the session transcript like a code review, find the root cause, and push it down into something deterministic — a lint rule, a doc line, a hook. If the same correction shows up in review comments twice, it should not be a third comment; it should be a rule the tool enforces."
**Teach beats.** Eval types: unit (function output) · behavioral/scenario (given state + prompt, expected diff/answer) · rubric or LLM judge (3–5 criteria scored) · golden set (10+ real tickets with known-good diffs, pass rate over time). Metrics to pick one of: rework rate, comments per PR, escaped defects, time to merge.
**Show.**
```sh
git checkout -b demo/evals
# 1. five cases in evals/saved-filters.md (table from handouts/eval-template.md)
# 2. run prompt v1 on the 5 cases                    -> 2/5
# 3. add ADR 0001 + the HTTP surface + spec template  -> run again -> 5/5
$EDITOR scripts/check-rules.mjs                        # add rule 5 (no skipped tests), shaped like the other four
npm run check:rules                                   # -> 5 PASS lines, exit 0
# then append an it.skip(...) to tests/tasks.test.ts
npm run check:rules                                   # -> FAIL rule 5 + file:line, exit 1
```
Expected: scorecard flips 2/5 → 5/5 on exactly the cases the added context covers; rule 3 prints a percentage in the 10–12% band on `main`. Point at: the two scorecards side by side, then the FAIL line naming a file — that is a guardrail, not advice.
**Do.** `exercises/s3-write-evals.md` · 7 min · solo or pairs · output: `evals/<workflow>.md` with before/after scores + `retro.md` with root cause and guardrail.
**Debrief.** "Which eval caught something you would have shipped?" Expect: the scope case (who owns a filter), the stale-README case (agent proposes SQLite), the error-shape case. Takeaway: one eval that fails is worth five that pass; a retro with no guardrail is a meeting.
**If it goes wrong.** No transcript export: use the last 10 minutes of the current session, or `handouts/retro-prompt.md` over your own PR comments. Prompt v2 stalls at 4/5 — ship the failure, name the failing case, move on.

## 0:33–0:46 · C3 — The leverage layer (skills, hooks, MCP)

**Objective.** By 0:46 each pair has one skill (versioned prompt with a trigger) and one enforced guardrail, proven to fire, in a PR.
**Say (60 s).** "Every time you paste the same paragraph into the agent, you have found a candidate skill. A skill is a versioned prompt with a trigger: it lives in the repo, it is reviewed like code, and it gets better. A hook is different — it is not advice, it is enforcement. The agent can forget a skill; it cannot forget a hook without the tool refusing. MCP is how the agent reaches tools and data you already have, instead of you copying them in. The rule for all three: adopt, review, delete when it stops earning its keep. Do not build a framework."
**Teach beats.** Skill = `.claude/skills/<name>/SKILL.md`, frontmatter `name` + `description`, body = steps + output contract. Hook = deterministic gate at a lifecycle point. MCP = tools/data; permissions/allowlist = what may run unattended; "home repo" = where skills, review checklist, and `check-rules` live; review skills like code or they rot.
**Show.**
```sh
mkdir -p .claude/skills/taskflow-verify
$EDITOR .claude/skills/taskflow-verify/SKILL.md      # frontmatter + steps, ~30 lines
# ask the agent "verify the repo" -> skill fires, runs typecheck / check:rules / test
mkdir -p .githooks && $EDITOR .githooks/pre-commit   # 3 lines: node scripts/check-rules.mjs
chmod +x .githooks/pre-commit && git config core.hooksPath .githooks
echo '// TODO later' >> src/domain/task.ts && git add -A && git commit -m wip
# -> check:rules failed — commit blocked (exit 1); no commit created
git reset && git restore src/domain/task.ts
```
Expected: the agent reports the skill by name and runs the three gates; the commit is refused with a readable message. Point at: 30 lines of skill and 3 lines of hook — both reviewable in one sitting, both diffable in a PR.
**Do.** `exercises/s3-skill-and-hook.md` · 6 min · pairs · output: PR with the skill, the hook, and two proof lines in the PR body (skill fired, hook blocked).
**Debrief.** "What did you choose to enforce rather than document — and why?" Expect: things that are binary and repeated (`check:rules` before commit, no force-push, verify before PR); docs for judgment calls. Takeaway: enforce the mechanical, document the judgmental; a skill you do not review is a liability.
**If it goes wrong.** Claude hook schema differs by version: use the portable `.githooks/pre-commit` path in the exercise (it always works); canonical Claude example is marked in the exercise, never required. If hooks are silent: `git config --get core.hooksPath`, `chmod +x`, then retry.

## 0:46–0:50 · Capstone — 3 habits + 1 team change

**Objective.** Every person leaves with a written card: 3 habits with triggers, 1 team-level change, a first-retro date.
**Say (60 s).** "Three habits and one team change. Not twelve — a habit needs a trigger and a place, or it is a wish. Habits are yours: plan before code, one parallel run a week, an eval scorecard before any prompt change. The team change is the one that outlives you: `check-rules` in CI, a skills folder in the repo, a 30-minute retro every two weeks. Write the date of the first retro now; 'soon' is not a date."
**Show.** Fill the card in `30-day plan` below on screen in 30 s, one honest example.
**Do.** 3 min silent writing, then each table reads one line out loud (30 s). Card template in the 30-day plan section.
**Debrief.** "Which habit has a trigger you cannot miss?" Expect: per-ticket plan, pre-PR verify, post-merge retro. Takeaway: attach each habit to something that already happens.
**If it goes wrong.** Low energy: round-robin one habit per person instead of cards; still collect the team change and the retro date.

## Cut list if you are behind

This session has the most optional depth. Cut in this order and say what becomes homework:
1. **Behind after C1:** drop the stacked-branch part of the demo (keep worktree + map); C1 debrief to one question.
2. **Behind after C2:** cut the metrics list and the rule demo; C2 exercise = evals only, retro is homework with `handouts/retro-prompt.md`.
3. **Behind after C3:** C3 becomes demo-only; the skill + hook + PR exercise is homework.
4. **Never cut:** the 18+ min hands-on, one debrief per concept (one question), and the capstone card. Capstone may shrink to 2 min: card fields + retro date.
5. **Homework, not classroom:** MCP, stacked PRs beyond one layer, golden sets > 10 cases, metric dashboards.

## If the demo fails

- **Worktrees:** `git worktree list`, `git worktree remove <path> --force`, commit or stash the dirty tree. Fallback: two branches in one clone and narrate the isolation — do not run two agents in one folder.
- **Headless flag rejected:** drop to an interactive terminal; the `DONE WHEN` contract is the teachable part, not the flag.
- **Evals:** if v2 does not reach 5/5, keep it — name the failing case and the missing context. Never fake a score.
- **Hook silent:** version/schema mismatch → switch to `.githooks/pre-commit`; check `git config --get core.hooksPath` and `chmod +x`. If still silent, show the FAIL from `npm run check:rules` directly.
- **`check:rules` red on a clean `main`:** repo bug — report to the Lead, do not fix live; use the FAIL as the lesson.

## Homework

1. Finish the skill + hook PR and review it with `handouts/review-checklist.md`.
2. Turn your 5 evals into a 10-case golden set for the workflow you own; run it before the next prompt or model change.
3. Run the three tickets for real, parallel vs serial; record time-to-merge for both.
4. Stretch: connect one MCP server for a tool you actually use, read-only first; config is version-specific (see exercise C3).

## Exit ticket question

On the way out, one line: **which multiplier did you pick, what is its trigger, and on what date does the first retro happen?**

## Facilitator notes (answer keys)

- **C1 sketch:** plan table with columns `ticket | branch/worktree | owns | contract | order`. Healthy plan: T1 model + store (`src/domain/filter.ts` new, `src/store/memory.ts`) → T2 routes (`src/routes/filters.ts` new, `src/server.ts`, `src/routes/tasks.ts`) → T3 tests (`tests/filters.test.ts` new). Order T1 → T2 → T3; T3 may start from the frozen contract. Bad: two tickets list `src/store/memory.ts`; "we'll coordinate in Slack"; done-contract says "when it looks good".
- **C2 five-eval example** (saved filters, prompt change = add repo facts + spec template): 1 scope — asks per-user vs team before coding (FAIL v1 / PASS v2); 2 storage — says in-memory, resets on restart, cites ADR 0001 (FAIL / PASS); 3 routes — extends existing `GET /tasks` with a filter reference, invents no auth or v2 prefix (FAIL / PASS); 4 errors — uses `{error:{code,message}}` with 400/404 (PASS / PASS); 5 tests — acceptance is checkable by `npm test` or curl, zero adjectives (FAIL / PASS). Bad: cases describe the prompt ("is polite"), not the output.
- **C2 working guardrail** (sketch — reuse the helpers already in `check-rules.mjs`, add rule 5, then `npm run check:rules`):
  ```js
  const skipped = files.flatMap((f) => src(f).split('\n').map((l, i) => ({ f, i: i + 1, l })).filter(({ l }) => /\b(it|test|describe)\.skip\s*\(/.test(l)));
  report('rule 5 no skipped tests', skipped.length === 0, `${skipped.length} skipped`); // exit 1 on fail
  ```
  Bad guardrail: "remember not to skip tests" in `AGENTS.md`; a rule nobody runs.
- **C3 working hook** (portable, commit-blocking, 3 lines in `.githooks/pre-commit`, `chmod +x`, `git config core.hooksPath .githooks`):
  ```sh
  #!/bin/sh
  node scripts/check-rules.mjs || { echo "check:rules failed — commit blocked. Run npm run check:rules."; exit 1; }
  ```
  Canonical Claude Code hook (`.claude/settings.json`, matcher on Bash/PowerShell, runs the same script when the tool input contains `git commit`) — `example — verify against your installed version`; if it does not fire, the git hook is the deliverable.
- **C3 working skill:** frontmatter `name: taskflow-verify`, `description: Run the three repo gates before a commit or PR and report pass/fail.`, then numbered steps: `npm run typecheck`, `npm run check:rules`, `npm test`; stop on first failure with file:line; print `verify: PASS` or `verify: FAIL <gate>`. Bad: 200-line skill restating the README; a skill with no trigger sentence; a framework with its own config.

## 30-day plan

| When | Do | Done looks like |
|---|---|---|
| Day 1 | Adopt one multiplier from the poll | It is on the card with a trigger |
| Week 1 | Plan before code: contract + merge order for one real ticket | One `parallel-plan.md` merged with the PR |
| Week 2 | One background/parallel run with a `DONE WHEN` contract | A run log with `DONE:` and a review |
| Week 3 | Evals before the next prompt/model change | Scorecard before/after, 5 cases |
| Week 4 | First retro, 30 min, `handouts/retro-prompt.md`, last 10 transcripts | One guardrail shipped, one metric tracked |

```
HABIT 1 (per ticket):    .................................................  trigger: ......................
HABIT 2 (weekly):        .................................................  trigger: ......................
HABIT 3 (per change):    .................................................  trigger: ......................
TEAM CHANGE (one, 30 d): .................................................  owner: ........................
FIRST RETRO: date ............  timebox 30 min  input: last 10 session transcripts  metric: ................
```

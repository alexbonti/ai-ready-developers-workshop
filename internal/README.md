# AI-Ready Developers

A three-module, hands-on workshop for software developers: Module 1 is 50 minutes, Module 2 about
99, Module 3 about 64, and at least half of each is hands on the keyboard. By the end, a developer
can prompt an agent like a spec, turn repeated prompts into skills, keep the model inside its context
budget, take one feature round the loop with proof instead of claims, and run work that is bigger
than one session, in parallel, with a harness that learns.

It is not a tool tour. The reference tool is Claude Code, but every concept is portable: the repo
memory is `AGENTS.md`/`CLAUDE.md`, the harness is git and tests, the leverage layer is skills and
hooks.

## Who it is for

- Working software developers, mixed seniority, 10–25 people, in person with laptops.
- Prerequisite: one year of professional development experience, comfort with git branches and a
  terminal. No prior agent experience required.
- Everything runs against a synthetic TypeScript repo (`public/starter-repo/`) — no company code, no
  secrets, no production access.

## Design rules

1. **Three concepts, not thirty.** Anything else goes to the parking lot or the reading list.
2. **A hard stop.** Module 1 runs 50:00, Module 2 about 99:00 (eight short labs), Module 3 about 64:00
   (three labs). Every block is a short teach, a lab, then a debrief. Each session has a named cut list for
   when it slips.
3. **Learn → watch → do → say.** No concept is taught without attendees touching it.
4. **One repo, three passes.** Attendees meet the same messy `taskflow` repo in Module 1, take
   one feature round the whole loop on it in Module 2, and map and parallelize a feature on it in Module 3.
5. **Artifact per session.** People leave with something committed or written, not with notes.

The three rules on the wall, repeated every session: **you own the review; small diffs; verify,
don't trust.**

## Program at a glance

| Module | Theme | Concepts | Hands-on labs (in `public/workbooks/module-N.md`) |
|---|---|---|---|
| 1 | Claude Foundations | 1. A prompt is a spec · 2. Skills over prompts · 3. Context is a budget | 1.1 Prompt makeover: search · 1.2 Your first skill: spec first · 1.3 Make AGENTS.md short and accurate |
| 2 | AI Agent and Agent Harness (Advanced Core) | The loop on one feature: measure · grill · prototype · test-first · review · verify · lock it down · ship | 2.1 Write and test a probe · 2.2 Grill and have a glossary · 2.3 Make a prototype to decide · 2.4 Build one slice test-first · 2.5 Build your code reviewer · 2.6 Send Claude to verify it · 2.7 Lock it down with setting the guardrails and stop hooks · 2.8 Write the PR for your slice |
| 3 | SDLC Overlay (The Multipliers), optional | 1. Bigger: one feature across many sessions · 2. Parallel and unattended · 3. Every loop compounds | 3.1 Map and decide · 3.2 Spec, tickets, build · 3.3 Retro and encode |

Each module has three files: the **runbook** (`internal/runbooks/module-N.md`) is the facilitator's script
with every lab's answers; the **workbook** (`public/workbooks/module-N.md`) is the attendee's page of
hands-on labs, read on screen; and the **take-home sheet** (`internal/handouts/module-N.html`) is the one
printed page they keep: the takeaways, each with what to do in practice, and the homework. The decks are Claude Slides artifacts (Module 1: 27
slides, Module 2: 30, Module 3: 23); they are not stored in this repo.

Sessions are designed to run weekly. The gap is deliberate: each session's homework is applied to the
attendee's own repo before the next one.

## Module 1 — Claude Foundations · 50 min

**Outcome:** you can get a useful change out of an agent, stop re-prompting the same discipline, and
keep the model in its sharp zone while you work.

- **C1 · A prompt is a spec, not a wish** — goal, where to look, constraints, examples, verification;
  the *why*; plan before code; one change per turn.
- **C2 · Skills over prompts** — a retyped prompt becomes a `SKILL.md`; the description is the
  trigger; public collections (Matt Pocock's skills, Addy Osmani's agent-skills, Lauren Tan's pstack) compared, none is best;
  grow your kit one skill at a time.
- **C3 · Context is a budget, not a capacity** — sharp zone vs dumber and costlier; a 150–200k budget
  per piece of work; size the task to the session; subagents for wide reading; agent file and memory
  short and true (decisions, not state).

**Labs:** 1.1 Prompt makeover: search · 1.2 Your first skill: spec first · 1.3 Make AGENTS.md short and accurate.
**Artifact:** a spec that decides what the lazy prompt left open (`specs/search.md`), one skill
that loads on its own, and a pruned `AGENTS.md`, committed on a `module-1` branch so `main` keeps the
original for Modules 2 and 3.

The part 1 demo (slides 6–8) is two pre-recorded videos, played by the facilitator; laptops stay
closed until Lab 1.1.

## Module 2 — AI Agent and Agent Harness (Advanced Core) · about 99 min

The loop on one feature: measure, decide, build, verify, ship.

**Outcome:** you can take one feature all the way round the loop with Claude, keep every decision
yourself, and show proof instead of claims.

- **Measure, never read** — a `SessionStart` probe that reports what is true now and what it could
  not check; the `git log @{u}..HEAD` trap.
- **Decide before building** — `/grill-me` turns a vague brief into decisions, `/grill-with-docs`
  pins them in `GLOSSARY.md` and an ADR; a throwaway prototype settles what talk can't.
- **Build and verify** — one slice test-first (`/tdd`), a read-only reviewer subagent, and
  `/prove-it-works` in a worktree: a page of real output anyone can re-run.
- **Lock it down and ship** — deny/ask/allow lists and a Stop hook; the PR body written with `/pr`:
  what changed, why, and how it was checked.

**Labs:** 2.1 Write and test a probe · 2.2 Grill and have a glossary · 2.3 Make a prototype to decide · 2.4 Build one slice
test-first · 2.5 Build your code reviewer · 2.6 Send Claude to verify it · 2.7 Lock it down with setting the guardrails and stop hooks · 2.8 Write the PR for
your slice.
**Artifact:** a probe, a glossary entry and an ADR, a committed slice with a reviewer and a proof
report, a deny rule and a Stop hook, and the slice's PR body with one review comment.
**Skills used:** copied from `taskflow/skills-library/` (Matt Pocock's skills and pstack, MIT).

## Module 3 — SDLC Overlay (The Multipliers) · about 64 min

**Outcome:** you can plan work bigger than one session, run agents in parallel or overnight without
losing control, and make what you learn compound.

- **C1 · Bigger** — `/wayfinder` charts a map of decision tickets; one ticket per fresh session until
  nothing is left to decide; then `/to-spec` → `/to-tickets` → `/implement`.
- **C2 · Parallel and unattended** — a worktree per agent, you dispatch vs. an orchestrator
  (`/implement-spec`), collisions decided in the plan, AFK runs behind the Module 2 harness, and the
  morning review. Taught, not run in the room: the parallel run is week 3 of the 30-day plan.
- **C3 · Every loop compounds** — `/retro`, the five questions for where a fix lives, sharing the
  harness with the team; who to follow and what to read.

**Labs:** 3.1 Map and decide · 3.2 Spec, tickets, build · 3.3 Retro and encode (on the Lab 3.2 build
session). Pairs or solo; everyone works `briefs/brief-3.md`, with a prepared map in
`fixtures/csv-import/map/`.
**Artifact:** a finished map, a spec with build tickets and one reviewed commit (on a `module-3`
branch), one committed fix from a retro (on `main`, merged into `module-3`), and a 30-day plan.

**Known limit for home runs of `/implement-spec`** (measured 2026-12-10, Claude Code 2.1.341, in a
clone with a remote): its worktrees started from the remote's default branch, not the local branch
the spec was built on, and its background subagents ran `git -C <worktree> …` commands that no allow
rule matched, so they stalled (background agents can't stop to ask). This is why the parallel lab
left the room. Tell attendees for week 3: commit the work on `main` (or a branch the remote has)
before starting, and add the exact commands it needs to `allow`. Never allow `Bash(git -C:*)`
wholesale: `git -C <path> push` would slip past the `git push` deny rule.

## The through-line repo

`starter-repo/` is a small task/project HTTP API (`taskflow`, Node + TypeScript, in-memory, port
4310). It is deliberately imperfect in ways that mirror real repos: a timezone bug in the archive
path, duplicated validation, an untested endpoint, a bloated `AGENTS.md`, a stale `README`, and a
comment-ratio landmine. It ships three feature briefs and the Module 3 fallback map (`fixtures/csv-import/map/`).

It runs offline, has no runtime dependencies, and installs in under a minute:

```bash
git clone https://github.com/giatinhuynh/taskflow.git   # attendees; facilitators: cd public/starter-repo
cd taskflow
npm ci
npm test          # green
npm run check:rules
npm run dev       # http://localhost:4310
```

## Run it

Everything a facilitator needs outside the runbooks. Each runbook has its own timing table, cut
list and "If the demo fails" section; this is what they assume.

### Before the first session

| Item | When | Owner |
|---|---|---|
| Send the pre-work email (below) | 2 weeks before | facilitator |
| Licenses / seat count confirmed | 1 week before | organizer |
| Pairs decided (senior + junior, two laptops per pair) | 1 week before | facilitator |
| Every demo run once and timed, on the current Claude Code version | 1 week before | facilitator |
| Public repo rebuilt and checked (see "Publish the attendee repo") | 1 week before | facilitator |
| Take-home sheets printed (one per attendee per module) | 2 days before | organizer |
| Pre-work done: Claude Code signed in, `taskflow` tests green | 48 h before | attendee |
| Timer, clicker, spare laptop, power strips, backup hotspot | day of | organizer |

**To rehearse:** build the public repo into an empty folder with `internal/build-public-repo.sh` and
run the demos there, so the kit's `public/starter-repo/` stays untouched.

**Pre-work email (copy, edit, send):**

> **Before Module 1 (15 minutes, please do it the day before)**
>
> 1. Install Claude Code and sign in. Run `claude` in an empty folder and ask it anything; you just
>    need to see it answer.
> 2. Get the practice repo and check it runs:
>    `git clone https://github.com/giatinhuynh/taskflow.git && cd taskflow && npm ci && npm test`.
>    It should finish green (24 tests) in under a minute.
> 3. Check Claude Code offers Auto mode: `claude --permission-mode auto` starts without an error.
>    The workshop runs in it.
>
> If any step fails, reply to this email before the session. Don't debug it in the room.

If fewer than 80% did the pre-work, run the first 10 minutes as a setup clinic and take the time
from the cut list.

### Room and materials

- Tables for pairs, not rows: a pair must be able to turn a screen to the pair next to them.
- One shared screen visible from every seat; terminal font 18 pt or larger.
- The module's Claude Slides deck open on the presenting laptop, with a PDF export of it as the
  fallback. The decks are facilitator-only: answers and poll reveals are in the speaker notes.
- A visible countdown started at the session's length (50:00, 99:00, 64:00); never paused.
- Power strips (agent sessions drain laptops), Wi-Fi plus a phone hotspot.
- Print: the module's take-home sheet for each attendee, sticky notes for the parking lot. Never hand out a runbook.

### Roles

| Role | Owns |
|---|---|
| Lead facilitator | Talks, demos, keeps the clock, calls the cut list |
| Helper | Roams during labs and unblocks a laptop in under 60 seconds; signals T-10 / T-5 / T-1 |

With 10 to 12 people the lead can do both. With 25, add a second helper.

### In the room

- Follow the runbook. Every block is teach, then a lab, then a debrief; the debrief is where the idea
  lands, so cut lab scope before you cut the debrief. When you fall behind, use the runbook's cut
  list. In Module 1, never start Lab 1.3 after 0:36; in Module 2, never start Lab 2.8 after 1:29;
  if the room is behind, Lab 2.8 becomes the last step of homework item one.
- Pairs, not individuals: one drives, one navigates, swap halfway. Solo is fine in Modules 2 and 3.
- Show two or three pairs' results side by side; the comparison teaches more than "the answer".
- Parking lot: anything off-topic goes on a sticky note; answer the top three at the end or by
  email.
- When a live demo surprises you, keep it and show the recovery (smaller prompt, plan, fresh
  session). Don't re-run it hoping for a clean take; every demo has a committed fallback.

**When things go wrong:**

| Problem | Response |
|---|---|
| No license or seat | Pair them with someone who has one; they navigate. Never spend more than 2 minutes on licensing in the room. |
| Network or API outage | Switch to the committed fallbacks (the runbook's "If the demo fails"). Labs become "write the prompt, review this output". The repo works offline after `npm ci`. |
| An attendee breaks their repo | It's disposable: re-clone. Use it to open the permissions discussion. |
| Mixed skill levels | Senior + junior pairs; give the lab's hint before the answer. |
| Cost worries | A mid-tier model, short contexts, fresh sessions between labs; long sessions are billed again on every turn. Point to the org's spend policy. |
| Data or privacy question | The repo is synthetic. The rule: no company code, no secrets, no production data in prompts. Point to the org's policy; don't improvise one. |

### Assessment

**Before Module 1 and after Module 3 (2 minutes):** each attendee rates themselves 1 to 5 (1 = can't
do it, 3 = can with help, 5 = can teach it) on:

1. Write a prompt that reliably yields a reviewable change
2. Turn a repeated prompt into a skill that loads on its own
3. Keep a session inside its context budget (fresh sessions, handoffs, subagents)
4. Check repo state with commands instead of notes
5. Turn an ambiguous request into a spec and tickets
6. Verify a change works with output anyone can re-run (test red then green, a deliberate break)
7. Keep rules that matter in settings and hooks, and commits safe to undo
8. Plan work bigger than one session as a map of tickets
9. Run more than one agent, or an unattended run, without losing control

Target: mean **+1 point**, no item below 3.

**Two-week follow-up:**
1. Did you apply a session's artifact to a real repo? (yes / partly / no)
2. Which habit stuck? (prompt spec / skills / context budget / probe / grill and tickets / proof
   reports / guardrails / maps / parallel runs / retro)
3. What broke?
4. What would you cut or add?
5. Would you recommend the workshop to a teammate? (1 to 5)

Keep the raw answers: they are the input to the next cohort's cut lists.

### Between sessions

- Homework is on each take-home sheet, done on the attendee's own repo.
- Answer parking-lot questions in an async channel during the week, not in the next session.
- Offer one 30-minute office hour for anyone who got stuck.

### Publish the attendee repo

Attendees get one thing: the public repo **github.com/giatinhuynh/taskflow**. It is the starter
repo (`chore: initial commit`) plus `docs: add workbooks`, which adds `workbooks/` and a
`Read(workbooks/**)` deny rule so the agent doesn't read the lab steps (verified on Claude Code
2.1.337). Its **`solutions`** branch holds Module 2's answers, one commit per lab, built from
`public/solutions/`; point stuck pairs at it after a lab, never before (`git diff main solutions -- <path>`).
Never ship anything from `internal/`.

After changing the starter repo or a workbook:

1. `internal/build-public-repo.sh <empty-dir>` (it never pushes), then check the gates are green.
2. Force-push its `main` and `solutions` to the GitHub repo. Do it before a cohort clones, never
   during one; anyone who cloned earlier must re-clone.

### After the workshop

1. Send the repo link and the workbooks; run the two-week follow-up and share a one-page summary.
2. Before the next cohort, re-run each demo on the current model and Claude Code version and note
   the date and version in the runbook.
3. Update the cut lists from the feedback: cut what didn't land, not what was fun.

## What is in this kit

```
public/                    what attendees see: it becomes github.com/giatinhuynh/taskflow
  starter-repo/            the taskflow repo every lab runs in (the public repo's first commit)
  workbooks/               one per module: setup and the hands-on labs, no answers
  solutions/               Module 2 answers, one file per lab (the public repo's solutions branch)
internal/                  what attendees never see; never ship it
  README.md                the program, design rules, and how to run a cohort
  runbooks/                one per module: script, timings, demos, cut lists, every lab's answers
  starter-repo-contract.md the starter repo's planted faults, answer keys and acceptance checks
  handouts/                one take-home sheet per module, one A4 page: module-N.html, pdf/ to print, docx/ to edit
  workbooks/               the workbooks as pdf/ and docx/, for the facilitator (attendees read them on screen)
  lab-runs/                recorded runs of every lab: each step's prompt or command and its output
  make-print.sh            re-makes every pdf/ and docx/ after an edit
  build-public-repo.sh     builds the public repo from public/ (never pushes)
```

**Two audiences.** Attendees clone the public repo github.com/giatinhuynh/taskflow, which holds only
`public/`: the starter repo, `workbooks/` and the `solutions` branch. Everything in `internal/`, this
file included, holds the seeded faults and answer keys: never ship it to the room.

## Sources and attribution

The advanced concepts are informed by Matt Pocock's walkthrough
["Watch me ship a 21,000-line feature"](https://www.youtube.com/watch?v=jVBlkOF8sHk) and the
[accompanying write-up](https://www.aihero.dev/watch-me-ship-a-21-000-line-feature-with-mattpocock-skills~ez95n):
grilling with docs and domain language, the smart zone/dumb zone, spec → tickets, AFK implementation,
stacked diffs, reviewing the system, retro and ratcheting lint. The [skills repo](https://github.com/mattpocock/skills)
is MIT-licensed; the labs here are written from scratch for this workshop, not copied.

## Success metrics

- Pre/post confidence on the nine concepts, target **+1 point** on a 5-point scale.
- Every attendee leaves each session with the artifact committed or written.
- Two-week follow-up: **≥50%** report adopting one habit or one team-level change.
- Facilitator timing: each session lands within its length (50, 99 and 64 minutes) using the cut
  list, not by rushing the debriefs.

## Customize it

- **Another tool?** Keep the concepts; swap the config surface (`CLAUDE.md` for Cursor, `AGENTS.md`
  for Codex) and the skill/hook syntax.
- **Another language?** Replace `public/starter-repo/` with an equivalent small service; the seeded faults
  are listed in `internal/starter-repo-contract.md` and transfer directly.
- **Shorter?** Run Modules 1 and 2 only; Module 3 is explicitly optional.
- **Longer?** Add a fourth module that is a full capstone: one ambiguous brief, end to end, with
  each attendee driving their own repo.

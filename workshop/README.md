# AI-Ready Developers

A three-session, hands-on workshop for software developers. Each session is **50 minutes**, teaches
**exactly three concepts**, and spends at least **18 minutes with hands on the keyboard**. By the end,
a developer can prompt an agent like a spec, turn repeated prompts into skills, keep the model inside
its context budget, measure state instead of trusting notes, prove the work with tests that catch
real bugs, and plan work that is bigger than one session.

It is not a tool tour. The reference tool is Claude Code, but every concept is portable: the repo
memory is `AGENTS.md`/`CLAUDE.md`, the harness is git and tests, the leverage layer is skills and
hooks.

## Who it is for

- Working software developers, mixed seniority, 10–25 people, in person with laptops.
- Prerequisite: one year of professional development experience, comfort with git branches and a
  terminal. No prior agent experience required.
- Everything runs against a synthetic TypeScript repo (`starter-repo/`) — no company code, no
  secrets, no production access.

## Design rules

1. **Three concepts, not thirty.** Anything else goes to the parking lot or the reading list.
2. **50:00 hard stop.** Every concept is 5 minutes of teach/demo, 6–8 minutes of practice, 3 minutes
   of debrief. Each session has a named cut list for when it slips.
3. **Learn → watch → do → say.** No concept is taught without attendees touching it.
4. **One repo, three passes.** Attendees meet the same messy `taskflow` repo in Session 1, measure,
   spec and mutation-test it in Session 2, and map and parallelize a feature on it in Session 3.
5. **Artifact per session.** People leave with something committed or written, not with notes.

The three rules on the wall, repeated every session: **you own the review; small diffs; verify,
don't trust.**

## Program at a glance

| Session | Theme | Concepts | Take-home artifact |
|---|---|---|---|
| 1 | Claude Foundations | 1. A prompt is a spec · 2. Skills over prompts · 3. Context is a budget | `prompt-v2.md` + one `SKILL.md` + `AGENTS.md` ≤80 lines |
| 2 | The loop and measurement | 1. Measure, never read · 2. Grill the plan, pin the language · 3. Prove it | a session-start probe + spec and 3 tickets + one killed mutant |
| 3 | The Multipliers (optional, compounding) | 1. Work bigger than one session · 2. Parallel and unattended · 3. Memory that compounds | `map.md` + a parallel plan + a skill with a hook + 30-day card |

Sessions are designed to run weekly. The gap is deliberate: each session's homework is applied to the
attendee's own repo before the next one.

The decks are Claude Slides artifacts (Module 1: 24 slides, Module 2: 19, Module 3: 15). The HTML
decks in `slides/` reflect the previous flow and have not been rebuilt for this one.

## Session 1 — Claude Foundations (50 min)

**Outcome:** you can get a useful change out of an agent, stop re-prompting the same discipline, and
keep the model in its sharp zone while you work.

- **C1 · A prompt is a spec, not a wish** — goal, context, constraints, examples, definition of done;
  the *why*; plan before code; one change per turn.
- **C2 · Skills over prompts** — a retyped prompt becomes a `SKILL.md`; the description is the
  trigger; public collections (Matt Pocock's skills, Addy Osmani's agent-skills, Lauren Tan's pstack) compared, none is best;
  grow your kit one skill at a time.
- **C3 · Context is a budget, not a capacity** — sharp zone vs dumber and costlier; a 150–200k budget
  per piece of work; size the task to the session; subagents for wide reading; agent file and memory
  short and true (decisions, not state).

**Artifact:** a rewritten prompt, one skill that loads on its own, and a ≤80-line `AGENTS.md`.

## Session 2 — The loop and measurement (50 min)

**Outcome:** you can run every piece of work through the same seven steps — measure, grill, pin the
language, prototype, build test-first, prove it, commit with approval — and you never take state from
prose.

- **C1 · Measure, never read** — a `SessionStart` probe that reports what is true now and what it
  could not check; the `git log @{u}..HEAD` trap.
- **C2 · Grill the plan, pin the language** — one question at a time, glossary and ADRs, a spec and
  tickets that fit one session.
- **C3 · Prove it** — seams before tests, a feedback loop before debugging, mutation testing,
  guardrails in settings and hooks, commits that are safe to undo.

**Artifact:** a probe, a spec with three tickets, and a test that kills a surviving mutant.

## Session 3 — The Multipliers (50 min)

**Outcome:** you can plan work bigger than one session, run agents in parallel or overnight without
losing control, and make what you learn compound.

- **C1 · Work bigger than one session** — a map of decision tickets, the frontier, plan don't do,
  handoff, spec → tickets → implement.
- **C2 · Parallel and unattended** — worktrees, the rebase trap, side sessions vs subagents, a local
  process rig, overnight runs that never push.
- **C3 · Memory that compounds** — traps with Why and How to apply, a knowledge vault, skills plus
  hooks; who to follow and what to read.

**Artifact:** `map.md`, a parallel plan with one background run, a skill with a hook, and a 30-day
card.

## The through-line repo

`starter-repo/` is a small task/project HTTP API (`taskflow`, Node + TypeScript, in-memory, port
4310). It is deliberately imperfect in ways that mirror real repos: a timezone bug in the archive
path, duplicated validation, an untested endpoint, a bloated `AGENTS.md`, a stale `README`, and a
comment-ratio landmine. It ships three feature briefs and two patch fixtures used by the exercises.

It runs offline, has no runtime dependencies, and installs in under a minute:

```bash
git clone https://github.com/giatinhuynh/taskflow.git   # attendees; facilitators: cd starter-repo
cd taskflow
npm ci
npm test          # green
npm run check:rules
npm run dev       # http://localhost:4310
```

## Run it

1. **Two weeks before** — send pre-work (install Claude Code, clone the repo, run the tests, read the
   one-page primer, submit one prompt that failed). See `facilitator-guide.md`.
2. **One week before** — confirm licenses and laptops; decide pairs (senior + junior); print the
   handouts; run each demo once and time it.
3. **In the room** — open `slides/index.html` and present from the browser (`←`/`→` to move, `s` notes,
   `f` fullscreen, `p` to print or save a PDF). If the room insists on PowerPoint, the same decks are
   in `slides/export/pptx/` with speaker notes; the countdown chips there are static labels, so bring
   a timer. Follow the session run sheet, keep a visible countdown, use the cut list instead of
   running long, collect exit tickets.
4. **After** — send the artifact checklist and the follow-up survey at two weeks.

## What is in this kit

```
README.md                  this program
facilitator-guide.md       pre-work, room setup, timing recovery, assessment, risks
sessions/                  minute-by-minute run sheets (commands, expected output, cut lists)
exercises/                 one brief per concept: inputs, steps, output, hint, stretch, solution
handouts/                  printable cards and templates used in the room
slides/                    four HTML decks (overture + 3 sessions, 4 stops each) + PDF/PPTX exports
starter-repo/              the taskflow repo attendees work in
internal/                  FACILITATOR ONLY: seeded faults, answers, timing audit. Never ship it.
```

**Two audiences.** Attendees clone the public repo github.com/giatinhuynh/taskflow: the starter repo
plus `handouts/`, built by `internal/build-attendee-repo.sh`. Facilitators get the whole folder. `sessions/`, `exercises/`, `slides/` and `internal/` contain the seeded faults, answer keys
and solutions — do not ship them to the room.

## Sources and attribution

The advanced concepts are informed by Matt Pocock's walkthrough
["Watch me ship a 21,000-line feature"](https://www.youtube.com/watch?v=jVBlkOF8sHk) and the
[accompanying write-up](https://www.aihero.dev/watch-me-ship-a-21-000-line-feature-with-mattpocock-skills~ez95n):
grilling with docs and domain language, the smart zone/dumb zone, spec → tickets, AFK implementation,
stacked diffs, reviewing the system, retro and ratcheting lint. The [skills repo](https://github.com/mattpocock/skills)
is MIT-licensed; the exercises here are written from scratch for this workshop, not copied.

## Success metrics

- Pre/post confidence on the nine concepts, target **+1 point** on a 5-point scale.
- Every attendee leaves each session with the artifact committed or written.
- Two-week follow-up: **≥50%** report adopting one habit or one team-level change.
- Facilitator timing: each session lands within 50:00 using the cut list, not by rushing the debriefs.

## Customize it

- **Another tool?** Keep the concepts; swap the config surface (`CLAUDE.md` for Cursor, `AGENTS.md`
  for Codex) and the skill/hook syntax. `facilitator-guide.md` has the swap table.
- **Another language?** Replace `starter-repo/` with an equivalent small service; the seeded faults
  are listed in `internal/repo-spec.md` and transfer directly.
- **Shorter?** Run Sessions 1 and 2 only; Session 3 is explicitly optional.
- **Longer?** Add a fourth session that is a full capstone: one ambiguous brief, end to end, with
  each attendee driving their own repo.

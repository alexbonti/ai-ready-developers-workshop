# AI-Ready Developers

A three-session, hands-on workshop for software developers. Each session is **50 minutes**, teaches
**exactly three concepts**, and spends at least **18 minutes with hands on the keyboard**. By the end,
a developer can prompt an agent like a spec, give it durable project memory, keep the work revertable,
run it through a real delivery pipeline, verify it, and measure whether any of it is helping.

It is not a tool tour. The reference tool is Claude Code, but every concept is portable: the repo
memory is `AGENTS.md`/`CLAUDE.md`, the harness is git and tests, the leverage layer is skills, hooks
and evals.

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
4. **One repo, one feature, three passes.** Attendees meet the same messy `taskflow` repo in Session
   1, spec it in Session 2, and parallelize and measure it in Session 3.
5. **Artifact per session.** People leave with something committed or written, not with notes.

The three rules on the wall, repeated every session: **you own the review; small diffs; verify,
don't trust.**

## Program at a glance

| Session | Theme | Concepts | Take-home artifact |
|---|---|---|---|
| 1 | Foundations: from autocomplete to agentic | 1. Prompting that survives a real repo · 2. The repo is the agent's memory · 3. Git as the safety net | `AGENTS.md` ≤80 lines + 3 reviewable commits |
| 2 | Advanced core: working with agents at depth | 1. Context engineering · 2. Domain language → spec → tickets · 3. Verification and trust | 1-page spec + 3 tickets + red-team review notes |
| 3 | Differentiators (optional, compounding) | 1. Orchestration and parallel delivery · 2. Evals and the retro loop · 3. The leverage layer | 1 skill + 1 hook + 5 evals + 30-day plan |

Sessions are designed to run weekly. The gap is deliberate: each session's homework is applied to the
attendee's own repo before the next one.

## Session 1 — Foundations (50 min)

**Outcome:** you can get a useful, reviewable change out of an agent without losing control of the
repo.

- **C1 · Prompting as specification** — goal, context, constraints, examples, definition of done; the
  *why* over the *what*; plan before code; one change per turn.
- **C2 · The repo is the agent's memory** — `AGENTS.md` vs `CLAUDE.md`, what belongs, `/init`, memory
  hygiene, permissions. The repo ships a bloated file to prune.
- **C3 · Git as the safety net** — small diffs, one logical change per commit, PR bodies that say how
  it was verified, stacked diffs, two-way vs one-way doors.

**Artifact:** a ≤80-line `AGENTS.md` and a multi-hundred-line agent dump split into three reviewable
commits.

## Session 2 — Advanced core (50 min)

**Outcome:** you can take an ambiguous request from conversation to shipped, verified code without
the agent inventing the product.

- **C1 · Context engineering** — the window as a budget; smart zone/dumb zone; compaction after the
  conversation becomes a document; a fresh subagent per problem; retrieval over stuffing.
- **C2 · Domain language → spec → tickets** — grilling, `GLOSSARY.md`, ADRs, a one-page spec, tickets
  that fit one context window, decision-space reduction, two-way vs one-way doors.
- **C3 · Verification and trust** — tests as the harness, automated vs human review, reviewing the
  system instead of every line, prompt injection, secrets and permissions, when to slow down.

**Artifact:** a one-page spec, three tickets with acceptance criteria and blockers, and three review
comments from red-teaming a planted PR.

## Session 3 — Differentiators (50 min)

**Outcome:** you can run more than one agent without creating merge hell, and turn your own review
comments into guardrails that make the next feature cheaper.

- **C1 · Orchestration and parallel delivery** — subagents, git worktrees, parallel tickets, stacked
  PRs and merge order, background/AFK runs with a done-contract, model and effort selection.
- **C2 · Evals and the retro loop** — behavioral evals, golden sets, rubrics, retro over session
  transcripts, review comments → ratcheted lint rules, metrics that matter.
- **C3 · The leverage layer** — versioned skills and commands, hooks for deterministic enforcement,
  MCP for tools and data, a team "home repo", reviewing skills like code.

**Artifact:** one skill, one guardrail hook, five evals, and a written 30-day plan.

## The through-line repo

`starter-repo/` is a small task/project HTTP API (`taskflow`, Node + TypeScript, in-memory, port
4310). It is deliberately imperfect in ways that mirror real repos: a timezone bug in the archive
path, duplicated validation, an untested endpoint, a bloated `AGENTS.md`, a stale `README`, and a
comment-ratio landmine. It ships three feature briefs and two patch fixtures used by the exercises.

It runs offline, has no runtime dependencies, and installs in under a minute:

```bash
cd starter-repo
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
4. **After** — send the artifact checklist, the follow-up survey at two weeks, and the retro prompt.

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

**Two bundles.** Attendees get `starter-repo/` and `handouts/` only. Facilitators get the whole
folder. `sessions/`, `exercises/`, `slides/` and `internal/` contain the seeded faults, answer keys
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

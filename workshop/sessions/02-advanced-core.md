# Session 2 — The loop and measurement

**50 min · 3 concepts · in-person, hands-on · reference tool: Claude Code**

Run sheet for the facilitator. Deck: the Module 2 Claude Slides deck (19 slides; the HTML deck in `slides/session-2.html` reflects the previous flow). Exercises: `exercises/s2-write-probe.md`, `exercises/s2-grill-to-tickets.md`, `exercises/s2-kill-a-mutant.md`, plus `exercises/s2-split-the-dump.md` as the optional fourth. Repo facts come only from the repo contract (facilitator-only).

The arc: every piece of work goes through the same seven steps — **measure, grill, pin the language, prototype, build test-first, prove it, commit with approval.** Claude does the typing; you keep the decisions. Today teaches the three steps people skip: measuring before trusting, deciding before building, and proving after building.

## By the end you can…

1. **Measure, never read** — run a session-start probe that reports dirty files, branches, stashes and services, and says what it could not check.
2. **Grill the plan and pin the language** — resolve decisions one question at a time, record terms in a glossary and decisions in ADRs, and cut tickets that fit one session.
3. **Prove it** — agree seams before tests, build a feedback loop before debugging, and show a test catches a deliberate mutation. Keep the rules that matter in settings and hooks.

## Before the room

| Item | Detail |
|---|---|
| Repo state | `taskflow` on `main`, clean, 24 tests green. |
| Printouts | `handouts/spec-template.md`, `handouts/review-checklist.md`, `handouts/pr-template.md`, `handouts/concept-cards.md` (cards 2.1–2.3); exit cards. |
| Rehearse | Write a probe once and wire it to `SessionStart` on the demo laptop. Run the `isOverdue` `<` → `<=` mutation once and confirm 24/24 stays green, so you can show a surviving mutant live. |

## Timing at a glance

| Time | Min | Segment | Mode | Output |
|---|---|---|---|---|
| 0:00–0:04 | 4 | Recap: one win, one fail · the loop at a glance | group | Two failures on the board |
| 0:04–0:16 | 12 | **C1 Measure, never read** | teach 2 · poll 1 · pair 7 · debrief 2 | probe script + output |
| 0:16–0:29 | 13 | **C2 Grill the plan, pin the language** | teach 2 · trio 8 · debrief 3 | spec skeleton + 3 tickets |
| 0:29–0:45 | 16 | **C3 Prove it** | teach 6 · pair 7 · debrief 3 | one killed mutant |
| 0:45–0:50 | 5 | Guardrails and commits · wrap · exit ticket | group | Filled exit cards |

Hands-on: 22 minutes.

## Recap — 0:00–0:04 (4 min)

**Say.** "One win, one fail from the homework: a spec prompt, a skill, your context %. Then the map for today: seven steps, every time. Claude looks things up, types and proposes; you decide, approve and push. Step one comes first deliberately: you measure before you plan."

**Do.** Pairs share for 2 minutes; take two fails to the board. Show the loop slide.

## C1 — Measure, never read — 0:04–0:16 (12 min)

**Objective.** Pairs write a probe that reports the real state of the repo, including what it could not check, and wire it to session start.

**Say.** "If a command can answer it, never take it from prose: not a handoff, a memory file or a ticket comment. Each claim was true when written; then the world moved. In one audit of forty notes, thirty of a hundred and twenty checkable claims were already false. And the obvious one-liner is often wrong too: `git log @{u}..HEAD` only sees the checked-out branch."

**Show.** The three-numbers slide, then the probe slide. Run the poll "Is this branch pushed?" (45 s; answers in the speaker notes). Then show your rehearsed hook:

```bash
cat .claude/settings.json      # hooks.SessionStart → bash scripts/probe.sh (your demo copy)
```

Hook schema: `hooks` → `SessionStart` → a group with an inner `hooks` array of `{"type":"command","command":...}`; plain stdout with exit 0 is added to Claude's context (verified against the Claude Code hooks docs, December 2026; check on your installed version).

**Do.** `exercises/s2-write-probe.md`, 7 min, pairs. Attendee clones have `origin` but `wip/probe-demo` is on no remote, and the probe does not fetch, so a good probe flags the branch and says "could not check: remote may be stale".

**Debrief.** "What did your first version say about push state?" Expected: "0 unpushed", which is wrong. **Takeaway:** silence must never look like green.

**If it goes wrong.** Hooks unfamiliar or blocked: run the script by hand at the start of the session; the habit matters more than the wiring.

## C2 — Grill the plan, pin the language — 0:16–0:29 (13 min)

**Objective.** Trios grill an ambiguous brief to a spec and three tickets, fixing the vocabulary on the way.

**Say.** "Most bad output is an unresolved decision the model made for you. `briefs/brief-2.md` is saved filters: per user or team? stored where? applied how? Grill one question at a time; Claude looks facts up itself and asks you only for decisions. New terms go in a glossary so 'filter' means one thing; real decisions become ADRs. Then cut tickets small enough that each fits one session."

**Show.** The grill-and-pin slide. Open `GLOSSARY.md` and show the ambiguous term; open one ADR.

**Do.** `exercises/s2-grill-to-tickets.md`, 8 min, trios (product owner, griller, scribe). Output: spec skeleton and three tickets. They keep them for Session 3.

**Debrief.** "Which decision would the agent have made differently from you?" **Takeaway:** decide before you build; the words are part of the decision.

## C3 — Prove it — 0:29–0:45 (16 min)

**Objective.** Attendees see a green suite fail to catch a deliberate bug, then write the test that does.

**Say.** "Three habits. Seams before tests: agree where you test, then one vertical slice per red-green cycle, and ban implementation-coupled, tautological and horizontally sliced tests. Debugging: no theory until one command goes red on this bug — a failing test, curl, a snapshot diff, a headless script, bisect. And proving: when Claude says 'tested', break the code on purpose and see which test goes red. A green 919-test suite once hid two tests that survived their mutants."

**Show.** Slides: seams, debugging ladder, mutation. Then live, on a `/tmp` copy:

```bash
sed -i 's/< now.getTime()/<= now.getTime()/' src/domain/date.ts
npm test                     # still 24 passed: the mutant survives
git restore src/
```

**Do.** `exercises/s2-kill-a-mutant.md`, 7 min, pairs, swap at 3:30.

**Debrief.** "How many of your mutants survived?" Expected: all of them, on the first try. Point at the archive sweep: an untested endpoint and the timezone bug sit right behind the overdue boundary. **Takeaway:** "tested" means a mutant went red.

**If it goes wrong.** Model slow: pairs write the test by hand; the mutation and the run need no model.

## Guardrails and wrap — 0:45–0:50 (5 min)

**Say.** "Step seven: commit with approval. Rules that matter live in settings and hooks, not prose: `git push` set to ask, commit only after you say yes, atomic and conventional, fetch before amend, comments only for the subtle stuff. And each commit should be safe to undo on its own. Homework: a probe on a real repo, one mutated suite, and bring a feature too big for one session."

**Show.** Guardrails slide, then "Each commit should be safe to undo". Point at the `deny` list in `.claude/settings.json` (`git push`, `rm -rf`, reading `.env`).

**Do.** Exit ticket: "What's one automatic rule you'll add to your repo this week, and what mistake does it make impossible?"

## Cut list if you are behind

| Behind by | Drop | Keep |
|---|---|---|
| ~2 min | The pushed-branch poll; say the answer | the probe exercise |
| ~3 min | Seams and debugging-ladder slides become one minute of talk | the mutation demo and exercise |
| ~5 min | Guardrails slide; the commit slide goes to homework | the exit ticket |

`exercises/s2-split-the-dump.md` is optional: run it only if the room is ahead, or set it as homework.

Never cut: the live surviving mutant, and the "could not check" line in the probe debrief.

## If the demo fails

- **C1:** show a captured probe output from rehearsal; every probe command is local.
- **C2:** run the grill on paper; one trio member plays the agent.
- **C3:** the mutation demo needs only npm and the local tests.

## Homework

1. Add a `SessionStart` probe to one real repo, including what it cannot check (20 min).
2. Mutate one function in a real test suite; bring the number of survivors (20 min).
3. Bring a feature too big for one session, plus today's spec and tickets. Session 3 maps it.

## Exit ticket question

"What's one automatic rule you'll add to your repo this week, and what mistake does it make impossible?"

## Facilitator notes

**Mutation answer key.** Every mutation listed in `exercises/s2-kill-a-mutant.md` survives the 24-test suite on `main`; details are in the repo contract under *Mutation survivors*.

**Still available, no longer on the clock.** `fixtures/review-me.patch` (red-team review) and `fixtures/injected-note.md` (prompt injection) are unchanged and make good stretch material or a fourth-session topic.

**Do not leak.** The repo contract is facilitator-only: it contains the seeded faults and the answer keys. Attendees see `starter-repo/` only.

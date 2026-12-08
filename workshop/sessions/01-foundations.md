# Session 1 — Claude Foundations

**50 min · 3 concepts · in-person, hands-on · room for 10–25 developers · reference tool: Claude Code**

Run sheet for the facilitator. Deck: the Module 1 Claude Slides deck (24 slides; the HTML deck in `slides/session-1.html` reflects the previous flow). Exercises: `exercises/s1-prompt-makeover.md`, `exercises/s1-first-skill.md`, `exercises/s1-agents-md.md`. Repo facts come only from the repo contract (facilitator-only). Never hand the internal folder to attendees.

The arc: **prompt engineering → building skills → managing context.** A good prompt is a spec; a spec you write every day becomes a skill; and all of it works better in a session that still has headroom.

## By the end you can…

1. **Spec a request** — goal, context, constraints, examples and a definition of done; a plan before code; one change per turn.
2. **Turn a retyped prompt into a skill** — write a `SKILL.md` whose description makes it load from an ordinary sentence, and explain why no public collection is "the best".
3. **Treat context as a budget** — say where the sharp zone ends, size a task to one session, keep `AGENTS.md` and memory short and true, and send wide reading to subagents.

## Before the room

| Item | Detail |
|---|---|
| Pre-work (attendees) | Node ≥22, npm, git, Claude Code installed and signed in; repo cloned; `npm ci` run once; `npm test` green. Prerequisite knowledge is on deck slide 2: Claude basics (Projects, Artifacts, Skills, Connectors) and how an LLM works (tokens, context window, no memory between chats). |
| Repo state | `taskflow` on `main`, `git status --porcelain` empty. |
| Printouts | `handouts/prompt-template.md`, `handouts/skill-template.md`, `handouts/concept-cards.md` (cards 1.1–1.3), `handouts/ai-ready-checklist.md`; one card per attendee for the exit ticket. |
| Board | Pre-work "failed prompts" board. If empty, pairs use the examples inside `exercises/s1-prompt-makeover.md`. |
| Rehearse | C1 vague-vs-spec end to end once; save both `git diff --stat` outputs as the offline fallback. For C2, have one working skill in `.claude/skills/` on the demo laptop and test that it loads from a fresh session. For C3, open a long session beforehand so you can show a real context % number. |

## Timing at a glance

| Time | Min | Segment | Mode | Output |
|---|---|---|---|---|
| 0:00–0:04 | 4 | Open: what you should already know, rules, poll | group | Shared baseline, repo running |
| 0:04–0:17 | 13 | **C1 A prompt is a spec** | teach 2 · demo 2 · pair 6 · debrief 3 | `prompt-v2.md`, two diff stat lines |
| 0:17–0:32 | 15 | **C2 Skills over prompts** | teach 4 · pair 8 · debrief 3 | one `SKILL.md` that loads on its own |
| 0:32–0:46 | 14 | **C3 Context is a budget** | teach 5 · pair 6 · debrief 3 | `AGENTS.md` ≤80 lines, three gotchas |
| 0:46–0:50 | 4 | Wrap: takeaways, homework, exit ticket | group | Filled exit cards |

Hands-on: 20 minutes.

## Open — 0:00–0:04 (4 min)

**Objective.** Check the prerequisites, set the room norms, measure current AI usage, get `taskflow` green on every laptop.

**Say.** "Slide two is what we assume you already know: the basic Claude features, and that an LLM predicts tokens from what is in its window and remembers nothing between chats. If any of that is new, grab me at the break. Three rules for the next 50 minutes: hands on the wheel, scratch repo only, and the 90-second rule. Today has three parts: how you ask, how you stop asking the same thing twice, and how you keep the model sharp while you work."

**Show.** Slide 2 (what you should already know), then the rules, then the poll.

```bash
npm test                 # 4 test files, 24 tests, 0 failing
npm run check            # typecheck + check:rules + test, all green
```

**Do.** Usage poll, hands up; keep the counts for the wrap. Everyone runs `npm test` (60 s).

**If it goes wrong.** Someone's setup is broken: pair them, do not reinstall in the room.

## C1 — A prompt is a spec, not a wish — 0:04–0:17 (13 min)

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

---

## C2 — Skills over prompts — 0:17–0:32 (15 min)

**Objective.** Pairs turn one retyped prompt into a skill and prove it loads from a normal sentence.

**Say.** "Treat Claude as an engineering partner, not autocomplete. Most of what makes that work is a few habits written down once: ask before building, test before code, reproduce before guessing. A skill is a short file Claude loads by itself when the task matches its description. The description decides when it loads, so write it in the words you actually type. There are big public collections — Matt Pocock's skills, Addy Osmani's agent-skills, Lauren Tan's pstack — and none of them is the best one. They fit different ways of working. Nobody installs a stack and becomes an expert: you add one skill when a pain repeats, use it for a week, edit it when it misfires, and delete what you do not use, because every installed skill's description sits in your context."

**Show.** Slides "What a skill looks like", "Skills worth stealing", "Three popular stacks", "Grow your kit". Then, live:

```bash
ls .claude/skills/              # your rehearsed demo skill
cat .claude/skills/*/SKILL.md   # point at the description line
```

Start a fresh Claude Code session and type an ordinary request that should trigger it ("let's plan the saved filters feature"). Point at Claude announcing the skill. Then show a bad description ("A planning skill") and ask the room why it would not fire.

**Do.** `exercises/s1-first-skill.md`, 8 min, pairs, swap driver at 4:00. Output: the `SKILL.md` and the sentence that made it load.

**Debrief.** "What did you change in the description before it loaded?" Expected: almost every pair rewrites it once, from what the skill *is* to *when* to use it. **Takeaway:** the description is the trigger; the body is the technique; a skill that changes nothing gets deleted.

**If it goes wrong.** Skill never loads: restart Claude Code (a new skills folder needs a restart), check the file is at `.claude/skills/<name>/SKILL.md`, check the front matter has `name` and `description`. Model unavailable: pairs write the skill and swap with another pair, who predicts from the description alone which requests would load it.

---

## C3 — Context is a budget, not a capacity — 0:32–0:46 (14 min)

**Objective.** Attendees can say where the sharp zone ends and what to do about it, then prune `AGENTS.md`, the file that costs context every session.

**Say.** "Claude's window is large, but the model is sharpest in the first part of it. As a session fills up it gets dumber — it loses earlier decisions and reasons less well — and more expensive, because every turn re-sends the whole context. My budget is about 150–200k tokens per piece of work; then I start fresh. Size the task to the session: grill first so the build does not wander, split big work into tickets that each fit one session, and when it still does not fit, hand off with a short doc. Keep the window clean by sending wide searches and heavy reading to subagents, so only conclusions come back. And the things loaded every session — the agent file, memory, skill descriptions — must be short and true. Memory records decisions, not state."

**Show.** Slides "Context is a budget" (the zone bar), "Size the task to the session", then the agent-file slides. Show the context % in a long Claude Code session. Then the agent file:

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

**Do.** `exercises/s1-agents-md.md`, 6 min, pairs. Output: `AGENTS.md` at ≤80 lines, three gotchas, and the `wc -l` number on the board. Then run the "In or out?" poll (45 s).

**Debrief.** "Which gotcha would have cost you a full session?" Expected: the store resets on restart (ADR 0001); due dates are local calendar days (ADR 0002); `npm run check` runs three gates. **Takeaway:** everything loaded every session is a cost; keep it short, true, and about decisions.

**If it goes wrong.** No long session to show a real context %: use the zone bar on the slide and the numbers in the speaker notes. Pairs making the file longer: stop the room and read the 80-line limit aloud.

## Wrap — 0:46–0:50 (4 min)

**Objective.** Leave every attendee with five takeaways, small homework, and a named first step.

**Say.** "A prompt is a spec, not a wish. A prompt you keep retyping is a skill waiting to be written. Context is a budget: finish inside 150–200k or hand off. Agent file and memory: short, true, decisions not state. Wide searches go to subagents. Pick one for Monday, not five."

**Do.** Exit ticket: "Which takeaway will you fix first, and what is the smallest first step?" Collect at the door.

## Cut list if you are behind

| Behind by | Drop | Keep |
|---|---|---|
| ~2 min | C1: run only the spec prompt live; show the vague run from the printout | C1 exercise and debrief |
| ~3 min | C2: skip the "Three popular stacks" slide; one line on it in the debrief | the first-skill exercise |
| ~5 min | C3: the "In or out?" poll and the memory slide | the zone bar and the AGENTS.md prune |

Never cut: the spec prompt in C1, testing the skill from a fresh session in C2, and the exit ticket.

## If the demo fails

- **C1 (model slow or unavailable):** show the two pre-captured `git diff --stat` printouts and ask which came from the spec prompt.
- **C2:** pairs write skills on paper and swap; the other pair predicts which requests would load each one.
- **C3:** every command is local; the zone bar and the agent-file demo need no model.

## Homework

1. One real ticket, one spec prompt, using `handouts/prompt-template.md`; bring the `git diff --stat` line (15 min).
2. Write one skill for something you retype, with `handouts/skill-template.md`; bring the `SKILL.md` and whether it loaded on its own (20 min).
3. Watch your context % on one real task; note where you started a fresh session and why (passive).

Session 2 opens with a pair share on what happened.

## Exit ticket question

"Which takeaway will you fix first, and what is the smallest first step?" Plus, optionally, "one question you still have."

## Facilitator notes

**What to watch for.** Pairs skipping the plan in C1; skills that are a paragraph of advice in C2; `AGENTS.md` getting longer in C3. Name the behaviour out loud; do not take the keyboard.

**On the public skill collections.** Present them neutrally. `mattpocock/skills`: small composable engineering skills you can install as a plugin or copy in and edit. `addyosmani/agent-skills`: lifecycle skills from define to ship, with a slash command per stage. Lauren Tan's `pstack`: the skills she uses daily at Cursor, driven by a `poteto-mode` router that picks a playbook, calls other skills and verifies the work; the official package is a Cursor plugin, and community ports (for example `pstack-claude`) bring it to Claude Code. The point is the choice, not the brand: pick by task and working style, install little, read what you install, and do not run two full stacks side by side.

**Exercise answers — prompt makeover.** See `exercises/s1-prompt-makeover.md`.

**Exercise answers — first skill.** See `exercises/s1-first-skill.md` for the fallback prompts and a model answer.

**Exercise answers — AGENTS.md.** Roughly 60–75 lines with a commands table, a five-line architecture map, conventions, three gotchas (in-memory reset, calendar-day dates, three gates in `check`), and never-do rules; delete `npm run lint`, delete "never edit tests", delete anything true in every repo.

**Moved.** The commit-splitting concept ("Git as the safety net") moved to Session 2, alongside guardrails and "commit with approval": `exercises/s2-split-the-dump.md`.

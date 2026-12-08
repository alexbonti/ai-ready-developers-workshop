# Session 1 — Claude Foundations (run sheet)

**50 min · 3 parts · pairs · Claude Code**

This is your script for the session. Attendees never see it.

- **Deck:** the Module 1 Claude Slides deck. (The HTML deck in `slides/session-1.html` is the old flow.)
- **Attendee labs:** `handouts/START-HERE.md`, then one file per lab:
  `lab-1.1-prompt-makeover.md`, `lab-1.2-first-skill.md`, `lab-1.3-prune-agents-md.md`.
- **Answers:** under each lab below. Repo facts come from the repo contract (facilitator-only).

**The story of the session:** first, write a good prompt. Then stop retyping it: save it as a skill.
Then keep Claude sharp while it works: manage the context.

## Before the room

| What | Detail |
|---|---|
| Attendee setup | They clone `giatinhuynh/taskflow`, run `npm ci` and `npm test` (24 pass), and `mkdir -p ../notes`. All of this is in `START-HERE.md`. |
| Your laptop | Clean `taskflow`, Claude Code signed in, and one working skill in `.claude/skills/` for the demo. Open one long session beforehand so you can show a real context %. |
| Print | `START-HERE.md`, the three lab files, `concept-cards.md` (cards 1.1–1.3), one exit card each. |

## Timing

| Time | Min | Part | What happens |
|---|---|---|---|
| 0:00–0:04 | 4 | Open | What they should know, rules, setup slide, poll |
| 0:04–0:19 | 15 | 1. A prompt is a spec | Teach 2 · live demo 2 · **Lab 1.1** 8 · debrief 3 |
| 0:19–0:33 | 14 | 2. Skills over prompts | Teach 3 · **Lab 1.2** 8 · debrief 3 |
| 0:33–0:46 | 13 | 3. Context is a budget | Teach 4 · **Lab 1.3** 6 · debrief 3 |
| 0:46–0:50 | 4 | Wrap | Takeaways, homework, exit ticket |

Hands-on: 22 minutes.

## Open (0:00–0:04)

**Say:** "Slide 2 is what we assume you know: the basic Claude features, and that an LLM only sees
what's in its window and remembers nothing between chats. Today has three parts: how to ask, how to
stop asking the same thing twice, and how to keep Claude sharp while it works."

**Show:** the setup slide. Everyone runs `npm test` and should see 24 pass. Anyone red sits next to a
working laptop; don't fix installs on the clock.

## Part 1 — A prompt is a spec (0:04–0:19)

**Say:** "A lazy prompt still gets working code from today's Claude. What it costs you is the choices
Claude makes for you without asking. Let's count them."

**Live demo (2 min):** on your screen, run `Add search to the tasks endpoint.`, then
`List every decision you made that my request did not specify. One line each.` Read three lines out
loud and ask the room: agree, disagree, or didn't know it was a choice?

**Lab 1.1 (8 min):** `handouts/lab-1.1-prompt-makeover.md`. Call "4 minutes, swap" halfway.

**Debrief (3 min):** "How many choices did your lazy prompt make? How many did you disagree with?"
Takeaway: *a good prompt makes the decisions, so Claude doesn't have to.*

### Lab 1.1 answers

We measured this on 2026-12-08 with Claude Code 2.1.337 (eight lazy runs, two good ones).

- **The code worked every time.** The lazy runs passed all checks and added tests. That's why the lab
  counts choices, not bugs.
- **Each lazy run made 15 to 20 choices.** Two runs of the search prompt made almost the same ones.
  The point isn't that Claude is random; it's that it decided for you.
- **Choices pairs usually mark ✗ or ?:** archived tasks show up in results; an empty search returns
  everything; only the title is searched; no limit on results; a shared type gained a field without
  the decision record `AGENTS.md` asks for.
- **Other choices you'll see:** the parameter is `q` on `GET /tasks`; matching ignores upper and
  lower case; `q` works together with the `projectId` and `status` filters; results keep their order.
- **Five of six lazy runs also edited `README.md`,** which nobody asked for.
- **A good second prompt** names the parameter, the fields searched, what an empty search does,
  whether archived tasks count, the files to touch, and how to check it (`npm run check` passes with a
  test per rule). Its choice list should show only small ✓ items.
- **"Add sorting…" (finished-early task):** Claude finds `briefs/brief-1.md` on its own and follows it.
  That's the bridge to part 3: the repo is context too.
- **Don't use "add filters" as the demo.** Claude finds `briefs/brief-2.md` and often stops at a design
  without writing code.

**Watch for:** pairs who skip marking the list (marking *is* the lab), and pairs who run the second
prompt in the same session (it copies its first answer).

**If Claude mentions problems in the repo** (the README says SQLite, `AGENTS.md` lists `npm run lint`,
or the `isOverdue` date logic): say "good catch, write it down" and move on. Never confirm the date
logic; Session 2's mutation lab sits right next to it.

## Part 2 — Skills over prompts (0:19–0:33)

**Say:** "If you type the same instruction three times, save it once. A skill is a short file Claude
loads by itself when your request matches its description. There are big public collections from Matt
Pocock, Addy Osmani and Lauren Tan. None is the best. Add one skill when a pain repeats, and delete
what you don't use."

**Show (1 min):** on your laptop, `cat .claude/skills/*/SKILL.md` and point at the `description` line.
Restart `claude`, type a normal request, and show Claude announcing the skill.

**Lab 1.2 (8 min):** `handouts/lab-1.2-first-skill.md`.

**Debrief (3 min):** "What did you change in the description before it loaded?" Most pairs rewrite
it once, from *what it is* to *when to use it*. Takeaway: *the description is the trigger.*

### Lab 1.2 answers

- **A good skill** (the template in the lab is already a good one):

  ```markdown
  ---
  name: plan-first
  description: Use when I ask to add, build or change a feature. Interview me before any code.
  ---
  1. Ask one question at a time.
  2. Look facts up yourself; ask me only for decisions.
  3. Stop when nothing is left to decide, and show me a short plan.
  4. Do not edit files until I say go.
  ```

- **It didn't load?** First check the path is `.claude/skills/<name>/SKILL.md` and that `claude` was
  restarted (a new skills folder needs a restart). Then try `/<name>` to prove the file works. If it
  does, the description is the problem.
- **Watch for:** skills that are a paragraph of advice ("write clean code"). Ask: "What will Claude
  do differently because of this line?" Also pairs who name the skill in their test sentence; that
  proves nothing about the description.
- **Claude can't read `handouts/`** (the repo blocks it), so pairs must copy the template by hand.

## Part 3 — Context is a budget (0:33–0:46)

**Say:** "Claude is sharpest early in a session. As the session fills up, it forgets earlier
decisions and costs more, because every turn re-sends everything. My budget is about 150 to 200k
tokens per piece of work, then a fresh start or a handoff. Big searches go to subagents. And the files
loaded every session, like `AGENTS.md` and memory, have to be short and accurate."

**Show:** the budget bar slide; the context % in your long session; then `/memory` to show where
memory files live (`~/.claude/projects/<project>/memory/`, with `MEMORY.md` as the index).

**Lab 1.3 (6 min):** `handouts/lab-1.3-prune-agents-md.md`. Then the "In or out?" poll (45 s).

**Debrief (3 min):** "Which trap would have cost you a whole session?" Takeaway: *every line in
AGENTS.md costs context, every session, so keep it short and accurate.*

### Lab 1.3 answers

- **Commands that fail:** `npm run lint` and `npm run tests` don't exist. The file also says "Never
  edit tests", which blocks normal work here: tests change with the feature.
- **A good result is 60 to 75 lines:**
  - Commands: `dev`, `start`, `test`, `test:watch`, `typecheck`, `check:rules`, `check`.
  - Folder map in five lines: `src/server.ts` → `src/http` → `src/routes` → `src/domain` → `src/store`.
  - Team rules: strict TypeScript; no `as` casts outside `src/shared/`; no bare `TODO`; comments under 15%.
  - Traps: the store empties on restart (ADR 0001); due dates are local calendar days (ADR 0002);
    `npm run check` runs all three checks.
  - Hard limits: never commit `node_modules/`; never skip `check:rules`.
- **What bad looks like:** a 95-line file that still lists `npm run lint`, plus generic advice and
  traps nobody checked.
- **Poll answers ("In or out?"):** 1 out (generic), 2 out (the command doesn't exist), 3 in (a real
  trap with a source), 4 out (it tells people to paste secrets).

## Wrap (0:46–0:50)

**Say:** "Five takeaways: a prompt is a spec; a prompt you retype is a skill; context is a budget;
AGENTS.md and memory are short and accurate; big searches go to subagents. Pick one for Monday."

**Exit ticket:** "Which takeaway will you fix first, and what's the smallest first step?"

**Homework:**
1. One real ticket, one good prompt (15 min).
2. Write one skill for something you retype; note whether it loaded on its own (20 min).
3. Watch your context % on one real task; note when you started fresh and why.

## If you're running late

| Behind by | Cut | Keep |
|---|---|---|
| 2 min | The live demo in part 1; describe it instead | Lab 1.1 |
| 3 min | The "three stacks" slide; one sentence instead | Lab 1.2 |
| 5 min | The "In or out?" poll and the memory slide | The budget bar and Lab 1.3 |

Never cut a lab's test step, or the exit ticket.

## If the demo fails

- **Claude is slow or down:** pairs write their prompt and skill on paper and swap with another pair,
  who predicts what Claude would do.
- **Everything in Lab 1.3 is local,** so it works offline after `npm ci`.

## Moved

Commit splitting ("Split the dump") is now in Session 2.

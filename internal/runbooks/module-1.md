# Session 1 — Claude Foundations (runbook)

**50 min · 3 parts · pairs · Claude Code**

This is your script for the session. Attendees never see it.

- **Deck:** the Module 1 Claude Slides deck.
- **Attendee labs:** `workbooks/module-1.md`, one page: setup, then labs 1.1–1.3.
- **Answers:** under each lab below. Repo facts come from the repo contract (facilitator-only).

**The story of the session:** first, write a good prompt. Then stop retyping it: save it as a skill.
Then keep Claude sharp while it works: manage the context.

## Before the room

| What | Detail |
|---|---|
| Attendee setup | They clone `giatinhuynh/taskflow` and run `npm ci` and `npm test` (24 pass), on `main`. All of this is at the top of `module-1.md`. There is no lab branch: nothing in Module 1 gets committed. |
| Your laptop | Clean `taskflow`, Claude Code signed in, and one working skill in `.claude/skills/` for the demo. Open one long session beforehand so `/context` shows a real context %. |
| Print | The take-home sheet, `handouts/module-1.html`, one per attendee (one A4 page, single-sided; print from a browser at 100%, no headers or footers). Plus 3–4 spare printed workbooks; everyone else reads the workbook on screen. |

## Timing

| Time | Min | Part | What happens |
|---|---|---|---|
| 0:00–0:04 | 4 | Open | What they should know, rules, setup slide, poll |
| 0:04–0:19 | 15 | 1. A prompt is a spec | Live demo and teach 4 (slides 6–9) · **Lab 1.1** 8 (slide 10) · debrief and poll 3 (slide 11) |
| 0:19–0:33 | 14 | 2. Skills over prompts | Teach 2 (slides 12–14) · **Lab 1.2** 8 (slide 15) · skill sets 2 (slides 16–18) · debrief 2 |
| 0:33–0:46 | 13 | 3. Context is a budget | Teach 3 (slides 19–22) · **Lab 1.3** 6 (slide 23) · memory and poll 2 (slides 24–25) · debrief 2 |
| 0:46–0:50 | 4 | Wrap | Takeaways, homework, exit ticket |

Hands-on: 22 minutes.

## Open (0:00–0:04)

**Say:** "Slide 2 is what we assume you know: the basic Claude features, and that an LLM only sees
what's in its window and remembers nothing between chats. Today has three parts: how to ask, how to
stop asking the same thing twice, and how to keep Claude sharp while it works."

**Show:** the setup slide (slide 4). It shows only the clone, so say: "Run the whole Set up once
block in the workbook: the clone, `npm ci` and `npm test`." Everyone should see 24 pass. Anyone red sits next to a
working laptop; don't fix installs on the clock. Say it once: "All three labs are in
`workbooks/module-1.md`, top to bottom, and nothing in the labs gets committed. `git restore . && git
clean -fd` undoes a lab, and after Lab 1.2 it deletes your skill too."

## Part 1 — A prompt is a spec (0:04–0:19)

**Say:** "A lazy prompt still gets working code from today's Claude. What it costs you is the choices
Claude makes for you without asking. Let's count them."

**Live demo (slide 6, try-wish, and slide 7, try-spec; about 1.5 min each):** on a clean `taskflow`,
run `Add sorting to the tasks endpoint.`, then `List every decision you made that my request did not
specify.` Read
three lines out loud and ask the room: agree, disagree, or didn't know it was a choice? Undo
(`git restore . && git clean -fd`), start a new session and paste the spec:

```text
GOAL:    Let users see their tasks in a useful order.
WHERE:   GET /tasks in src/routes/tasks.ts
RULES:   Add sort=dueDate or sort=title, ascending.
         Tasks with no due date go last.
         Any other sort value returns 400.
         No new packages. Don't touch README.md.
EXAMPLE: ?sort=dueDate lists the earliest due task first
VERIFICATION:
         npm run check passes, with a test per rule.

Show me your plan before you change anything.
```

Read the plan, say "Go ahead", and ask the same question. Undo before Lab 1.1. Then slide 8 (the two
runs side by side, numbers below) and slide 9 (the five questions) lead straight into Lab 1.1 on
slide 10.

### Demo numbers (slide 8)

Measured 2026-12-10 on Claude Code 2.1.341: three runs of each prompt, each on a fresh clone (before
the briefs shipped as plain files; their re-measure is in the repo contract, "Briefs"). After
each run: "List every decision you made that my request did not specify."

| Run | Choices listed | The biggest choice | Files touched | README |
|---|---|---|---|---|
| Lazy 1 | 25 | Invented the API: `sort=<field>&order=asc\|desc` over 5 fields (`createdAt`, `updatedAt`, `dueDate`, `priority`, `title`) | 4: route, `src/domain/task.ts`, tests, `fixtures/sample-requests.http` | Not changed |
| Lazy 2 | 27 | Invented the API: `sort=-field` for descending, over 6 fields including `status` | the same 4 | Not changed |
| Lazy 3 | 26 | Invented the API: `sort=-field`, 5 fields; listed the parameter syntax as the choice "clients will depend on" | the same 4 | Not changed |
| Spec 1 | 28 | Title sort also ignores accents and uses the server's locale (not raised before) | 4: the same | Not changed |
| Spec 2 | 25 | A repeated `sort` silently uses the first value (not raised) | 4: the same | Not changed |
| Spec 3 | 25 | A repeated `sort=title&sort=bogus` returns 200, which "arguably breaks" the 400 rule | 3: route, tests, `fixtures/sample-requests.http` | Not changed |

`npm run check` passed in every run (28 to 31 tests).

**What to say on slide 8:** the counts are the same on both sides, because the question asks for
*every* decision. The difference is which decisions. The lazy prompt let Claude design the public
API (parameter syntax, direction, which fields), which clients will depend on. The spec run built
your API, and its leftovers are edge cases you can settle in review: a repeated parameter, accents,
error wording. Both kinds of run touched `fixtures/sample-requests.http` because `AGENTS.md` asks for
it ("Document the endpoint in `fixtures/sample-requests.http`"), so that's good behaviour, not
drift. README stayed untouched in all six runs, so don't claim "README too".

**Lab 1.1 (8 min, slide 10):** `workbooks/module-1.md`, Lab 1.1. Call "4 minutes, swap" halfway.
Done when is a plan with no ✗, and the pair has seen both counts (choices in the lazy run, choices left
in the plan).

**Debrief and poll (3 min, slide 11):** "How many choices did your lazy prompt make? How many did you disagree with?"
Takeaway: *a good prompt makes the decisions, so Claude doesn't have to.*

### Lab 1.1 answers

Measured 2026-12-10 on Claude Code 2.1.341 (two lazy search runs, two rewritten-prompt runs).

- **The code works.** Both lazy runs added tests and `npm run check` passes (27 to 28 tests). That's
  why the lab counts choices, not bugs.
- **Each lazy run lists 27 or 28 choices.** The ones it makes every time:
  - search goes on `GET /tasks` (no `/tasks/search`), with the parameter named `q`;
  - title only, substring anywhere in the title, case-insensitive with plain lowercasing (no accent
    folding: `cafe` doesn't find "café"), several words matched as one phrase;
  - `q` is trimmed; no maximum length; no ranking, results keep the store order; no pagination;
  - `q` combines with `projectId` and `status` (all must match);
  - archived tasks still show up in results;
  - the matching goes into the store: `TaskFilter` in `src/store/memory.ts` gains a field, and the
    route is tidied to use it (an unasked refactor);
  - an example is added to `fixtures/sample-requests.http`; no README, no ADR.
- **It varies on the empty query:** one run ignored an empty `q` and returned everything, the other
  returned 400. Two pairs comparing notes will see different answers to the same lazy prompt.
- **Choices pairs usually mark ✗ or ?:** archived tasks in results, the empty-query behaviour, the
  change to the store's public `TaskFilter`, and no pagination.
- **The rewritten prompt stops at a plan,** with nothing changed. Asked what the plan still decides,
  it lists about 20 small things (the 400 message wording, which error wins when `q` and `status` are
  both bad, a repeated `q`). Those are ✓ for most pairs, which is the Done when.
- **The sorting example in the five-questions table is the demo's,** on purpose: pairs write their
  own rules for search.

**Watch for:** pairs who skip marking the list (marking *is* the lab), pairs who run the second
prompt in the same session (it copies its first answer), and pairs who let the second prompt build
(the lab stops at the plan; `Esc` and undo).

**If Claude mentions problems in the repo** (the README says SQLite, `AGENTS.md` lists `npm run lint`,
or the `isOverdue` date logic): say "good catch, write it down" and move on. Never confirm the date
logic; Session 2's proof-page demo sits right next to it.

## Part 2 — Skills over prompts (0:19–0:33)

**Say (slides 12–13, discipline and skills over prompts):** "If you type the same instruction three
times, save it once. A skill is a short file Claude loads by itself when your request matches its
description."

**Show (slide 14, skill anatomy, 1 min):** optionally `cat` your demo skill's SKILL.md and point at the
`description` line. Don't run it live: they see a skill load on their own screens in Lab 1.2, next.

**Lab 1.2 (8 min, slide 15):** `workbooks/module-1.md`, Lab 1.2. It comes straight after the anatomy
slide, while the `description` line is fresh.

**Say (slides 16–18, skill sets, 2 min):** "There are big public collections from Matt Pocock, Addy
Osmani and Lauren Tan. None is the best. Add one skill when a pain repeats, and delete what you don't
use."

**Debrief (2 min):** straight after Lab 1.2: "Hands up if your skill loaded on its own, first time."
After slide 18, pairs: "What's the first skill you'd add to your own setup on Monday?"
Takeaway: *the description is the trigger.*

### Lab 1.2 answers

Measured 2026-12-10 on Claude Code 2.1.341.

- **The template in the lab loads.** With `description: Use when asked to add or change a feature.
  Turns a short request into a spec and asks before building.`, a new session given "Add pagination
  to the search results." loaded `spec-first` by itself, read the code, wrote a GOAL / WHERE / RULES /
  EXAMPLE / VERIFICATION spec with its open choices as recommendations, and asked before building.
  Nothing was edited.
- **"The search results" don't exist** (Lab 1.1 was undone). Claude says so first, then specs
  pagination on `GET /tasks`. That's fine, and a nice example of the skill doing its job: it looked the
  fact up instead of asking.
- **The trap: `description: spec skill` looks like it works.** The skill did **not** load, but Claude
  listed `.claude/`, read `SKILL.md` as an ordinary file and followed it anyway, so the spec looks the
  same. Tell pairs to look for the skill-load line in the transcript (Claude Code shows the skill
  being used), not just a spec-shaped answer. In a repo where Claude doesn't go looking, nothing would
  happen.
- **It didn't load?** First check the path is `.claude/skills/<name>/SKILL.md` and that `claude` was
  restarted (a new skills folder needs a restart). Then try `/<name>` to prove the file works. If it
  does, the description is the problem.
- **Watch for:** pairs who name the skill in their test sentence (that proves nothing about the
  description), and pairs who say yes to the build. Nobody builds pagination.
- **Claude can't read `workbooks/`** (the repo blocks it), so pairs copy the template by hand.
- **The undo deletes the skill.** Pairs who want to keep it copy it outside the repo first.

## Part 3 — Context is a budget (0:33–0:46)

**Say:** "Claude is sharpest early in a session. As the session fills up, it forgets earlier
decisions and costs more, because every turn re-sends everything. My budget is about 150 to 200k
tokens per piece of work, then a fresh start or a handoff. Big searches go to subagents. And the files
loaded every session, like `AGENTS.md` and memory, have to be short and accurate."

**Show (slides 19–22):** the context bridge and the budget bar; `/context` in your long session for a
real %; "size the task"; then the agent-file slide (22).

**Lab 1.3 (6 min, slide 23):** `workbooks/module-1.md`, Lab 1.3, straight after the agent-file slide.
Straight after: "Where did you disagree with Claude?" Take two answers.

**Show (slides 24–25, 2 min):** the memory slide, with `/memory` to show where memory files live
(`~/.claude/projects/<project>/memory/`, with `MEMORY.md` as the index); then the "In or out?" poll
(45 s).

**Debrief (2 min, after the poll on slide 25):** pairs: "What's one thing you'll cut from your own agent
file this week?" Takeaway: *every line in AGENTS.md costs context, every session, so keep it short and
accurate.*

### Lab 1.3 answers

`npm run check` exists: `package.json` defines it as `npm run typecheck && npm run check:rules &&
npm test`. Measured 2026-12-10 on Claude Code 2.1.341, two runs of the cleanup prompt:

- **What the starter file gets wrong:** `npm run lint` and `npm run tests` don't exist; generic advice
  ("keep commits small"); status notes and TODOs; a folder tour the code already shows.
- **Claude's cut is good:** 114 lines down to 43 and 50. Commands are exactly `dev`, `test`,
  `typecheck`, `check:rules` and `check`, with "there is no lint script". The guardrails from
  `scripts/check-rules.mjs`, and real traps with their file (`POST /tasks/:id/archive` defined twice
  with the first route winning, the `project_id` alias in `POST /tasks`, the store singleton needing
  `store.reset()`, NodeNext `.js` imports).
- **What's left for step 3 to argue about** (it isn't perfect, but nothing it keeps is false):
  - "Never edit a test to make a change pass": kept in both runs. A fair rule or a blocker? (The old
    file said "Never edit tests", which blocks normal work.)
  - "A public type change needs an ADR in `docs/adr/`": kept in both. Is anyone enforcing it?
  - One run kept a status note ("`README.md` is wrong about SQLite and `npm run tests`"), which the
    prompt says to cut.
  - "Add every new endpoint to `fixtures/sample-requests.http`": a real convention or a wish?
- **Step 4:** both fresh sessions ran `npm run check` (typecheck, rules, 24 tests) and said there's no
  lint script. If a pair's Claude runs `npm run lint` or `npm run tests`, a wrong line survived.
- **Careful: the cleanup writes down the `isOverdue` date bug.** Both runs added a trap saying
  `isOverdue` in `src/domain/date.ts` compares against UTC midnight and that ADR 0002 says otherwise.
  Don't confirm or discuss it: "good catch, park it". Module 2's proof-page demo sits next to it.
- **Poll answers ("In or out?"):** 1 out (generic), 2 out (the command doesn't exist), 3 in (a real
  trap with a source), 4 out (it tells people to paste secrets).

## Wrap (0:46–0:50)

**Say:** "Four takeaways: a prompt is a spec, not a wish; the gain comes from putting good prompt
habits into skills and settings; context is a budget, so finish inside 150–200k or hand off; the agent
file and memory are short, true, decisions not state. Pick one for Monday, not all four, and tell your
neighbour."

**Exit ticket:** "Which takeaway will you fix first, and what's the smallest first step?"

**Homework:**
1. Spec one real ticket with the five-part spec and ask for a plan first, then ask the slide 6
   question, "What did you decide that I didn't specify?" Bring the prompt and Claude's answer
   (15 min).
2. Turn a prompt you've typed three or more times into a skill. Bring the SKILL.md and whether the
   transcript shows it loading on its own: the skill-load line, not a spec-shaped answer (20 min).
3. Be mindful of your context: on one long task, check `/context` as you go and hand off before
   150k. Note where you stopped and why (answers getting worse, a compaction warning, or reaching
   150k). Module 2 opens with a pair share on this.

## If you're running late

| Behind by | Cut | Keep |
|---|---|---|
| 2 min | The live demo in part 1; describe it instead | Lab 1.1 |
| 3 min | The skill-sets slides (16–18); one sentence instead | Lab 1.2 |
| 5 min | The memory slide and the "In or out?" poll (24–25) | The budget bar and Lab 1.3 |

Never cut a lab's test step, or the exit ticket.

## If the demo fails

- **Claude is slow or down:** pairs write their prompt and skill on paper and swap with another pair,
  who predicts what Claude would do.
- **Everything in Lab 1.3 is local,** so it works offline after `npm ci`.

## Moved

Commit splitting ("Split the dump") is now in Session 2.

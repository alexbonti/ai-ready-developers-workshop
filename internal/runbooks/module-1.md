# Module 1 — Claude Foundations · runbook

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
| Attendee setup | They clone `giatinhuynh/taskflow` and run `npm ci` and `npm test` (24 pass), then `git switch -c module-1`. All of this is at the top of `module-1.md`. They commit after each lab (the spec, the skill, `AGENTS.md`) and `git switch main` at the end, so `main` keeps the original `AGENTS.md` that Modules 2 and 3 rely on. |
| Your laptop | The two demo videos for slides 6 and 7, saved locally (`demo-1-lazy.mp4`, `demo-2-spec.mp4`; see "Recording the demo" below). Clean `taskflow`, Claude Code signed in, and one working skill in `.claude/skills/` for slide 14. Open one long session beforehand so `/context` shows a real context %. |
| Permission mode | Every module runs in Auto mode: `claude --permission-mode auto`, or **Auto** in the extension's mode menu (verified on 2.1.341). Deny rules still block and ask rules still stop for a yes. It's set up at the end of the workbook's setup. Anyone without Auto uses the default mode and says yes when Claude asks. |
| Print | The take-home sheet, `internal/handouts/pdf/module-1.pdf`, one per attendee (one A4 page, single-sided). The only print item; everyone reads the workbook on screen. |

## Timing

| Time | Min | Part | What happens |
|---|---|---|---|
| 0:00–0:04 | 4 | Open | What they should know, rules, setup slide, poll |
| 0:04–0:19 | 15 | 1. A prompt is a spec | Demo videos and teach 4 (slides 6–9) · **Lab 1.1** 8 (slide 10) · debrief and poll 3 (slide 11) |
| 0:19–0:33 | 14 | 2. Skills over prompts | Teach 2 (slides 12–14) · **Lab 1.2** 8 (slide 15) · skill sets 2 (slides 16–18) · debrief 2 |
| 0:33–0:46 | 13 | 3. Context is a budget | Teach 3 (slides 19–22) · **Lab 1.3** 6 (slide 23) · memory and poll 2 (slides 24–25) · debrief 2 |
| 0:46–0:50 | 4 | Wrap | Takeaways, homework |

Hands-on: 22 minutes.

## Open (0:00–0:04)

**Say:** "Slide 2 is what we assume you know: the basic Claude features, and that an LLM only sees
what's in its window and remembers nothing between chats. Today has three parts: how to ask, how to
stop asking the same thing twice, and how to keep Claude sharp while it works."

**Show:** the setup slide (slide 4). It shows only the clone, so say: "Run the whole Set up once
block in the workbook: the clone, `npm ci` and `npm test`." Everyone should see 24 pass. Anyone red sits next to a
working laptop; don't fix installs on the clock. Say it once: "All three labs are in
`workbooks/module-1.md`, top to bottom. You work on a `module-1` branch and commit after each lab;
at the end you switch back to `main`. Commit before you switch branches: uncommitted changes come
with you."

## Part 1 — A prompt is a spec (0:04–0:19)

**Say:** "A lazy prompt still gets working code from today's Claude. What it costs you is the choices
Claude makes for you without asking. Let's count them."

**Demo (slides 6–8, about 4 min): two pre-recorded videos.** The room watches; laptops stay closed
until Lab 1.1. Nobody types along.

- **Video 1 (slide 6):** `Add sorting to the tasks endpoint.` Claude builds it (the wait is cut),
  then is asked: `List the 5 most important decisions you made that I didn't ask for. One short
  line each.` Pause on the list. For each line ask the room: agree, disagree, or didn't know it was a
  choice?
- **Video 2 (slide 7):** a new session, the same request as a spec, and the same question after the
  build:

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
```

  Talk through the prompt while it builds: every line answers a decision from video 1's list.
- **Slide 8:** the two top-5 lists side by side (below), under "Both work but only one is the API
  that you designed and owned". Then slide 9 (the five parts) leads into Lab 1.1 on slide 10.

### Recording the demo

Record each video on a fresh clone of the public repo, in a new Claude Code session each run. Cut the
build waits. Undo after each run with `git restore . && git clean -fd`. Sorting is the demo on
purpose: search is theirs in Lab 1.1. Don't demo "add filters": Claude finds `briefs/brief-2.md`
and stops at a design.

### The two lists (slide 8)

Recorded 2026-12-10 on Claude Code 2.1.341 (Opus 5.5), fresh clone, one session per video. Both runs
built working code with tests, and `npm run check` passed.

**Lazy prompt, top 5** (it built `sort=<field>` with a `-` prefix, 6 new tests, 93 s):

1. One `sort` parameter with a `-` prefix for descending, instead of separate `sortBy` and `order`.
2. Sortable fields: `createdAt`, `updatedAt`, `dueDate`, `priority` and `title`, but not `status`.
3. Tasks without a due date always come last, whichever direction you sort.
4. `priority` sorts by rank (low < normal < high), and `title` ignores upper and lower case.
5. An unknown sort field returns a 400 error instead of being ignored.

**Spec prompt, top 5:**

1. The sorting logic went into `src/domain/task.ts`, not the route or the store.
2. `sort` is case-sensitive, and an empty `?sort=` returns 400.
3. Titles are compared with `localeCompare`, so case doesn't decide the order.
4. Ties, including all tasks with no due date, keep the store's order (no secondary sort).
5. An example request in `fixtures/sample-requests.http`, because `AGENTS.md` asks for one.

(It built the spec exactly, with a test per rule, in 69 s.)

**What to say on slide 8:** both work. The lazy list is your public API: the parameter syntax, the
fields, the direction, what a bad value does. Claude designed it, and on our dry runs it designed it
differently each time (`sort=-field` twice, `sort=<field>&order=asc|desc` once). The spec list is
edge cases you'd settle in a normal review. Both runs touched `fixtures/sample-requests.http`
because `AGENTS.md` asks for it, so that's good behaviour, not drift. README stayed untouched, so
don't claim "README too". Update slide 8 if you re-record: it should show the lines from your video.

**Lab 1.1 (8 min, slide 10):** `workbooks/module-1.md`, Lab 1.1. Pairs run the lazy search prompt
(it tells Claude not to write code, and to list the 5 most important decisions it would make), write
a spec with the five parts that decides all 5, swap so the partner reads it as Claude, then fix the
gaps. At 5:00: "If you haven't swapped yet, swap now." Done when the partner can't find a decision
Claude would still make. Step 4: they save it as `specs/search.md` and commit it on `module-1`.
Nobody builds: the spec is read by the partner, not run, and the spec file is the only commit. The
only fallback is for a Claude that writes code anyway: `Esc`, `git restore . && git clean -fd`, then
the prompt again in `claude --permission-mode plan`. Lab 1.2 turns the habit into a skill.

**Debrief (at 8:00) and poll (3 min, slide 11):** "Which decision on Claude's list would you least
want it to make for you?" Take two or three answers, then the poll. Option B now reads "Add search to
GET /tasks by title. Write tests for it." and the captions are neutral, so expect the room to split
between B and C; that split is the discussion.
Takeaway: *a good prompt makes the decisions, so Claude doesn't have to.*

### Lab 1.1 answers

Measured 2026-12-10 on Claude Code 2.1.341: the workbook's lazy prompt, twice, each on a fresh clone
(headless, with read-only tools). Neither run changed a file. Both listed the same 5 decisions:

1. Search goes on the existing `GET /tasks` as `?q=` (no `/tasks/search`), combined with
   `projectId` and `status`.
2. Case-insensitive substring match on the title only (not other fields).
3. `q` is trimmed; an empty or blank `q` means no filter; a `q` longer than 120 characters (the title
   limit) returns 400.
4. Archived tasks stay in the results, as `listTasks` already does.
5. Results keep the store's order: no ranking, no pagination. One run also put the matching in the
   store, with a new `TaskFilter` field (an unasked change to the store's interface).

Both ended by asking which to change, or to say go. Expect wording to vary between pairs; the
decisions are stable.

- **Decisions pairs most often want back:** archived tasks in results, the 400 on a long `q`, and the
  store change. Good specs decide each one in a rule (for example "archived tasks are excluded").
- **Gaps partners usually find in a first spec:** accents (`cafe` vs "café"), several words (one
  phrase or every word), a repeated `q`, and the 400 message. Each is a rule to add.
- **Vague rules decide nothing:** "handle edge cases sensibly" or "search should be fast". Ask "what
  would Claude do differently because of this line?"
- **What a careful partner still finds in a good spec** (measured by asking Claude what the Lab 1.1
  video's spec leaves open): archived tasks when there's no `q`, how the 120-character limit is
  counted, Unicode forms of accented letters, extra spaces inside `q`, and which error wins when
  `status` and `q` are both bad. All small: that's the spec doing its job.
- **The sorting example in the five-parts table is the demo's,** on purpose: pairs write their own
  rules for search.

**Watch for:** pairs polishing wording instead of deciding things; pairs who let Claude build (`Esc`
and undo); pairs who skip the swap (the partner's read *is* the check).

**If Claude mentions problems in the repo** (the README says SQLite, `AGENTS.md` lists `npm run lint`,
or the `isOverdue` date logic): say "good catch, write it down" and move on. Never confirm the date
logic; Module 2's proof-page demo sits right next to it.

## Part 2 — Skills over prompts (0:19–0:33)

**Say (slides 12–13, discipline and skills over prompts):** Hands up: "Who's written a really good
prompt once, then had to type it all over again from memory the next time?" Then: "If you type the
same instruction three times, save it once. A skill is a short file Claude loads by itself when your request matches its
description."

**Show (slide 14, skill anatomy, 1 min):** optionally `cat` your demo skill's SKILL.md and point at the
`description` line. Don't run it live: they see a skill load on their own screens in Lab 1.2, next.

**Lab 1.2 (8 min, slide 15):** `workbooks/module-1.md`, Lab 1.2. It comes straight after the anatomy
slide, while the `description` line is fresh. They commit the skill on `module-1` at the end
(step 5).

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
- **"The search results" don't exist, but `specs/search.md` does** (Lab 1.1 commits the spec, not
  code). Re-measured 2026-12-11 on 2.1.341, twice, on `module-1` with the Lab 1.1 video's spec
  committed: both runs loaded `spec-first`, read `specs/search.md`, said search isn't built yet, and
  flagged that the spec's "no pagination" rule conflicts with the request. Both then specced
  `limit`/`offset` on `GET /tasks` (bare array kept, 400 on bad values, `200 []` past the end),
  proposed editing that line of `specs/search.md`, and asked whether to build search first. Nothing
  was edited; about 28 s each. That's the skill doing its job: it looked the facts up, including
  your own spec, instead of asking.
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

**Lab 1.3 (6 min, slide 23), "Make AGENTS.md short and accurate":** `workbooks/module-1.md`, Lab 1.3, straight after the agent-file slide.
They commit the new `AGENTS.md` on `module-1` (step 5); the original stays on `main`, where Module 2's
Lab 2.7 and Module 3's retro still find its wrong lines.
Straight after: "Where did you disagree with Claude?" Take two answers.

**Show (slides 24–25, 2 min):** the memory slide, with `/memory` to show where memory files live
(`~/.claude/projects/<project>/memory/`, with `MEMORY.md` as the index); then the "In or out?" poll
(45 s).

**Debrief (2 min, after the poll on slide 25):** pairs: "What's one thing you'll cut from your own agent
file this week?" Takeaway: *every line in AGENTS.md costs context, every session, so keep it short and
accurate.*

### Lab 1.3 answers (Make AGENTS.md short and accurate)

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
- **Poll answers ("In or out?"):** the slide states the test: in only if it's true, safe, and Claude
  couldn't work it out from the repo. 1 out: Claude could work it out from the repo (it's generic).
  2 out: not true (the command doesn't exist). 3 in: true, safe, and a trap Claude couldn't find on
  its own (a real trap with a source). 4 out: not safe (it tells people to paste secrets).

## Wrap (0:46–0:50)

**Say:** "Four takeaways: a prompt is a spec, not a wish; the gain comes from putting good prompt
habits into skills and settings; context is a budget, so finish inside 150–200k or hand off; the agent
file and memory are short, true, decisions not state. Pick one for Monday, not all four, and tell your
neighbour." Then: "Commit anything left and `git switch main`. Your three commits stay on
`module-1`."

**Homework:**
1. Spec one real ticket with the five-part spec and ask for a plan first, then ask the slide 6
   question, "What did you decide that I didn't specify?" Bring the prompt and Claude's answer
   (15 min).
2. Turn a prompt you've typed three or more times into a skill. Bring the SKILL.md and whether the
   transcript shows it loading on its own: the skill-load line, not a spec-shaped answer (20 min).
3. Be mindful of your context: on one long task, check `/context` as you go and hand off before
   150k. Note where you stopped and why (answers getting worse, a compaction warning, or reaching
   150k). Module 2 opens with a pair share on this, and by asking what Claude decided on its own
   that you didn't ask for (item 1).

## If you're running late

| Behind by | Cut | Keep |
|---|---|---|
| 2 min | Video 2 in part 1: show slide 8's two lists instead | Lab 1.1 |
| 3 min | The skill-sets slides (16–18); one sentence instead | Lab 1.2 |
| 5 min | The memory slide and the "In or out?" poll (24–25) | The budget bar and Lab 1.3 |

Never cut a lab's test step.

## If the demo fails

- **A video won't play:** show slide 8's two lists and read video 1's top 5 aloud.
- **Claude is slow or down:** pairs write their prompt and skill on paper and swap with another pair,
  who predicts what Claude would do.
- **Everything in Lab 1.3 is local,** so it works offline after `npm ci`.

## Moved

Commit splitting ("Split the dump") is no longer a lab: Module 2's Lab 2.8 writes the PR for the slice instead, and `fixtures/agent-dump.patch` is gone.

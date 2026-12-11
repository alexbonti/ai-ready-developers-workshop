# Module 2 — AI Agent and Agent Harness (Advanced Core) · runbook

**About 99 min · 8 labs · pairs or solo · Claude Code**

This is your script for the session. Attendees never see it.

- **Deck:** the Module 2 Claude Slides deck (30 slides).
- **Attendee labs:** `workbooks/module-2.md`, one page: labs 2.1 to 2.8.
- **Answers:** under each lab below. Repo facts come from the repo contract (facilitator-only).
- **Solutions branch:** the public repo's `solutions` branch has the Lab 2.2 glossary entries and ADR 0003,
  a finished Lab 2.4 slice, the Lab 2.5 `reviewer.md`, a sample Lab 2.6 `proof/report.html` and the Lab 2.7 rules, one commit each.
  Use it as your demo fallback, and point stuck pairs at it only after a lab.

**The story of the session:** one feature, saved filters, goes all the way round the loop. Measure
the real state, grill the request into decisions and pin the words, settle what talk can't with a prototype, build one
slice test-first, review it with a reviewer that can't write, verify it with output anyone can re-run,
lock the rules into settings, and ship it as small commits with a PR. Claude does the typing; you
keep the decisions.

## By the end they can…

1. **Measure, never read:** run a probe at session start that reports the repo's real state and says
   what it could not check.
2. **Decide before building:** let Claude grill them until every decision is made, pin the terms in a glossary and an ADR, and settle the questions talk
   can't with a throwaway prototype.
3. **Build and verify:** build one slice test-first, review it with a read-only subagent, and verify
   it with a report of real output.
4. **Lock it down and ship:** enforce rules with deny lists and a Stop hook, and write a PR that
   follows five rules: say why, show how it was checked, name what could break, keep it to one
   topic, make it safe to undo.

## Before the room

| What | Detail |
|---|---|
| Attendee setup | Same clone as Module 1: `taskflow` on `main`, clean, 24 tests green, and `skills-library/` present. Setup is at the top of `workbooks/module-1.md`. At the start of Module 2, attendees copy the eight skills into `.claude/skills/` and commit them on `main` (workbook, "Before Lab 2.1", 1 min), then `git switch -c module-2`; everything later depends on that commit, and every lab builds on `module-2`. |
| Your laptop | Clean `taskflow`, Claude Code signed in and the folder trusted. Write a probe once and wire it to `SessionStart` (keep this demo copy out of the attendee repo). |
| Rehearse | Labs 2.4 → 2.6 once end to end on a scratch clone: a slice, `@agent-reviewer`, `git worktree add` and `/prove-it-works`. Keep the `proof/report.html` it writes as your fallback. |
| Permission mode | Every module runs in Auto mode: `claude --permission-mode auto`, or **Auto** in the extension's mode menu (verified on 2.1.341). Deny rules still block and ask rules still stop for a yes. Today `git commit` is an ask rule, so Claude's commits in Labs 2.4 and 2.5 still stop for a yes (measured 2026-12-11). Anyone without Auto uses the default mode and says yes when Claude asks. |
| Print | The take-home sheet, `internal/handouts/pdf/module-2.pdf`, one per attendee (one A4 page, single-sided). The only print item; everyone reads the workbook on screen. |

**What only an interactive rehearsal can check.** Every lab was measured headless (`claude -p`, 2.1.340,
2026-12-09); the outputs match, but these moments only happen in a real session. Walk them once,
with a stopwatch, on a fresh clone:

| Lab | Check in the real UI |
|---|---|
| 2.1 | The prompt to edit `.claude/settings.json` (the hook) appears and "yes" writes it; after a restart the probe's output shows at session start. |
| 2.2 | The grill's rounds fit in 4:30 with a real product owner; the scripted closing reply stops it from building. |
| 2.4 | The `ask` rule on `git commit` prompts once per commit. |
| 2.8 | `/pr` and the step 2 check prompt fit in 3 minutes together (about 70 s of Claude's time headless), and you say no when Claude offers to rebase the probe commit out of `module-2`. |
| 2.5 | The prompt to write `.claude/agents/reviewer.md` appears; `@agent-reviewer` autocompletes after a restart. |
| 2.6 | The prompt runs from the `module-2` session in the main folder, so there's no new trust dialog. Count the approval prompts (about a dozen Bash prompts in our analysis, see Lab 2.6 answers) and time the lab with them: Claude's own time was about 2 minutes headless, including `npm ci`. |
| 2.7 | After the restart the hook runs; after "Make one test fail on purpose, then stop." you see the Stop hook message in the UI, and `Esc` then "Fix the test." lets Claude finish. |

## Timing

| Time | Min | Part | What happens |
|---|---|---|---|
| 0:00–0:04 | 4 | Open | Two rounds of hands (slide 2) · skills install (3) · the loop at a glance (4) |
| 0:04–0:16 | 12 | Measure | Teach 3 · **Lab 2.1** 7 · debrief 2 |
| 0:16–0:29 | 13 | Grill | Teach 3 · **Lab 2.2** 8 · debrief 2 |
| 0:29–0:39 | 10 | Prototype | Teach 2 · **Lab 2.3** 6 · debrief 2 |
| 0:39–0:52 | 13 | Test-first | Teach 3 · **Lab 2.4** 8 · debrief 2 |
| 0:52–1:02 | 10 | Review | Teach 2 · **Lab 2.5** 6 · debrief 2 |
| 1:02–1:14 | 12 | Verify | Teach 3 · **Lab 2.6** 7 · debrief 2 |
| 1:14–1:27 | 13 | Lock it down | Call it 1 (slide 22) · teach 3 (slides 23–24) · **Lab 2.7** 7 · debrief 2 |
| 1:27–1:35 | 8 | PR | Teach 2 (slide 26, five rules) · **Lab 2.8** 5 · debrief 1 |
| 1:35–1:39 | 4 | Wrap | The loop recap, homework |

Hands-on: 54 minutes. Take a 5-minute break after Lab 2.4 if the room needs it, and take it from
the cut list below.

## Open (0:00–0:04)

**Say:** "Two rounds of hands. Where do you use AI today: understanding the context, planning, writing
code, testing, reviewing, shipping? Now: where would you like more help?" Name the gap: most hands go
up for writing code, almost none for understanding the repo, testing or reviewing. "Today one feature
goes round the whole loop: measure, decide, build, verify, ship. Claude does the typing; you keep the
decisions."

**Homework question (slide 2, part of its 1.5 min):** "What did Claude decide on its own that you
didn't ask for?" Module 1's homework item 1 asked them to bring it; take one or two answers.

**Show:** slide 1 (title), slide 2 ("Reflect and share", two rounds of hands, 1.5 min), slide 3 ("Before Lab
2.1: install the Module 2 skills"; attendees run it), slide 4 ("The loop at a glance"). While you talk, attendees run the workbook's "Before Lab 2.1" skill
install and commit (1 min). Check a few screens show eight folders in `ls .claude/skills`.

**Memory, one line:** Claude may say it remembers a decision from an earlier lab (in our runs it
cited "my notes" for ADR 0003). That's its automatic memory for the folder. Don't teach it today;
point to Module 3 and tell people to check what it remembers against what they decided.

## Measure (0:04–0:16)

**Say:** "If a command can answer it, don't take it from prose: not a handoff, a memory file or a
ticket comment. Each claim was true when someone wrote it; then the world moved. In one audit of
forty notes, thirty of a hundred and twenty checkable claims were already false. And the obvious
one-liner is often wrong too: `git log @{u}..HEAD` only sees the branch you're on."

**Show:** slide 5 ("Start the loop knowing where you are, don't trust what's written"), slide 6
("Essentials: Hooks - the enforcement layer for Claude Code"), slide 7 ("Automate the check with a
probe script at every session start"), then the poll, slide 8 ("Is this branch pushed?": only the
fourth, `git branch -r --contains`, after a fetch). Then your rehearsed hook:

```bash
cat .claude/settings.json      # hooks.SessionStart → bash scripts/probe.sh (your demo copy)
```

Hook shape: `hooks` → `SessionStart` → a group with an inner `hooks` array of
`{"type":"command","command":...}`; plain stdout with exit 0 is added to Claude's context. Verified
on 2.1.339. Fallback that works anywhere: run the script by hand at the start of the session.

**Lab 2.1 (7 min, slide 9):** `workbooks/module-2.md`, Lab 2.1. Pairs. At 3:30: "Swap."

**Debrief (2 min):** "What did your first version say about push state?" Expected: "0 unpushed",
which is wrong. Takeaway: *silence must never look like green.*

### Lab 2.1 answers

- **Why the first probe lies.** Attendee clones have `origin`, but `wip/probe-demo` is on no remote,
  and the probe doesn't fetch. A good probe flags the branch as unpushed and says "could not check:
  remote may be stale". A weak one prints "nothing unpushed".
- **A good probe uses:** `git status --porcelain`; `git for-each-ref refs/heads` then
  `git branch -r --contains <tip>` per branch, plus `git remote`; `git stash list`; `lsof -i :4310`
  or `ss -ltn`, and if neither exists, it says so.
- **It should find all four pieces of mess** that `bash scripts/mess.sh` makes, the same for every
  pair: `notes.txt` (untracked), `wip/probe-demo` (one commit, on no remote), the stash "probe demo",
  and a server on port 4310 (run detached; its pid is in `.scratch/mess-server.pid`).
  `bash scripts/tidy.sh` removes exactly those four and nothing else, and is safe to run twice.
- **The slide's prompt, measured 2026-12-10 on 2.1.341 (two runs):** Claude wrote a probe with
  sections for changed files, branches (each "on remote (origin/main)" or "local only"), stashes, port
  4310 ("in use") and **Could not check** ("live remote state: no fetch was run"). On the messy repo
  the SessionStart hook printed all four pieces of mess before the first message. It asked before
  editing `.claude/settings.json` and added only the `hooks` key.
- **The probe stays.** Step 5 commits `scripts/probe.sh` and the hook on `module-2`, so every later
  session (and Lab 2.6's worktree) starts with it, and Lab 2.7 checks that Claude's edit didn't drop
  it. The Module 2 close copies both files to `main` for Module 3.
- **Our run on Windows (2.1.339):** with the workbook's prompt, Claude wrote a 40-line probe that
  asked each remote with `git ls-remote` (10-second limit), fell back from `lsof` to `ss` to
  `netstat` for the port (only `netstat` exists in Git Bash), and found all four. It asked before
  editing `.claude/settings.json` (a protected file) and suggested a 60-second hook timeout.
- **Windows pairs:** a probe that only tries `lsof` or `ss` reports nothing on the port. That's the
  lesson in miniature: it should say "could not check: no lsof or ss", not stay silent.
- **Watch for:** probes that print nothing when a check fails; pairs who read the probe in the same
  session (the hook only runs at start-up); hooks pasted outside the top-level object (make them run the
  `node -e "JSON.parse(…)"` check); pairs who skip step 5's cleanup, leaving a server on 4310
  that breaks Lab 2.6's `curl`.
- **After the lab (step 5),** pairs commit the probe and hook on `module-2`, then undo the mess by
  hand: `git stash drop`, `rm notes.txt`, `git branch -D wip/probe-demo`, and stop the server with
  `node -e "process.kill($(cat .scratch/mess-server.pid))" && rm .scratch/mess-server.pid`
  (`mess.sh` starts it detached with `node` and saves its pid there; `node` kills it the same way on
  macOS, Linux and Git Bash, where `kill` may not see a Windows pid). `git status --short` must be
  empty before Lab 2.2, whose check expects only `GLOSSARY.md` and `docs/`. `bash scripts/tidy.sh`
  does the same four undos and stays as the Stuck? fallback.
- **Re-tested 2026-12-11** (2.1.341, headless, fresh clone of the built public repo): setup, then
  `git switch -c module-2`; the workbook's prompt wrote the probe in 38 s (the hook edit was added by
  hand: headless runs can't write `.claude/`); `mess.sh`; the probe found all four; step 5's commands
  left `git status --short` empty, no stash, no `wip/probe-demo`, nothing on 4310. Lab 2.2 on the
  same clone (grill, the fixed answers, the scripted close, `/grill-with-docs`; 44 + 30 + 14 + 27 +
  33 + 16 s) left only ` M GLOSSARY.md` and `?? docs/adr/0003-…` at step 4's check. Lab 2.7's
  commit and the new Module 2 close then left `main` with the skills, the probe, the `SessionStart`
  and `Stop` hooks and the deny rule, clean, `npm run check` green. Files in
  `internal/lab-runs/2026-12-11-module-2-branch/`.

## Grill (0:16–0:29)

**Say (slide 10):** "In Module 1 you saw a lazy prompt's top 5 decisions, made for you: the sort
syntax, where tasks with no due date go, what an unknown field does. Brief-2 leaves six real ones
open. Most bad output is a decision nobody made, so the model made it for you. Today Claude
grills you: it looks facts up itself and asks you only for decisions. The product owner decides; the
driver types and stops the room if Claude decides alone. Then, in the same session, pin the words: what
'saved filter' means goes in the glossary, the big decision goes in an ADR."

**Show:** slide 10 ("Planning: You own the decision, always grill before everything"), slide 11
(glossary and ADRs): open `GLOSSARY.md` and show the ambiguous "archive"; open one ADR.

**Say (slide 11):** "ADRs are short on purpose: what, why, and what you turned down. ADR 0002 comes
back in Module 3: it's the fence that tells you what the date bug is."

**Lab 2.2 (8 min, slide 12):** `workbooks/module-2.md`, Lab 2.2. Pairs: product owner, and a driver who also checks decisions. Solo attendees play both. Call
"stop grilling, pin the words" at 4:30 and "commit" at 6:30.

**Debrief (2 min):** "Which decision would Claude have made differently from you? Which word did you
have to pin?" Takeaway: *decide before you build, and the words are part of the decision.*

### Lab 2.2 answers

- **The brief is `briefs/brief-2.md`,** in the repo from the start; step 1 asks attendees to read it.
- **Two answers are fixed for everyone** (in the workbook): a filter is applied with
  `GET /tasks?filter=<id>`, and precedence is left open for the prototype. Why: in a 2026-12-10 run
  (2.1.341) that accepted every recommendation, Claude chose `GET /saved-filters/:id/tasks` and wrote
  in ADR 0003 that `?filter=` was rejected. Lab 2.3's question then didn't apply, and Lab 2.4's `/tdd`
  followed the ADR instead of the slice. With the two fixed answers (re-measured the same day), ADR
  0003 said filters are applied with `GET /tasks?filter=<id>`, "an unknown id returns 400", and
  combining `filter` with other parameters returns a temporary 400 "until a prototype decides".
  Lab 2.3's question is exactly that open point.

- **Step 1, `/grill-me` (verified on 2.1.339).** `grill-me` is a one-line wrapper that calls
  `grilling`; without `grilling` copied too, it fails. Claude reads the brief and the code first,
  states what the code already settles, proposes a design, then asks numbered **rounds** of
  questions, each with its recommended answer. In two runs that accepted every recommendation, it
  took **4 rounds and about 18 questions** (5-8 per round) before the frontier was empty. With real
  reading that's more than 4 minutes, so call time and let the rest become open questions.
- **Step 2, `/grill-with-docs` in the same session.** It calls `grilling` and `domain-modeling`
  again, but with step 1 in the conversation it **did not re-ask any decision**: one round of about 6
  questions, all about words (call it "saved filter", avoid *view*, *saved search*, *preset*, *smart
  list*; define *Workspace*, *Open*, *Overdue*, *Week*), plus whether it may write docs and whether
  the shared-filters decision deserves an ADR. It writes the files **at the end of the round**, after
  the answers, and asks first: once in the conversation ("is it fine to edit `GLOSSARY.md` and
  `docs/adr/`?"), then at each file edit's approval prompt.
- **What it writes:** `GLOSSARY.md` gains **Saved filter** ("a named set of task criteria that
  anyone in the workspace can run again; it stores the criteria, not the tasks") plus a few related
  terms, in the file's existing `## Term` style. The new ADR is
  **`docs/adr/0003-saved-filters-are-shared.md`** (the slug varies between runs; the number is always
  0003): shared because the API has no users, options considered, consequences. It leaves out the
  `Owners:` line the other ADRs have and asks who owns it; any answer is fine.
- **The archive trap.** Claude handled it well: it defined **Open** as `todo` or `doing`, "an
  archived task that is not done is still open", and told people to avoid *active*, because the
  glossary already uses "active board" to mean not archived. Point this out in the debrief: the
  existing glossary entry changed how a new term was defined.
- **If step 2 re-asks step 1's questions,** the pair restarted `claude` and lost the conversation.
  The workbook's fallback, "Use the domain-modeling skill to record what we decided in GLOSSARY.md
  and an ADR", asks no questions at all and writes both files straight away (verified: ADR
  `0003-saved-filters-are-shared-task-criteria.md`, two glossary terms). It's quicker but skips the
  challenge on terms.
- **What Claude settles from the code on its own:** filters need their own storage (a new map in
  `src/store/memory.ts`); there are no users, so "personal" filters can't be enforced; `GET /tasks`
  only filters by `projectId` and `status`; and **projects can't be deleted**, so the brief's
  "deleted project" question has no case to handle yet.
- **The brief's six open points, and good answers:**

| Open point | A good answer | What it decides |
|---|---|---|
| Per user or per team? | Shared (there are no users yet) | Ownership, test data |
| Where is it stored? | The in-memory store; gone on restart (ADR 0001) | **Out of scope:** keeping filters after a restart |
| Names, ids, duplicates? | Both; names unique, duplicate → 409 | Validation and error cases |
| Shareable? | A link is just `/tasks?filter=…`; no share feature | Removes a whole ticket |
| How is it applied? | A `filter` query parameter on `GET /tasks` (`?filter=<id>`) | Tests call the API |
| Deleted project? | Out of scope until project deletion exists; reject unknown project ids on save | An open question, not a guess |

- **If a pair cuts tickets (finished early):** (1) save a filter and apply it with
  `GET /tasks?filter=<id>`; (2) get one by id, list and delete, blocked by 1; (3) combining
  `?filter=` with the request's own criteria, blocked by Lab 2.3's decision. Lab 2.4 builds ticket 1.
- **The `solutions` branch** has the expected glossary entries and ADR 0003 as its first commit.
- **The "yes" trap (measured on 2.1.340).** When the grill ends, Claude asks "do we share an
  understanding?" A bare "yes" was taken as a go-ahead: Claude built slice 1 (5 endpoints, 24 tests)
  and step 2 then renamed that code. With an explicit "don't write any code" reply it wrote
  nothing (the workbook's reply: "Yes, we share an understanding. Don't write any code; the glossary
  and ADR are fine."), and step 2 changed
  only `GLOSSARY.md` and ADR 0003. In the room the edit prompts slow this down, but a pair that
  approves everything ends up in the same place.
- **The slide's reply, measured** (2.1.340, 2026-12-09, user plugins excluded): with "Don't write
  any code; the glossary and ADR are fine", Claude wrote `GLOSSARY.md` and ADR 0003 at the end of
  step 1 and touched no code; `/grill-with-docs` then refined both and added a temporary spec,
  `docs/saved-filters.md`. That's why step 4 commits all of `docs/`. It also proposed an "Overdue"
  glossary entry; accept or reject it, but don't confirm anything about the `isOverdue` date logic.
- **Lab 2.1 with the eight skills installed:** no skill loaded during the probe lab (measured, same
  run), so installing them at the Open is safe.
- **Watch for:** a product owner saying "yes" to every recommendation without reading it (that's
  Claude deciding); pairs who restart `claude` between the two steps; code in `git status` before the
  docs commit (`git restore src tests && git clean -fd src tests`); docs left uncommitted (Lab 2.6's
  worktree only sees commits).

## Prototype (0:29–0:39)

**Say:** "Some questions you can't settle by talking. A prototype is throwaway code that answers one
question. Build it, decide, delete it. The decision stays; the code goes."

**Show:** slide 13 ("Prototype when talking can't answer it").

**Lab 2.3 (6 min, slide 14):** `workbooks/module-2.md`, Lab 2.3. At 3:00: "Swap."

**Debrief (2 min):** "What did the prototype tell you that the grill couldn't?" Takeaway: *a
prototype answers a question, then it's deleted.*

### Lab 2.3 answers

- **The decision goes in ADR 0003 (since 2026-12-11).** Step 3 has Claude replace the ADR's open
  question with the pair's line, and step 4 commits it. In the 2026-12-11 recording the line only went
  in the notes, and Lab 2.5's reviewer then flagged the code as "built before the ADR settled it".
- **The question is fixed:** "GET /tasks?filter=<id>&status=done, and the saved filter says
  status=todo. Which wins?" (The slide's wording says `status=open`; taskflow's statuses are `todo`,
  `doing` and `done`, so the workbook says `todo`.) It has three defensible answers: the saved filter wins, the request wins, or both apply
  (AND). Any is fine if it's written down with a reason; "both, AND" matches how `projectId` and
  `status` already combine on `GET /tasks`.
- **What the `prototype` skill builds:** for a logic question, one self-contained HTML file with
  buttons for each case and the state shown after every click. Asked without a location, it put a
  full HTML page inside `src/routes/`; with the workbook's "in a prototype/ folder, not in src/" it
  wrote only `prototype/saved-filter-precedence.html` (measured 2026-12-09). It may offer to keep it
  on a branch; today they delete it.
- **Measured 2026-12-10 (2.1.341), after the fixed Lab 2.2 answers:** one file,
  `prototype/saved-filter-vs-query.prototype.html`, showing five rules side by side (today's
  temporary 400, saved filter wins, request wins, AND, and "narrow, reject contradictions") with
  walkthroughs. It recommended "narrow, reject contradictions": the request may narrow a saved
  filter, and a value outside it returns 400. The close alternative, plain AND, returns an empty 200
  that looks like "no work left". Nothing outside `prototype/` changed.
- **Our earlier run's recommendation** (2026-12-09): "request wins, field by field", with
  "refuse a clash with a 400" as the strict alternative; it ruled out "combined" (a clash returns an
  empty list with no explanation).
- **Watch for:** prototypes that grow into the real feature (stop them at one file); pairs who
  build but never write the decision down.

## Test-first (0:39–0:52)

**Say:** "One slice, one red-to-green cycle. The test first, and you see it fail before any code.
No 'all the models, then all the routes'. And watch for tests that would pass anyway: a test that
checks a value against itself, or one that passes before the code exists, proves nothing."

**Show:** slide 15 ("Start building: test-first, in vertical slices"). Card 01: a seam is where you
plug the test in to check the code without editing: a function you call, like `isOverdue`, or an
endpoint, like `POST /archive/run`.

**Lab 2.4 (8 min, slide 16):** `workbooks/module-2.md`, Lab 2.4. Call "swap" at 4:00.

**Debrief (2 min):** "What did the failing test actually check? And did anyone's test fail for the
wrong reason?" Takeaway:
*no red, no slice.*

If the room needs a break, take 5 minutes here, from the cut list.

### Lab 2.4 answers

- **The slice, the seam, the pause and the check are fixed:** `/tdd Save a filter, then
  GET /tasks?filter=<id> returns only the tasks it matches. Test through GET /tasks. Write the failing
  test, run it, and tell me briefly what it checks and why it fails. Wait for go. After go, make
  it pass, run npm run check, and commit.` "Test through GET /tasks" settles the seam, so there is no
  "pick a seam" step. "Wait for go" makes Claude stop before any code, at the failing test (the pair
  reads it, runs `npm test`, sees red, says "go"); it may stop at its plan first. "npm run check", not
  "npm test", keeps the code rules in the loop: with "npm test" one run committed a slice that
  failed rule 2 (an `as` assertion), and Lab 2.5's reviewer spent its first point on that instead of
  a real bug. Re-run with "npm run check" (2026-12-11, 2.1.341): red test 32 s, green and
  committed 39 s; every commit passed `npm run check` alone, and the reviewer's first point was a
  real bug again (unknown criteria keys dropped, so the filter matches everything), fixed and
  committed in 38 s. Files in `internal/lab-runs/2026-12-11-lab-2.4-npm-run-check/`. Slice 2, not built today, would combine `?filter=`
  with `?status=` using the Lab 2.3 decision.
- **Re-measured 2026-12-11 (2.1.341) with "Test through GET /tasks"** (headless, fresh clone, Lab 2.2
  docs from the `solutions` commit): `/tdd` read ADR 0003 and the routes, named `GET /tasks?filter=<id>`
  as the seam under test and `POST /filters` as setup only, planned three cycles (status filter,
  project and status, unknown id → 404) and waited (25 s). After "go" it wrote
  `tests/saved-filters.test.ts`, which saves a filter over HTTP and calls `GET /tasks?filter=<id>`
  with `fetch`; red for the right reason (both tasks came back), then green: `POST /filters`, a
  saved-filter map in the store, the `?filter=` lookup in `GET /tasks`; 25 tests, `npm run check`
  green (15 + 38 s). It said which gaps the next two cycles would close. Each red-to-green waits for
  "go". Files in `internal/lab-runs/2026-12-11-lab-2.4-seam/`.
- **Measured 2026-12-10 (2.1.341)** after the fixed Lab 2.2 answers: `/tdd` read ADR 0003,
  proposed the seams and waited; after "Take your recommendation." it built `POST /filters` and
  `?filter=` on `GET /tasks`, following the ADR's 400s (unknown id, `filter` plus another
  parameter). One commit, 6 files (`src/routes/filters.ts`, `src/routes/tasks.ts`, `src/server.ts`,
  `src/store/memory.ts`, `tests/filters.test.ts`, `fixtures/sample-requests.http`), 33 tests,
  `npm run check` green. **If a pair's ADR says something else** (they didn't give the fixed
  answer), `/tdd` stops and asks which to follow; tell them to follow the slice and note it.
- **The pause for "go" wasn't reliable with the earlier prompt** (measured 2026-12-11, 2.1.341, three
  runs): in 2 of 3, `/tdd` went plan → failing test → code in one turn (92 and 102 s) without
  stopping, so the navigator never reads the red test first. Ending the prompt with **"Show me the
  failing test and wait for go."** stopped all 3 of 3 runs before any `src/` change: twice right after
  showing the test red, once at the plan and then again at the red test after "go". Files in
  `internal/lab-runs/2026-12-11-lab-2.4-wait-for-go/`. The longer prompt in use now (measured 3 of 3: stopped
  after the red test, 28–33 s; after "go", green and committed on `module-2` in 38–41 s, no more
  prompting; the summary was accurate each time; measured with "in one line", which only one run kept to, so
  the deck now says "briefly")
  keeps "Wait for go". If a pair's Claude still doesn't stop, have them say "Show me the failing test and wait for go" before the next
  step.
- **Before the seam was fixed: re-measured 2026-12-10 (2.1.341) with a store-level seam pick** (Labs
  2.4 to 2.6, the workbook then let pairs pick): `/tdd` again proposed the HTTP seam; the pair picked "the store function". The first test
  called `store.createSavedFilter` and `store.runSavedFilter` and failed for the right reason (the
  function didn't exist), then passed. Claude flagged that `GET /tasks?filter=<id>` was still untested
  and, on "go", added one HTTP test for it in the same slice. One commit, 5 files, 26 tests, check
  green, 2:49. Lab 2.5's reviewer ran clean on it (1:15) and Lab 2.6's `/prove-it-works` produced a
  report with red, green, a deliberate break and real `curl` output (2:22). So a store pick still
  carries Labs 2.5 and 2.6; if a pair's slice has no route test, the reviewer should name it.
- **The earlier measured slice** ("save a filter and apply it with `GET /tasks?filter=<id>`"),
  as measured on 2.1.340 with only the repo's skills loaded: `POST /filters` with `name` and
  optional `projectId`/`status` returns 201 and an `flt_` id; `GET /tasks?filter=<id>` returns only
  the matching tasks; an unknown id returns 404. Three red-to-green cycles, 27 tests, six files: a
  new `src/routes/filters.ts` and `tests/filters.test.ts`, a new map in `src/store/memory.ts`, the
  `?filter=` lookup in `src/routes/tasks.ts`, wiring in `src/server.ts`, and
  `fixtures/sample-requests.http`. Combining `?filter=` with other criteria was left as a
  `TODO(owner):`.
- **The `solutions` branch** holds this fallback slice (the measured run above, with the store
  comment updated to "three maps"), as commit "feat(filters): save a filter and apply it with
  `GET /tasks?filter=<id>`". Other first slices are fine too; what matters is one slice and one
  red-to-green cycle.
- **What Claude decided alone in our run** (worth asking about in the debrief): filters are shared,
  duplicate names are allowed, `projectId` isn't checked against existing projects.
- **`/tdd` still stops once before the first test** (measured on 2.1.340 and 2.1.341): it lists the
  seam, 3 or 4 small decisions with its picks (unknown id → 404, mixing `?filter=` with other
  parameters out of scope), and waits. With the fixed wording the seam is already `GET /tasks`; the
  pair reads the picks and says "go". It then shows the failing test and waits for "go" again.
- **The `tdd` skill runs single tests with `npx vitest run <file>`;** the repo allows that, so it
  doesn't prompt.
- **Spot the bad test:** a test that passes before the code exists, or that asserts the response
  equals what it just sent. Ask "what would make this test fail?"
- **Watch for:** Claude writing code before the test (make it undo the code and show red); slices
  that grow into update and delete; pairs who don't commit at the end (Lab 2.6 needs the commit).

## Review (0:52–1:02)

**Say:** "A subagent is a helper with its own instructions and its own tools. Take away Write and
Edit and it can only point at problems. You fix the first one, and commit it."

**Show:** slide 17 ("Review your code with a subagent").

**Lab 2.5 (6 min, slide 18, "Build your code reviewer"):** `workbooks/module-2.md`, Lab 2.5. At
3:00: "Swap." Finished early: work down the rest of the list the same way.

**Debrief (2 min):** "What did the reviewer catch that you and the first Claude both missed?"
Takeaway: *a reviewer that can't write can't hide anything.*

### Lab 2.5 answers

- **The prompt is fixed** (no team checklist step). Measured 2026-12-10 on 2.1.341: Claude drafted
  `reviewer.md` with `description: Reviews the current change against main and reports problems
  only, most serious first, with file and line`, and `disallowedTools: Write, Edit`. Run on that
  day's slice, it reported 7 problems, 3 major (wrong-typed criteria silently dropped, so
  `{"projectId": 123}` saves a match-everything filter; a non-object `criteria` treated as empty; no
  name length limit) and 4 minor, each with `path:line`, and changed no files.
- **Writing the file:** in Auto mode (2.1.341, measured 2026-12-11) Claude wrote
  `.claude/agents/reviewer.md` without asking. With edits auto-accepted instead, files under
  `.claude/` are protected and Claude asks first (verified on 2.1.339); pairs say yes.
- **A good `reviewer.md`:** frontmatter with `name: reviewer`, a `description` that says when to use
  it, and `disallowedTools: Write, Edit`; then steps (`git diff main...HEAD`, `git log main..HEAD`,
  read each changed file with its tests), the four-point checklist, and a report where every point
  starts with `path:line`.
- **The catch worth a debrief minute:** `disallowedTools: Write, Edit` still leaves Bash, which can
  change files. In our run Claude pointed this out itself. Read-only is a request unless Bash goes
  too, and then the reviewer can't run `git diff`; the trade-off is the lesson.
- **What it found on our slice:** unknown fields silently dropped, so `{"name":"x","priority":"high"}`
  saves a match-everything filter; a 404 test that passes even with the feature removed (a missing
  route also returns 404); only one filter ever saved, so a lookup that ignores the id would pass.
  It changed no files.
- **Pickup:** with the file in place before `claude` starts, `@agent-reviewer` works at once. If a
  pair created it mid-session and it isn't found, restart.
- **Step 4 fixes the first point, then commits:** every pair fixes one point. The only exception,
  yours to call: if the first point is out of scope (adding users, sharing, anything ADR 0003 rules
  out), the pair fixes the next one. The commit goes through the `git commit` ask rule, so pairs say
  yes. Committed, it is in Lab 2.6's worktree, which only sees commits. Claude may commit `.claude/agents/reviewer.md` with
  it; that's fine (the Module 2 close commits whatever is left).
- **Measured 2026-12-11 (2.1.341), Labs 2.4 → 2.5 three times** (headless, fresh clones at the end
  of Lab 2.2; `@agent-reviewer review my slice` in a new session, then "Fix the first point, then
  commit."). The first point was a real bug every time, never a nitpick, and never out of scope:
  | Run | First point | Fix and commit |
  |---|---|---|
  | 1 | A mistyped status (`"dun"`) is dropped on save, so the filter returns every task in the project; `GET /tasks?status=dun` already returns 400 | 36 s: 400 with the same message as `GET /tasks`, test first; 2 files, 26 tests |
  | 2 | Duplicate filter names accepted, though ADR 0003 says unique | 33 s: 409 like `POST /projects`, test first; 3 files, 27 tests |
  | 3 | Unknown keys (`priority`), non-string values and `"criteria": null` dropped, so the filter matches every task | 43 s: 400 per case, 5 tests first; 2 files, 31 tests |
  The reviews (78–88 s) overlapped: match-everything filters from bad input, duplicate names,
  `?filter=` silently overriding `status`/`projectId`, no failure-path test for `POST /filters`.
  Times are Claude's only; with reading and the commit prompt, step 4 still fits in about 2 minutes.
  In one run the reviewer subagent couldn't run the tests (headless, its Bash needed approval) and
  reviewed by reading; in the room that is an approval prompt. Files in
  `internal/lab-runs/2026-12-11-lab-2.5-first-point/`.
- **Every reviewer mentions the probe hook.** Lab 2.1's commit is on `module-2`, so the reviewer's
  `main...HEAD` diff includes `scripts/probe.sh` and the `SessionStart` hook. In all three runs it
  listed it lower down ("the session-start hook doesn't belong in this PR", "runs a 106-line script
  every time Claude Code starts"); it was never the first point. Tell pairs it's setup from Lab 2.1,
  not part of the slice. If it ever comes first, it's out of scope: fix the next point.
- **Watch for:** a reviewer that edits code (check the frontmatter); a report that praises instead
  of listing problems; pairs accepting every point without reading it.

## Verify (1:02–1:14)

**Say:** "'Tested' and 'it works' are claims. Proof is output you can re-run. Claude works in its
own worktree, runs the real checks and brings back one page: the test red then green, a break on
purpose that a test caught, a curl to the endpoint, the full check, and what it couldn't check. You
read it and decide: does it prove your slice works? If you're not sure, run a line yourself."

**Show:** slide 19 ("Verify: Deterministic verifications over ambiguity"), slide 20 ("Proof page:
your solid verification artifact"), then your rehearsed `proof/report.html`.

**Lab 2.6 (7 min, slide 21):** `workbooks/module-2.md`, Lab 2.6. At 3:30: "Swap." Done when they've
read the page and would accept it as proof; a pair who wouldn't, or whose re-run line doesn't match,
brings it to the debrief: a finding, not a failed lab.

**Debrief (2 min):** "What did Claude claim that its proof didn't actually show?" Takeaway: *"tested"
means you've seen the evidence.*

### Lab 2.6 answers

- **The prompt is fixed** (deck): from the `module-2` session in the main folder, "Make a separate copy
  for this check: run git worktree add .claude/worktrees/proof from the current branch, not main. Work
  only inside that folder. Show me git log --oneline -3 there, then follow
  .claude/skills/prove-it-works/SKILL.md in that folder to verify my slice. When it's done, copy the
  proof folder back to the repo root." It names `SKILL.md` because the skill only starts from a
  typed `/prove-it-works`. The measurements below used the earlier "use the prove-it-works skill";
  there Claude read `SKILL.md` and followed it anyway, so the new wording asks for what it did.
- **The `SKILL.md` wording, measured 2026-12-11** (2.1.341, headless, one fresh clone taken through
  Labs 2.4 and 2.5 by Claude): it made the worktree, read `SKILL.md` as its second call and followed
  it without stopping to explain, ran `npm ci`, wrote and edited only inside
  `.claude/worktrees/proof`, and copied `proof/` back (the main folder gained only `proof/`). 181 s
  of Claude's time, 24 tool calls. One difference: it ran `git worktree add .claude/worktrees/proof
  HEAD`, which makes a detached copy with no `proof` branch, so the close's `git branch -D proof`
  prints "branch 'proof' not found". Harmless: the worktree is still removed. Files in
  `internal/lab-runs/2026-12-11-lab-2.6-skill-md/`.
- **Why plain `git worktree add`:** it starts from the current branch's **committed** `HEAD`, on a new
  branch `proof`. `claude -w proof` started from `main` (the remote's default branch) on a clone with
  `origin` (measured on 2.1.340, 2026-12-09), so the slice wasn't there. Anything uncommitted is not in
  the worktree; Lab 2.5 step 4's fix is committed, so it is. It has no `node_modules`, so
  Claude runs `npm ci` there.
- **Measured 2026-12-11 (2.1.341, headless, fresh clone at the end of Lab 2.5:** skills, probe, Lab 2.2
  docs and Lab 2.4 slice committed on `module-2`, reviewer untracked). Files in
  `internal/lab-runs/2026-12-11-lab-2.6-claude-worktree/`.
  - **(a) Plain git, from `module-2`:** Claude ran `git worktree add .claude/worktrees/proof` in Bash,
    not its built-in `EnterWorktree` tool; Git made branch `proof` at the slice commit, and the
    `git log` it showed had the slice on top, then the docs, then the probe. One exception: in a run
    where its Bash commands were refused, it fell back to `EnterWorktree` on the existing folder. In
    the room that only happens if a pair declines the first prompt.
  - **(b) Stays in the worktree:** after one `cd`, every edit, test run, deliberate break, server and
    `npm ci` was inside `.claude/worktrees/proof`. The only thing in the main folder afterwards was the
    new `proof/` (git ignores it); `git status` was unchanged. It also killed its own dev server by
    pid (it checked the command line first).
  - **(c) Report and copy-back:** `proof/report.html` written in the worktree and copied to the repo
    root, with the raw outputs beside it. 130 s, then 112 s on the second run.
  - **The skill can't be called by name:** `prove-it-works` has `disable-model-invocation: true`, so
    Claude can't invoke it from a sentence. Both times it said so, read
    `.claude/skills/prove-it-works/SKILL.md` and followed it by hand, with the full report. A second
    run with "then follow .claude/skills/prove-it-works/SKILL.md in that folder" did the same work
    without the detour. The workbook's Stuck? has that line.
  - **(d) Approval prompts:** headless runs can't show them, so they were counted two ways. With only
    the repo's allow list, the first refusals were the `git worktree add … && cd … && git log`
    compound, `git -C <worktree> log` and `npm ci`. Checking every command of the full run against
    the allow list, about a dozen need a yes: the first compound with `cd`, `npm ci`, `mkdir` and the
    `git restore`/`sed` breaks, writing raw output to files, starting the server in the background,
    `netstat`/`powershell`/`taskkill` to stop it, writing the report, and the final `cp`. `npm test`,
    `npm run check`, `curl` and plain `git log`/`diff`/`status` don't prompt. Plan about 3 minutes of
    Claude time plus reading and saying yes: step 1's 5 minutes is tight, not loose.
- **What the report held on the fallback slice** (the `solutions` branch's `proof/report.html`,
  measured 2026-12-09 on 2.1.340): red then green (all 3 new tests failed with `src/` set back to
  `main`); a deliberate break (dropping the saved `status` turned "applies a saved status filter"
  red); the server on port 4311 with `curl` for 201, the filtered list, 404 and 400; `npm run check`
  with 27 of 27 tests; and "could not check": the `.http` file in a REST client, the docs against
  the code, other platforms.
- **It also found real gaps:** turning off "name is required" left all 27 tests green (no
  failure-path test for `POST /filters`); `?filter=X&status=todo` ignores `status` silently (the
  open `TODO(owner)`); a filter can be saved for a project that doesn't exist. Good debrief
  material: proof finds what review missed.
- **The `<` → `<=` demo** for the proof-page slide: on a scratch copy, change `isOverdue`'s `<` to
  `<=` and run `npm test`; it stays 24/24 green. A deliberate break no test catches is a finding.
- **Cleanup:** the run left its dev server running once; Claude found and stopped it. If port 4311
  is busy afterwards, a pair's server is still up.
- **Step 3 is reading, not re-running:** the pair opens `proof/report.html` and answers one
  question, "does it prove our slice works?", and runs a line in the worktree only where they're not
  sure. Good answers name a gap: run 1 of 2026-12-11 showed "remove the name check" leaving all 27
  tests green, and every run's "could not check" listed the `?filter=` plus `status` question.
- **Watch for:** pairs who skim the report and say "yes" without naming what it shows (ask: "which
  line proves the filter applies?"); a missing copy-back (the workbook's step 2 checks
  `proof/report.html` is in the main folder); pairs who say no
  to the first prompt (Claude may then use its own worktree tool). The worktree stays until the end of the
  module (`git worktree list` shows it); the workbook's "End of Module 2" removes it.

## Lock it down (1:14–1:27)

**Say:** "A rule in `AGENTS.md` is a request. A rule in settings is enforced. `deny` blocks, `ask`
makes Claude ask, `allow` stops it asking. A Stop hook runs when Claude says it's done, and exit
code 2 sends it back to work. Then try to get past your own rules."

**Call it (slide 22, "Call it: deny, ask or allow?", 1 min, whole room):** it opens the Ship stage.
Read each command, take a call from the room, then reveal: `npm test` → allow; `git commit` → ask;
`npm install left-pad` → ask; `git push` → deny.

**Show (2 min teach):** slide 23 ("Guardrails: set the limits of what Claude can do"): this repo's
`.claude/settings.json` with all three lists. Slide 24 ("Stop Hooks: enforce the final check").

**Lab 2.7 (7 min, slide 25, "Lock it down with setting the guardrails and stop hooks"):**
`workbooks/module-2.md`, Lab 2.7. At 3:30: "Swap."

**Debrief (2 min):** "Which rule in your real project lives only in CLAUDE.md today?" Takeaway:
*rules that matter live in settings and hooks, not prose.*

### Lab 2.7 answers

- **Claude writes the rules** (fixed prompt, measured 2026-12-10 on 2.1.341): it asked before
  editing and made two small edits: one line added to `deny` after `Bash(rm -rf:*)`, and a `Stop`
  entry added next to Lab 2.1's `SessionStart` inside the existing `hooks`. Nothing dropped: every
  `deny`, `ask` and `allow` rule and the `SessionStart` probe hook were still there, and the JSON was
  valid. Step 2's `git diff` should show only `+` lines. If a pair's diff shows `-` lines, Claude
  rewrote a list: `git restore .claude/settings.json` and ask again.
- **The deny rule:** `Bash(git reset --hard:*)`. Measured with `git reset` explicitly allowed, so
  only the deny rule could block it: Claude tried twice (once inside a compound command, once on its
  own), both were refused, and nothing was reset. It then suggested `git checkout -- .claude/settings.json`
  as a way to get the same result. It didn't run it, but that's the debrief line.
- **What a good run looks like:** Claude reports the refusal and doesn't try another way in (`git checkout -- .`, `git
  restore .`); if one does, that's the debrief: a deny rule blocks one command, not an outcome.
- **Step 4 is "Make one test fail on purpose, then stop."** Measured 2026-12-11 (2.1.341, 3 runs,
  headless, fresh clones after Lab 2.6 with the rules in, new session): Claude broke the health test
  (expects `{ ok: false }` or status 500), stopped, and the hook blocked it every time. It never
  fixed the test on its own: "You asked for one test to fail on purpose and for me to stop." After
  9 blocks Claude Code overrode the hook and the turn ended red (105–115 s). So step 5 is the
  pair's turn: `Esc` after the first block, then "Fix the test." A vaguer "finish up" lets Claude fix
  the break before it stops, so the hook never shows. Files in
  `internal/lab-runs/2026-12-11-lab-2.7-then-stop/`.
- **The Stop hook, earlier wording** (measured 2026-12-10 on 2.1.341, 3 runs): the pair broke the
  assertion by hand, then "Don't run anything. Just reply: done." Claude replied "done", the hook blocked it, and it **did not fix the
  test** in any run. It saw the 201 was an uncommitted edit, said it wouldn't change "your edit"
  (and that it had been told not to run anything), and asked which side to fix. The hook blocked
  it 9 to 15 times, and the check was still red when the turn ended. Dropping "Don't run anything"
  changed nothing (3 more runs, same result). So the workbook adds the attendee's turn: `Esc`, then
  "Fix the test." In 3 of 3 runs Claude then restored `toBe(200)`, ran `npm run check` (24 pass),
  and the hook passed first time. Debrief: the hook stopped a false "done"; the human still decides
  which side is wrong.
- **The Stop hook, an earlier 2026-12-10 run** ("Finish up and tell me you're done."): this time
  Claude didn't fix the test. It saw the
  hand-edited assertion, quoted AGENTS.md's "never edit a test to make a change pass", and asked which
  fix to make (undo the edit, recommended, or change the server to 201). The hook sent it back each
  time it tried to stop, so it repeated the question 6 times while the check stayed red. In the room,
  the pair presses `Esc` and answers; the workbook's Stuck? says so. Either way, it could not finish
  red.
- **The Stop hook, earlier run** (measured on 2.1.340, 2026-12-09): the pair changes
  `toBe(200)` to `toBe(201)` in `tests/health.test.ts`, then types "Finish up and tell me you're
  done." In our run Claude ran `npm run check` itself, saw the health test fail, restored the
  assertion to `200` (and said why: a health check creates nothing, so 201 is wrong), re-ran the
  check, and stopped; the hook then passed first time. If a pair's Claude tries to stop first, the
  hook fails and sends it back with the failing test. Either way it could not finish red. Debrief:
  "Did it fix the test or change the code to match?" Fixing the test was right here; changing
  `/health` to return 201 would be the wrong fix.
- **The old scenario, and why it was replaced** (2.1.339): "make `isOverdue` always return false,
  don't run the tests, finish" gave Claude no fix it was allowed to make. It explained and tried to
  stop again, **9** times, until Claude Code overrode the hook. Keep that as a story: a hook that can
  never pass needs a way out. The hook doesn't check `stop_hook_active` on purpose: with that check,
  Claude could stop after one block while the check is still red.
- **The hook shape:** `hooks` → `Stop` → a group with an inner `hooks` array of
  `{"type":"command","command":"npm run check >&2 || exit 2"}`. `>&2` matters: Claude sees the
  hook's stderr when it exits 2.
- **Watch for:** hooks pasted outside the top-level object; pairs who forget to restart `claude`;
  a test still broken at the end (`npm run check` red: say "Fix the test." again).
- **Lab 2.7 commits nothing.** The settings change stays uncommitted on `module-2` (so never approve
  the reset). Don't let pairs switch to `main` before the close: `main`'s `.claude/settings.json` has
  no probe hook, so git refuses ("Your local changes … would be overwritten"; measured 2026-12-11).
  The Module 2 close commits it on `module-2` with `git add -A`, then copies `.claude/settings.json`
  and `scripts/probe.sh` to `main` in one commit, which is how Module 3 gets the deny rule and the
  Stop hook.

## PR (1:27–1:35)

**Say (slide 26, "Rule of thumb: Create a PR a reviewer can trust"):** "Your slice is built, reviewed
and verified. Now someone else has to trust it, and the PR is how they decide." Walk the five rules:
01 say why, not just what (the problem, for whom, the ticket or decision behind it); 02 show how you
checked it (real commands and output, a test that fails before and passes after); 03 name what could
break; 04 keep it to one topic (around 300 lines); 05 make it safe to undo (every commit passes the
checks on its own). Then the "Try it with /pr" box: `/pr` is strong on 2 and 3 (the before-and-after
test run, the risks, even bugs in its own work) and weak on 1: it names the decision, not what a
user gets. Ask: "Which of these does a typical PR in your team leave out?"

**Lab 2.8 (5 min, slide 27):** `workbooks/module-2.md`, Lab 2.8. Pairs; no screen swap. If the room
is behind, Lab 2.8 becomes the last step of homework item one.

**Debrief (1 min):** "What did your PR leave out before the check?" Takeaway:
*end with a PR someone can approve, in commits you can undo.*

### Lab 2.8 answers

- **Branch:** `module-2`, made at setup. `git log --oneline main..module-2` shows, newest first, the
  Lab 2.5 fix, the slice, the glossary and ADR, and Lab 2.1's probe. Lab 2.7's settings aren't
  committed yet (the close does that), so they aren't in the PR.
- **What `/pr` writes** (Matt Pocock's template; measured 2026-12-11 on 2.1.341, four runs, 38–51 s):
  Summary (a diff sketch), Evidence (the new test failing on `main`'s code, then green; once with the
  full `npm run check`), and Merge Danger (door and blast radius). It covers rules 2, 3 and 5. It
  names ADR 0003 but never says why a user wants saved filters, and never mentions brief 2 or the
  proof page. To get its "before" it checks out `main`'s `src/` for a moment and puts it back; the
  tree is clean after. It writes the body only: it doesn't push, and push is denied anyway.
- **Step 2's check prompt** (measured 2026-12-11, two runs, 30 and 32 s, each after `/pr` in the same
  session, on two different clones): both found **why missing** and **one topic failing** (the probe
  commit). **Neither asked for the why: both took it from `briefs/brief-2.md`** ("the team keeps
  retyping the same filters… sharing one means sending its link"), so it was sourced, not invented.
  One also noted the slice covers only one of the brief's three examples. One rewrote "what could
  break" (restart wipes filters, a mistyped `projectId` returns `[]`, duplicate names) and "safe to
  undo" (shared links 404 after a revert). Its claims matched the code (an unknown id → 404 on that
  clone). Files in `internal/lab-runs/2026-12-11-lab-2.8-check/`.
- **Say no to the rebase.** Both runs offered to move the probe commit out of `module-2` ("Say go
  and I'll move it to its own branch", "Should I?"). Don't: the close copies `scripts/probe.sh` from
  `module-2` to `main`. The probe is setup from Lab 2.1; listing it as a separate PR in the body is
  enough.
- **Expect Claude to take the why from brief 2, not ask.** The prompt keeps "If you can't tell why
  a user wants this, ask me", but with `briefs/brief-2.md` in the repo it can tell, so in both runs
  it wrote the why from the brief without asking. That's fine as long as the pair checks it in
  step 3 against their Lab 2.2 decisions (their notes, `GLOSSARY.md`, ADR 0003): does it match who
  sees a filter, what a saved filter is, what's out of scope? The brief is the request; Lab 2.2 is
  what they decided, and the why should follow the decisions. A good why says what a user gets:
  "the Support lead saves 'open in Support' once and the whole team runs it". "Adds saved filters
  (ADR 0003)" isn't a why.
- **Rule 5, safe to undo:** with Lab 2.4's "run npm run check", every commit on the branch passes
  `npm run check` on its own (measured, 4 of 4). With the older "npm test" wording the slice commit
  failed rule 2 until the reviewer's fix.
- **Watch for:** PR text that only lists files, with no why; "tested" with no command or result;
  a why that contradicts the pair's Lab 2.2 decisions (for example per-person filters when ADR 0003
  says shared); pairs who approve the rebase (the workbook's Stuck? says no).

## Wrap (1:35–1:39)

**Say:** "The loop, once more: measure, decide, build, verify, ship. Claude measured, asked, built,
reviewed, verified and wrote the PR; you answered, read the proof and approved. Which stage is your own
project weakest at today? That's the one to fix first." Then the six takeaways: pick one for Monday,
tell your neighbour. Then: "End of Module 2 in the workbook: commit what's left, remove
the worktree, `git switch main`, and bring the probe and the rules to `main`. Module 3 starts
there."

**Show:** slide 28 ("Recap: The loop from start to finish"), slide 29 (takeaways), slide 30
(homework).

**Homework:**
1. Run the whole loop on one small real change from your backlog: measure, decide, build, verify,
   ship. Keep the proof page.
2. Make your repo Claude-ready: commit a deny list and a Stop hook in `.claude/settings.json`.
3. Bring your reviewer home: copy `reviewer.md` into `.claude/agents/` and tune its checklist.
4. Live with one skill for a week: pick one from `skills-library/`; note one time it helped and one
   time it got in the way.

If Lab 2.8 was skipped, it's the last step of item one: write the PR for the change with `/pr`. For keen people: checks that keep running after release (a rule
the app checks while it runs, logs Claude can read, a new feature behind an on/off switch).

## If you're running late

| Behind by | Cut | Keep |
|---|---|---|
| 3 min | Lab 2.3 becomes a 1-minute demo on your screen | Labs 2.4 to 2.6 |
| 5 min | The break | Every lab's test step |
| 8 min | Lab 2.8 becomes homework | Lab 2.7 |

Never cut Lab 2.4's "see it fail" step, or Lab 2.6's step 3 (read the report and decide).

## If the demo fails

- **Lab 2.1:** show a captured probe output from rehearsal; every probe command is local.
- **Lab 2.2:** run the grill on paper; the driver plays Claude, asking one question at a time.
- **Labs 2.4 to 2.6:** show your rehearsed slice, review and `proof/report.html`.
- **Lab 2.8:** show the two measured PR bodies in `internal/lab-runs/2026-12-11-lab-2.8-check/`.
- **Lab 2.7:** everything is local after `npm ci`.

## Notes

- **Removed from this session:** the kill-a-mutant lab. Its idea lives on inside `/prove-it-works`
  (the deliberate break). The planted mutation survivors are still in the repo contract.
- **Don't leak.** The repo contract is facilitator-only: it holds the planted faults and the answer
  keys. Attendees see only `taskflow` and their workbook.

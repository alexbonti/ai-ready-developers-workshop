# Session 2 — The loop and measurement (runbook)

**50 min · 3 parts · pairs and trios · Claude Code**

This is your script for the session. Attendees never see it.

- **Deck:** the Module 2 Claude Slides deck (19 slides).
- **Attendee labs:** `workbooks/module-2.md`, one page: labs 2.1, 2.2 and 2.3, plus 2.4 (optional),
  then the cards.
- **Answers:** under each lab below. Repo facts come from the repo contract (facilitator-only).

**The story of the session:** every piece of work goes through the same seven steps: **measure,
grill, pin the language, prototype, build test-first, prove it, commit with approval.** Claude does
the typing; you keep the decisions. Today covers the three steps people skip: measure before you
trust, decide before you build, and prove it after you build.

## By the end they can…

1. **Measure, never read:** run a probe at session start that reports dirty files, branches, stashes
   and services, and says what it could not check.
2. **Grill the plan and pin the language:** settle decisions one question at a time, put terms in a
   glossary and decisions in ADRs, and cut tickets that each fit one session.
3. **Prove it:** agree where to test before writing tests, get one command to go red before
   debugging, and show a test catches a bug added on purpose. Keep the rules that matter in settings
   and hooks.

## Before the room

| What | Detail |
|---|---|
| Attendee setup | Same clone as Session 1: `taskflow` on `main`, clean, 24 tests green, `../notes` next to it. Setup is at the top of `workbooks/module-1.md`. |
| Your laptop | Clean `taskflow`, Claude Code signed in. Write a probe once and wire it to `SessionStart` (keep this demo copy out of the attendee repo). |
| Rehearse | On a `/tmp` copy, run the `isOverdue` `<` → `<=` mutation once and confirm 24/24 stays green, so you can show a surviving mutant live. |
| Print | `workbooks/module-2.md` (labs and cards 2.1–2.3), one exit card each. |

## Timing

| Time | Min | Part | What happens |
|---|---|---|---|
| 0:00–0:04 | 4 | Recap | One win, one fail from homework · the loop at a glance |
| 0:04–0:16 | 12 | 1. Measure, never read | Teach 2 · poll 1 · **Lab 2.1** 7 · debrief 2 |
| 0:16–0:29 | 13 | 2. Grill the plan, pin the language | Teach 2 · **Lab 2.2** 8 · debrief 3 |
| 0:29–0:45 | 16 | 3. Prove it | Teach 6 · **Lab 2.3** 7 · debrief 3 |
| 0:45–0:50 | 5 | Guardrails and wrap | Commits with approval, homework, exit ticket |

Hands-on: 22 minutes.

## Recap (0:00–0:04)

**Say:** "One win, one fail from the homework: a good prompt, a skill, your context %. Then the map
for today: seven steps, every time. Claude looks things up, types and proposes; you decide, approve
and push. Step one comes first on purpose: you measure before you plan."

**Do:** pairs share for 2 minutes; put two fails on the board. Show the loop slide.

## Part 1 — Measure, never read (0:04–0:16)

**Say:** "If a command can answer it, don't take it from prose: not a handoff, a memory file or a
ticket comment. Each claim was true when someone wrote it; then the world moved. In one audit of
forty notes, thirty of a hundred and twenty checkable claims were already false. And the obvious
one-liner is often wrong too: `git log @{u}..HEAD` only sees the branch you're on."

**Show:** the three-numbers slide, then the probe slide. Run the poll "Is this branch pushed?"
(45 s; answers in the speaker notes). Then show your rehearsed hook:

```bash
cat .claude/settings.json      # hooks.SessionStart → bash scripts/probe.sh (your demo copy)
```

Hook shape: `hooks` → `SessionStart` → a group with an inner `hooks` array of
`{"type":"command","command":...}`; plain stdout with exit 0 is added to Claude's context. Checked
against the Claude Code hooks docs, December 2026; check it on your installed version. Fallback that
works anywhere: run the script by hand at the start of the session.

**Lab 2.1 (7 min):** `workbooks/module-2.md`, Lab 2.1. Pairs.

**Debrief (2 min):** "What did your first version say about push state?" Expected: "0 unpushed",
which is wrong. Takeaway: *silence must never look like green.*

**If it goes wrong:** hooks unfamiliar or blocked? Run the script by hand at session start. The habit
matters more than the wiring.

### Lab 2.1 answers

- **Why the first probe lies.** Attendee clones have `origin`, but `wip/probe-demo` is on no remote,
  and the probe doesn't fetch. A good probe flags the branch as unpushed and says "could not check:
  remote may be stale". A weak one prints "nothing unpushed". (In a copy with no remote at all, it
  should say "could not check push state: no remote configured".)
- **A good probe uses:**
  - `git status --porcelain` for dirty and untracked files;
  - `git for-each-ref refs/heads`, then `git branch -r --contains <tip>` for each branch, plus
    `git remote` (no remote: "could not check: no remote configured"; with one: "not fetched:
    remote may be stale");
  - `git stash list` for stashes;
  - `lsof -i :4310` or `ss -ltn` for the port, and if neither tool exists, it says so.
- **It should find all four pieces of mess:** the untracked `notes.txt`, `wip/probe-demo` on no
  remote, the stash, and the server on 4310.
- **The trap from the deck:** `git log @{u}..HEAD` compares only the checked-out branch with its
  upstream, so `wip/probe-demo` is invisible to it.
- **Debrief questions and what you want to hear:**
  1. "What did your first version report for push state?" Usually "0 unpushed", or nothing.
  2. "Which line of your notes or handoffs would you replace with a command?" Any "tests pass",
     "branch is pushed" or "server is running" line.
  3. "Why does `git log @{u}..HEAD` miss work on other branches?" It only checks the current branch
     against its upstream.
- **Finished-early task:** with a bare repo added as a second remote and one branch pushed, the probe
  should tell pushed and local-only branches apart.
- **Watch for:**
  - probes that print nothing when a check fails;
  - pairs who skip step 1: with no mess, every probe looks correct;
  - hooks pasted outside the top-level object. The workbook gives them the `node -e "JSON.parse(…)"`
    check; make them run it.

## Part 2 — Grill the plan, pin the language (0:16–0:29)

**Say:** "Most bad output is a decision nobody made, so the model made it for you. `briefs/brief-2.md`
is saved filters: per user or per team? stored where? applied how? Grill one question at a time.
Claude looks facts up itself and asks you only for decisions. New words go in a glossary so 'filter'
means one thing; real decisions become ADRs. Then cut tickets small enough that each fits one
session."

**Show:** the grill-and-pin slide. Open `GLOSSARY.md` and show the ambiguous term; open one ADR.

**Lab 2.2 (8 min):** `workbooks/module-2.md`, Lab 2.2. Trios: product owner, griller, scribe. They
keep `../notes/spec.md` for Session 3. Call the time marks out loud: 0:30 grill, 6:00 tickets, 7:00
make them checkable, 7:30 swap.

**Debrief (3 min):** "Which decision would Claude have made differently from you?" Takeaway: *decide
before you build; the words are part of the decision.*

### Lab 2.2 answers

**The six unclear points in `briefs/brief-2.md`:**

| Unclear point | A good answer | What it decides |
|---|---|---|
| Per user or per team? | Pick one for v1, and say why in one line | Ownership, permissions, test data |
| Where is it stored? | In the in-memory store, so filters reset on restart (ADR 0001) | **Out of scope:** keeping filters after a restart is left out on purpose; it's not a bug |
| Named and unique? | Yes; unique within its owner (user or team); renaming is out of scope | Validation rules and error cases |
| Shareable? | Visible to the team is enough; no share links | An out-of-scope item that removes a whole ticket |
| How is it applied? | A query parameter like `GET /tasks?savedFilterId=`, not on the client | Tests that call the API, not the UI |
| Points at a deleted project? | Pick one: an empty list or an error; write it under Acceptance | Error behavior, and the test that pins it |

- **A typical ticket split:** (1) filter model and validation; (2) storage and endpoints, blocked by
  1; (3) apply on load, plus tests, blocked by 2. Groups that land on this shape are fine, as long as
  the decisions and blockers are their own. The "blocked by" chain is the merge order, and that's
  what Session 3 builds on.
- **Debrief questions and what you want to hear:**
  1. "Which question changed the design?" Usually per user vs. per team, or how it's applied.
  2. "Which answer was 'not specified'? Did it become an open question or out of scope?" Either is
     fine; silently picking one is not.
  3. "Where would an agent have decided for you?" Storage, uniqueness, and the deleted-project case.
- **What bad looks like:**
  - ten questions asked at once and answered in one breath;
  - the product owner saying "whatever you think" three times;
  - a spec that is just a feature list;
  - three tickets that all say "done when it works";
  - no out-of-scope items, no blockers;
  - tickets that each need the whole system loaded into Claude's window.
- **If a group stalls:** "Not specified" is an answer, not a failure. The failure is a product owner
  quietly making things up. And if the griller asks two questions in one turn, the second gets a
  worse answer.
- **Groups of two:** the product owner also writes. At 6:00 the griller reads the answers back to
  check the spec matches what was said.
- **Don't give away Part 3.** If a group's filter touches due dates, the `isOverdue` boundary may come
  up. Lab 2.3 sits right next to it, so don't discuss it here.

## Part 3 — Prove it (0:29–0:45)

**Say:** "Three habits. First, agree where you'll test before writing tests, then build one thin
slice per red-green cycle. No tests tied to the implementation, no tests that check a value against
itself, no 'all the models, then all the routes'. Second, debugging: no theory until one command
goes red on this bug: a failing test, curl, a snapshot diff, a headless script, bisect. Third,
proving: when Claude says 'tested', break the code on purpose and see which test goes red. A green
919-test suite once hid two tests that survived their mutants."

**Show:** the seams, debugging-ladder and mutation slides. Then live, on a `/tmp` copy:

```bash
sed -i 's/< now.getTime()/<= now.getTime()/' src/domain/date.ts
npm test                     # still 24 passed: the mutant survives
git restore src/
```

**Lab 2.3 (7 min):** `workbooks/module-2.md`, Lab 2.3. Pairs; call "swap" at 3:30.

**Debrief (3 min):** "How many of your mutants survived?" Expected: all of them, on the first try.
Point at the archive sweep: an untested endpoint and the timezone bug sit right behind the overdue
boundary. Takeaway: *"tested" means a mutant went red.*

**If it goes wrong:** model slow? Pairs write the test by hand; the mutation and the run need no
model.

### Lab 2.3 answers

**Every mutation in the lab's table survives.** Verified on `main`: the suite stays 24/24 green. The
repo contract (facilitator-only) lists them under *Mutation survivors*.

| Target | Why it survives | A test that kills it |
|---|---|---|
| Overdue check, `<` → `<=` | No test sits on the boundary | `now` exactly at `dueDate T00:00:00Z` |
| Archive sweep, delete `task.archivedAt === null &&` | `POST /archive/run` has no test at all | Archive one overdue task, run `POST /archive/run`, expect `archived: 0` for it |
| Title length, `>` → `>=` | The route has its own inline check, and nothing tests 120 vs. 121 characters | A 120-character title is accepted |
| Empty title → `false` | Nothing tests a blank title; `validateTaskTitle` exists but is never called | A blank title returns 400 |

- **The date bug.** The overdue check also hides the timezone bug (fault 1 in the repo contract): a
  task due *today* becomes overdue at 00:00 UTC, not at the end of the local day. A boundary test is
  the natural place to find it, and a good moment to point at ADR 0002 (due dates are local calendar
  days). It only shows after UTC midnight on the due date; set `TZ` if you demo right after midnight.
- **The archive sweep** is the stretch target: the test it needs also closes an untested path
  (fault 3).
- **Title checks:** the unused `validateTaskTitle` is fault 2.
- **Hint to give stuck pairs:** test the edge, not the middle. For `isOverdue`, the interesting cases
  are "due today" and "due at the exact moment", not 2020 and 2999.
- **Debrief questions and what you want to hear:**
  1. "How many survived before you wrote a test?" All of them.
  2. "Did reading the tests tell you they were weak?" No; you only find out by breaking the code.
  3. "Where would you run this on your own repo first?" A guard or comparison on a money, date or
     permission path.
- **Watch for:**
  - pairs letting Claude make the mutation and the test together. The human makes the mutation, so
    they know the test is honest;
  - pairs leaving a mutant in `src/`: check `git diff src/` is empty before they move on;
  - tests that pass both ways. They test nothing.

## Lab 2.4 — Split the dump (optional)

Not on the clock. Run it only if the room is ahead, or set it as homework. Steps are in
`workbooks/module-2.md`, Lab 2.4.

### Lab 2.4 answers

**The three concerns match the patch exactly:**

| Commit | Files | What it holds |
|---|---|---|
| 1 | `src/domain/import.ts` | CSV parsing, row validation, `ImportPlan` |
| 2 | `src/routes/import.ts` + `src/server.ts` wiring | `POST /imports` dry-run and apply |
| 3 | `tests/import.test.ts` | Tests for both |

- Messages use the conventional commit format, one concern each.
- The PR body states the feature from `briefs/brief-3.md`, the risk, and the checks actually run
  (`npm test`, `npm run typecheck`, `npm run check:rules`, or `npm run check`).
- Each commit passes the checks on its own (verified), so the history is bisectable: `git bisect` can
  test any commit and get a meaningful result.
- **The revert answer.** Reverting only commit 2 (the route) does **not** work cleanly:
  `tests/import.test.ts` imports `src/routes/import.ts`, so typecheck fails. Revert the tests, then
  the route, newest first:

  ```bash
  git revert HEAD HEAD~1
  ```

  The checks stay green, and the parser survives without its route. If a pair says "revert the
  route, the tests survive", they haven't checked what the tests import. Have them run it.
- **Debrief questions and what you want to hear:**
  1. "If the dry-run endpoint broke in production, which commit would you revert, and what would
     survive?" Commits 3 and 2, newest first; the parser survives.
  2. "Three commits of 100–150 lines, or one of 400?" Three: each can be read and undone on its own.
  3. "What makes a commit bisectable?" It builds and passes the checks on its own.
- **What bad looks like:**
  - one commit titled "feat: csv import" holding the whole patch;
  - a PR body that says "see diff";
  - review comments only about formatting;
  - three commits where the middle one doesn't build;
  - commits split by file order instead of by concern, for example domain and route in one commit,
    tests in another.
- **Watch for:**
  - pairs applying the patch on a repo that already has changes. Stop them: `git status --porcelain`,
    then `git stash -u`, then try again;
  - pairs who commit before staging by concern. Show `git reset --soft HEAD~1` once: it undoes the
    last commit and keeps the changes.

## Guardrails and wrap (0:45–0:50)

**Say:** "Step seven: commit with approval. Rules that matter live in settings and hooks, not prose:
`git push` set to ask, commit only after you say yes, small conventional commits, fetch before you
amend, comments only for the subtle stuff. And each commit should be safe to undo on its own.
Homework: a probe on a real repo, one mutated suite, and bring a feature too big for one session."

**Show:** the guardrails slide, then "Each commit should be safe to undo". Point at the `deny` list in
`.claude/settings.json` (`git push`, `rm -rf`, reading `.env`).

**Exit ticket:** "What's one automatic rule you'll add to your repo this week, and what mistake does
it make impossible?"

**Homework:**
1. Add a `SessionStart` probe to one real repo, including what it can't check (20 min).
2. Mutate one function in a real test suite; bring the number of survivors (20 min).
3. Bring a feature too big for one session, plus today's spec and tickets. Session 3 maps it.

## If you're running late

| Behind by | Cut | Keep |
|---|---|---|
| 2 min | The pushed-branch poll; say the answer | Lab 2.1 |
| 3 min | The seams and debugging-ladder slides become one minute of talk | The mutation demo and Lab 2.3 |
| 5 min | The guardrails slide; the commit slide goes to homework | The exit ticket |

Lab 2.4 is optional: run it only if the room is ahead, or set it as homework.

Never cut the live surviving mutant, or the "could not check" line in the Lab 2.1 debrief.

## If the demo fails

- **Part 1:** show a captured probe output from rehearsal; every probe command is local.
- **Part 2:** run the grill on paper; one trio member plays Claude.
- **Part 3:** the mutation demo needs only npm and the local tests.

## Notes

- **Still available, no longer on the clock:** `fixtures/review-me.patch` (red-team review) and
  `fixtures/injected-note.md` (prompt injection) are unchanged and make good stretch material or a
  fourth-session topic.
- **Don't leak.** The repo contract is facilitator-only: it holds the planted faults and the answer
  keys. Attendees see only `taskflow` and their workbook.

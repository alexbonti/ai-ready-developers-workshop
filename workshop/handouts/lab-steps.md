# Lab steps

Nine short labs, three per session, plus one optional lab in Session 2. Each one follows the same
shape:

- **What you'll do** — one sentence.
- **Why** — the habit it builds.
- **Steps** — one action per step, commands in grey boxes you can copy.
- **You should see** — what a working step looks like, so you know you're on track.
- **Done when** — the checklist you'll be asked about in the debrief.

## Before your first lab (once)

1. Open a **bash** terminal: Terminal on macOS/Linux, **Git Bash** or WSL on Windows.
2. Get the repo, install, and check it is clean and green:

   ```bash
   git clone https://github.com/giatinhuynh/taskflow.git
   cd taskflow
   npm ci                 # a few audit warnings are normal; don't run npm audit fix
   git status --porcelain # should print nothing
   npm test               # should end with: Tests  24 passed (24)
   ```

   You're reading this file from the same repo: it's in `handouts/`. The agent is set up not to read
   that folder, so the labs stay a fair test. Run every command in these labs from the `taskflow`
   folder unless a step says otherwise.

3. Make a notes folder **next to** the repo, not inside it. Everything you write by hand (prompts,
   tables, review comments, plans) goes here, so the repo stays clean between labs:

   ```bash
   mkdir -p ../notes
   ```

**Between labs:** if `git status --porcelain` prints anything, reset with
`git restore . && git clean -fd` (this deletes new files inside the repo — your `../notes` are safe).
Anything you want to keep from inside the repo, copy to `../notes` first.

## Words used in these labs

| Word | Means |
|---|---|
| **diff** | The set of changes to the code. `git diff --stat` shows a one-line-per-file summary. |
| **gates** | The repo's checks: `npm test`, `npm run typecheck`, `npm run check:rules`. `npm run check` runs all three. "Green" = all pass. |
| **driver / navigator** | Driver types. Navigator reads, checks and says what's next. Swap halfway. |
| **concern** | One reason for a change. A good commit has exactly one. |
| **PR body** | The description a reviewer reads: what changed, why, how you checked it. You won't push anything during the labs, so you write it in `../notes`. |
| **context window** | Everything the agent can "see" in this conversation. It fills up; quality drops as it does. |
| **subagent** | A separate agent that does a side task and returns only the answer. |
| **skill** | A short file of steps (`.claude/skills/<name>/SKILL.md`) the agent loads by itself when your request matches its `description` line. |
| **hook** | A script that runs at a fixed moment (session start, before a commit) and can block the action when a check fails. |
| **guardrail** | A check a machine runs every time (a rule, a hook), instead of something people must remember. |
| **probe** | A script that reports the real state of the repo right now, including what it could not check. |
| **mutation** | A small bug you add on purpose (`<` becomes `<=`). If the tests stay green, the mutation "survived" and the tests miss it. |
| **one-way / two-way door** | A decision that is expensive to undo (data shape, public API) vs. one you can simply change later. |
| **feature map** | One file that plans work too big for one session: destination, decisions, open questions ("fog"), out of scope, tickets. |
| **frontier** | The open tickets whose blockers are all closed. That's what a session may pick up next. |
| **handoff** | A short note for a fresh agent session that points at the spec, decisions and commits instead of copying them. |
| **worktree** | A second folder checked out from the same git repo on its own branch, so two agents don't edit the same files. |
| **done-contract** | The last paragraph of a prompt that says exactly how the agent knows it is finished. |

---

## Session 1

### 1.1 Prompt makeover

**Time:** 6 min · **Who:** pairs, swap driver at 3:00 · **Hand in:** `../notes/prompt-v2.md`

**What you'll do.** Run a vague prompt, ask the agent which decisions it made on its own, and rewrite
the prompt until it makes none you'd reject.
**Why.** A strong agent's code usually works. The hidden cost of a vague prompt is the product
decisions it makes for you — and you only find them in review, or in production.

**Steps**

1. **Run the vague prompt as it is** (1:30). Use your own, or: *"Add search to the tasks endpoint."*
   Paste it at the top of `../notes/prompt-v2.md`, then into `claude`. Let it finish.
2. **Ask for its decisions** (1:00). In the same conversation:

   ```text
   List every decision you made in that change that my request did not specify. One line each.
   ```

   Copy the list into your notes.
3. **Mark each line** (1:00): **✓** you'd have chosen the same · **✗** you'd have chosen differently ·
   **?** you didn't know it was a decision. Write the totals: `v1: __ decisions, __ ✗, __ ?`.
4. **Rewrite the prompt** (1:30). Use the five parts from `handouts/prompt-template.md`: goal,
   context, constraints, examples, definition of done. Turn every ✗ and ? into a sentence, and add one
   sentence on *why* the change matters. Then reset:

   ```bash
   git restore . && git clean -fd
   ```

   Run the new prompt in a **new** `claude` session, so the first run doesn't influence it.
5. **Ask again and count** (0:30). Same question, same marks: `v2: __ decisions, __ ✗, __ ?`.
6. **Reset** so the next lab starts clean:

   ```bash
   git restore . && git clean -fd
   ```

**Done when**
- [ ] v2 has no ✗ left. (A few new ✓ details are fine.)
- [ ] Someone else could run your v2 and get the same behavior without asking you anything.
- [ ] You've written the one decision that surprised you most:
      *"The decision that surprised us most was … "*.

**Stuck?** Pick the three ✗ that matter most and put only those in v2. Short list from the agent? Ask
what it decided about empty input, archived tasks, and files it touched outside the route.
**Finished early?** Reset, open a new session, run *"Add sorting to the tasks endpoint."* and ask the
same question. Where did its answers come from? Write one line on what that tells you about the repo.

### 1.2 Your first skill

**Time:** 8 min · **Who:** pairs, swap driver at 4:00 · **Hand in:** `.claude/skills/<name>/SKILL.md`
(copied to `../notes/`) + one line in `../notes/skill.md`

**What you'll do.** Turn a prompt you keep retyping into a skill, then prove the agent loads it from
an ordinary request, without you typing its name.
**Why.** Anything you type three times should be saved once. A skill is that saved version, and it
only helps if it loads when you need it.

**Steps**

1. **Pick the prompt** (1 min). Something you've typed into an agent more than twice. Write it,
   unchanged, in `../notes/skill.md`. No idea? Use one of these:
   - *"Before you build anything, ask me one question at a time until every decision is made."*
   - *"Before you fix this bug, give me one command that reproduces it and goes red."*
   - *"Show me the plan before editing. One change per turn."*
2. **Write the description first** (2 min). Pick a short name and create the file:

   ```bash
   mkdir -p .claude/skills/<name>
   ```

   Copy the skeleton from inside the code block in `handouts/skill-template.md` into
   `.claude/skills/<name>/SKILL.md`. The `description:` line decides when the skill loads, so write
   it as *"Use when …"* in the words you'd actually type.
3. **Write the body** (1 min). Steps and rules only, no background. Add a stop condition. Keep it
   under 30 lines.
4. **Swap driver. Test it cold** (3 min). Quit `claude` and start it again — `/clear` is not enough
   when the skills folder is new. Type a normal request that should trigger the skill, **without**
   naming it. Watch whether the agent says it is using the skill.
5. **Fix the description** (1 min). If it didn't load, the description is almost always the reason.
   Rewrite it, restart, try again.
6. **Save it before you reset.** The next reset deletes new files in the repo, and you may want this
   skill again in lab 3.3:

   ```bash
   cp -r .claude/skills/<name> ../notes/
   ```

   In `../notes/skill.md`, write one line: *"It loaded when I typed: …"* or *"It did not load
   because …"*.

**You should see** the agent mention the skill by name before it starts, then follow your steps: it
asks the question, runs the check, or keeps the order you wrote.

**Done when**
- [ ] The skill loads from an everyday sentence that doesn't name it.
- [ ] Its steps change what the agent does.
- [ ] You can say what you changed in the description before it loaded.

**Stuck?** Go through the "Checks before you save it" list in `handouts/skill-template.md`. Skill never
loads at all? Check the path is exactly `.claude/skills/<name>/SKILL.md` and the front matter has both
`name` and `description`.
**Finished early?** Read one skill from a public collection (for example `mattpocock/skills` on
GitHub) before you run it. Mark one line you'd change for `taskflow`, change it, and say why.

### 1.3 Prune the agent file

**Time:** 6 min · **Who:** pairs, swap driver at 3:00 · **Hand in:** a shorter `AGENTS.md`

**What you'll do.** Cut this repo's 114-line `AGENTS.md` down to 80 lines or fewer, keeping only what
is true and useful, plus three gotchas.
**Why.** The agent reads this file at the start of every session and trusts it. Every line costs
context every session, and a wrong line costs you on every task.

**Steps**

1. **Test every command in it** (1 min). For each command `AGENTS.md` mentions, run it, or look for
   it in the `"scripts"` section of `package.json`. Mark each one that fails.

   ```bash
   wc -l AGENTS.md        # you should see: 114 AGENTS.md
   ```

   A command that doesn't exist fails with `npm error Missing script: "…"`.
2. **Mark the filler** (1 min). Mark every sentence that is generic advice ("write clean code") or
   simply not true in this repo.
3. **Ask the agent for gotchas** (2 min). In `claude`, paste:
   *"Read `AGENTS.md`, `package.json`, `scripts/check-rules.mjs` and both files in `docs/adr/`. List
   the rules a new contributor would miss, as gotchas. Do not edit yet."*
   Keep only the gotchas you can confirm yourself in those files.
4. **Rewrite** (2 min). Keep five sections: **commands** (as a table), **architecture map**,
   **conventions**, **gotchas**, **never do**. Delete everything else. The agent may draft the edit,
   but you read the diff line by line.
5. **Check the length.**

   ```bash
   wc -l AGENTS.md        # must be 80 or less
   ```

   Too long? Delete the least useful line and check again. Never delete a working command.
6. **Check it all still works.** Run each command left in the file, then:

   ```bash
   npm run check          # you should see: All rules passed, and 24 tests passing
   ```

**Done when**
- [ ] Every command in the file actually runs.
- [ ] No sentence would be equally true in any other repo.
- [ ] You can say how many lines you ended with and which commands you removed.

**Stuck?** Ask of each line: "Would this be true in any repo?" If yes, cut it.
**Finished early?** Add three permission rules to `.claude/settings.json` — one for read-only
commands, one for test runs, one that blocks network access — matching the
`permissions.allow` / `permissions.deny` format already in the file.

---

## Session 2

### 2.1 Write a probe

**Time:** 7 min · **Who:** pairs · **Hand in:** `scripts/probe.sh` *(new)*, its output from a fresh
session, and the line from its **Could not check** section, all copied to `../notes/probe.md`

**What you'll do.** Write a script that reports the real state of the repo — including what it could
not check — and run it automatically at the start of every agent session.
**Why.** Notes, handoffs and memory files were true when someone wrote them. A command tells you
what's true now. And a check that stays silent must never look like a pass.

**Steps**

1. **Make some mess** (1 min). The probe needs something to find:

   ```bash
   git switch -c wip/probe-demo
   git commit --allow-empty -m "wip: local only"
   git switch main
   echo "scratch" > notes.txt
   git stash push -u -m "probe demo" && echo "scratch" > notes.txt
   ```

   In a **second terminal**, in the same folder, start the server so something is listening:

   ```bash
   PORT=4310 npm run dev
   ```

   You should now have: a local-only branch, a stash, an untracked file, and a process on port 4310.
2. **Ask the agent for the probe** (3 min). Ask for `scripts/probe.sh` that prints:
   - dirty and untracked files,
   - every local branch, and whether each one exists on a remote,
   - stashes,
   - anything listening on port 4310,

   and ends with a **Could not check** section. Under 40 lines, no new dependencies. Run it:

   ```bash
   bash scripts/probe.sh
   ```

3. **Wire it to session start** (1 min). Add a `hooks` key to `.claude/settings.json`, next to the
   existing `permissions` key, inside the outer `{ }`:

   ```json
   "hooks": {
     "SessionStart": [
       { "hooks": [ { "type": "command", "command": "bash scripts/probe.sh" } ] }
     ]
   }
   ```

   Check the file is still valid JSON (no output = fine):

   ```bash
   node -e "JSON.parse(require('fs').readFileSync('.claude/settings.json'))"
   ```

4. **Prove it** (1 min). Quit `claude`, start a fresh session, and ask: *"What state is this repo
   in?"* Copy the answer and the probe output into `../notes/probe.md`.
5. **Clean up** (1 min). Stop the server in the second terminal with `Ctrl+C`, then:

   ```bash
   cp scripts/probe.sh ../notes/        # keep a copy if you like it
   git stash drop
   git branch -D wip/probe-demo
   rm notes.txt
   git restore .claude/settings.json && git clean -fd
   ```

**You should see** the agent answer from the probe's output (branch, stash, file, port), not from
guessing.

**Done when**
- [ ] The probe finds all four pieces of mess.
- [ ] It says `wip/probe-demo` is not on any remote, instead of staying quiet about it.
- [ ] Every check either prints a result or prints why it could not run.

**Stuck?** Run the probe with one piece of mess removed. If the output looks exactly as "clean" as
before, that check is silent when it should speak.
**Finished early?** Add a fake remote, push one branch, and check the probe tells pushed and
local-only branches apart:

```bash
git init --bare ../origin-test.git
git remote add test ../origin-test.git
git push test main
bash scripts/probe.sh
git remote remove test && rm -rf ../origin-test.git    # clean up
```

### 2.2 Grill to tickets

**Time:** 8 min · **Who:** groups of three — **product owner**, **griller**, **scribe** (in pairs, the
product owner also writes) · **Hand in:** a one-page spec + 3 tickets in `../notes/spec.md`

**What you'll do.** Interview the product owner about a vague feature request until the important
decisions are written down, then cut it into three tickets — all before anyone writes code.
**Why.** Every question you don't ask, the agent answers for you, silently. This lab makes those
decisions visible first.

**Steps**

1. **0:00–0:30 · Set up.** Pick roles. Everyone skims `briefs/brief-2.md` (saved filters) — don't
   solve it yet. The scribe opens `handouts/spec-template.md` and copies its headings into
   `../notes/spec.md`.
2. **0:30–6:00 · Grill.**
   - *Griller:* ask **one question at a time**. No lists, no "and also". Start with the decision that
     would be most expensive to get wrong.
   - *Product owner:* answer only from the brief. "Not specified" is a fine answer. If you make
     something up, say "I'm inventing" so it gets written down as an assumption.
   - *Scribe:* write each answer under its heading as soon as it's settled. Unanswered questions go
     under **Open questions**.
3. **6:00–7:00 · Cut three tickets.** Stop the grill, even mid-sentence. Each ticket gets: **Context**
   (what files and decisions it needs), **Change** (one line), **Acceptance**, **Blocked by**, **Out
   of scope**. Each one should be small enough to hand to an agent in one session without filling its
   context window.
4. **7:00–7:30 · Make them checkable.** Give each ticket 2–3 acceptance criteria that a test or a `curl`
   command could prove, a blocker (or "none"), and mark it a **one-way** or **two-way door**.
5. **7:30–8:00 · Swap.** Hand your spec to another group: could they start ticket 2 without asking you
   anything? If not, note what was missing.

**Done when**
- [ ] Every spec heading has at least one line, including two **Out of scope** items and a **Terms**
      line that defines "saved filter".
- [ ] Every acceptance criterion can be checked by a test or `curl`.
- [ ] Every ticket names a blocker or says "none".
- [ ] Another group could start ticket 2 from your spec alone.

**Keep `../notes/spec.md`** — Session 3 builds on these three tickets.
**Stuck?** "Not specified" is an answer, not a failure. The failure is a product owner quietly making
things up.
**Finished early?** Take ticket 1 to `claude` and ask: *"Restate these acceptance criteria as a test
list. Do not write code."* If the agent invents a criterion, your spec has a gap — write the missing
line.

### 2.3 Kill a mutant

**Time:** 7 min · **Who:** pairs, swap driver at 3:30 · **Hand in:** one line naming your mutation,
plus the new test, in `../notes/mutant.md`

**What you'll do.** Break the code on purpose, see whether the tests notice, and if they don't, write
the test that does.
**Why.** A green suite only proves something if breaking the code turns it red. "Tested" means a
deliberate bug went red.

**Pick one target.** Or any `if`, comparison or `&&` you like in `src/`.

| Target | File | Change this, by hand |
|---|---|---|
| Overdue check | `src/domain/date.ts` | in `isOverdue`, `<` → `<=` |
| Archive sweep | `src/routes/archive.ts` | delete `task.archivedAt === null &&` |
| Title length | `src/routes/tasks.ts` | `> MAX_TITLE_LENGTH` → `>= MAX_TITLE_LENGTH` |
| Empty title | `src/routes/tasks.ts` | the first `title.trim().length === 0` → `false` |

**Steps**

1. **Check your backup** (30 s). Both of these should print nothing, so `git restore .` gets you back:

   ```bash
   git status --porcelain
   git stash list
   ```

2. **Mutate** (1 min). Make **one** change from the table, by hand — not the agent. Check it:

   ```bash
   git diff src/          # you should see exactly one changed line
   ```

3. **Run** (30 s).

   ```bash
   npm test
   ```

   Write down in `../notes/mutant.md`: the mutation, and red or green. Red? Restore with
   `git restore src/` and pick another target.
4. **Green means the mutation survived** (4 min). Ask `claude`:
   *"This mutation survives the suite. Write the smallest test at a public seam that goes red with the
   mutation and green without it."*
   Prove it both ways:

   ```bash
   npm test               # with the mutation: the new test must fail
   git restore src/       # remove the mutation, keep the test
   npm test               # without it: everything passes
   ```

5. **Finish clean** (30 s).

   ```bash
   git diff src/          # must print nothing
   git status --short     # only your new or changed test file
   npm run check
   git diff tests/ > ../notes/mutant-test.diff
   ```

   (`git diff` doesn't show brand-new files — if the test is in a new file, copy that file to
   `../notes` instead.)

**Done when**
- [ ] The new test fails with the mutation and passes without it. (If it passes both ways, it tests
      nothing.)
- [ ] `git diff src/` is empty — no mutation left behind.
- [ ] You can say how many mutations you tried and how many survived.

**Stuck?** No model? Write the test yourself — the mutation and the run don't need one.
**Finished early?** Try a second target from the table. Before you run it, guess: red or green?

### 2.4 Split the dump (optional)

Run this if your group is ahead, or do it as homework.

**Time:** 6 min · **Who:** pairs, then swap screens with the pair next to you · **Hand in:** three
commits + `../notes/pr-body.md`

**What you'll do.** Take one big 417-line change an agent produced and turn it into three small
commits, one concern each, with a description a reviewer can act on.
**Why.** Small commits can be reviewed properly and undone one at a time. One giant commit can't.

**Steps**

1. **Look before you apply** (30 s):

   ```bash
   git status --porcelain     # must print nothing
   git apply --stat fixtures/agent-dump.patch
   ```

   You should see four files and `4 files changed, 417 insertions(+)`. Now apply it on a new branch:

   ```bash
   git switch -c split-dump
   git apply fixtures/agent-dump.patch
   git status --short
   ```

   You should see one modified file (`M src/server.ts`) and three new ones (`??`).
2. **Commit 1 — the CSV parser** (1 min):

   ```bash
   git add src/domain/import.ts
   git commit -m "feat(import): parse and validate CSV rows"
   ```

3. **Commit 2 — the route and its wiring** (1 min):

   ```bash
   git add src/routes/import.ts src/server.ts
   git commit -m "feat(import): add POST /imports dry-run and apply"
   ```

4. **Commit 3 — the tests** (1 min):

   ```bash
   git add tests/import.test.ts
   git commit -m "test(import): cover parse, apply, and error paths"
   npm run check
   ```

   You should see `git status` clean and `npm run check` passing.
5. **Write the PR body** (30 s) in `../notes/pr-body.md` using `handouts/pr-template.md`: what
   changed, why (`briefs/brief-3.md` has the reason), how you checked it, the risk, and how you would
   undo it. It is still big even split — name the follow-up PR you'd move part of it into.
6. **Swap and review** (2 min). On your neighbor's screen, run:

   ```bash
   git log --oneline -3
   ```

   Read their three commits and PR body with `handouts/review-checklist.md`. Leave two concrete
   comments (file, what's wrong, what to do).

**Done when**
- [ ] You can describe each commit in one sentence.
- [ ] `npm run check` passes.
- [ ] You can answer: "If the route broke in production, which commits would you revert, and in what
      order?" (Look at what `tests/import.test.ts` imports.)

**Stuck?** Stage by concern, not by file order. If one file holds two concerns, `git add -p` lets you
pick parts of it.
**Finished early?** Undo the three commits and rebuild them using only `git add -p`:

```bash
git reset HEAD~3     # keeps your changes, removes the commits
git add -N .         # lets git add -p see the three new files
git add -p           # y = take this piece, n = skip it
git status           # proves nothing was left behind
```

**Clean up:** `git switch main`.

---

## Session 3

**Bring with you:** `../notes/spec.md` from lab 2.2, and a feature from your own work that is too big
for one agent session. No feature? Use `briefs/brief-3.md` (CSV bulk import).

### 3.1 Map a feature

**Time:** 8 min · **Who:** groups of three — **owner** (knows the feature), **mapper** (writes),
**skeptic** (asks "decided, or fog?") · **Hand in:** `../notes/map.md` with one frontier ticket circled

**What you'll do.** Plan a feature that's too big for one session as a map of decision tickets, then
find the tickets a session could pick up next.
**Why.** One giant session drifts as its context window fills. A map lets each session pick one
ticket, resolve it, and stop.

**Steps**

1. **Set up** (before the clock). The mapper copies the skeleton from inside the code block in
   `handouts/map-template.md` into `../notes/map.md`. Use your own feature and your `spec.md`, or
   `briefs/brief-3.md`.
2. **Destination** (1 min). One or two lines: what is true when this is done, from the user's side.
3. **Decisions so far** (2 min). One line each, each linked to the ticket that holds the reasoning
   (`→ #3`). A line with no ticket is not decided yet: move it to **Fog**.
4. **Fog** (2 min). Every question nobody has answered. The skeptic's job is to push lines here.
5. **Out of scope** (1 min). At least two lines. This is what stops the build from wandering.
6. **Tickets and blockers** (1 min). One question per ticket. Mark which ticket blocks which.
7. **Find the frontier** (1 min). Circle (or bold) every open ticket whose blockers are all closed.
   That's what a session may pick up next. Everything else waits.

**Done when**
- [ ] The map has Destination, Decisions, Fog and Out of scope, plus a ticket list with blockers.
- [ ] Nothing in Decisions is missing a link.
- [ ] A teammate could open `map.md` cold, pick the circled ticket, and know what to decide without
      asking you.

**Stuck?** If you're writing code-shaped detail ("use a Map keyed by …"), you've left planning. The map
is done when nothing is left to decide, not when the design is complete.
**Finished early?** Write `../notes/HANDOFF.md` for a fresh session that will resolve the circled
ticket, using `handouts/handoff-template.md`: links, not copies, and the skills it should load.

### 3.2 Parallel tickets

**Time:** 7 min · **Who:** pairs — the driver writes the plan, the navigator questions the contract ·
**Hand in:** `../notes/parallel-plan.md` + one agent running in the background

**What you'll do.** Plan your three tickets so three agents could work on them at the same time
without colliding, then start one of them and walk away.
**Why.** Agents in parallel only save time if they never edit the same file. That is decided in the
plan, not fixed afterwards.

**Your tickets.** Use your three from lab 2.2, or these (*new* = the file doesn't exist yet):

| # | Ticket | Files it touches | Blocked by | Door |
|---|---|---|---|---|
| T1 | Filter model + in-memory store | `src/domain/filter.ts` *(new)*, `src/store/memory.ts` | none | one-way |
| T2 | `GET/POST/DELETE /filters`, and apply a filter on `GET /tasks?savedFilterId=` | `src/routes/filters.ts` *(new)*, `src/routes/tasks.ts`, `src/server.ts` | T1 | one-way |
| T3 | Tests for the agreed behavior + error responses (400/404) | `tests/filters.test.ts` *(new)*, `AGENTS.md` | none | two-way |

Before you start, check the repo is clean and has no extra worktrees:

```bash
git status --porcelain   # prints nothing
git worktree list        # one line
```

**Steps**

1. **Agree the contract first** (1 min). At the top of `../notes/parallel-plan.md`, write five lines
   that every ticket can rely on. Fill in the blanks. No agent starts until these exist:

   ```text
   Filter:  { id: string, name: string, query: ____ }
   Routes:  POST /filters -> ___ | GET /filters -> ___ | DELETE /filters/:id -> ___
   Apply:   GET /tasks?savedFilterId=<id> -> ___ ; unknown id -> ___
   Errors:  { error: { code, message } }
   Owners:  src/store/memory.ts -> T_ · src/routes/tasks.ts -> T_ · src/server.ts -> T_
   ```

2. **Give T1 its own folder** (2 min). In your plan, write one row per ticket:
   `ticket | branch | worktree | owner (agent or subagent) | files`. Then create T1's worktree, next
   to the repo, never inside it:

   ```bash
   git worktree add ../taskflow-t1 -b feat/filters-t1
   npm --prefix ../taskflow-t1 ci --offline
   ```

   The second line installs packages in the new folder (about 5 seconds, no internet needed).
   **Don't skip it** — without it, `npm run check` fails in that folder with `tsc` not found.
3. **Decide the merge order** (1 min). T2 needs T1's code, so build it on top of T1's branch:

   ```bash
   git worktree add ../taskflow-t2 -b feat/filters-t2 feat/filters-t1
   git worktree list      # you should see three lines: the repo, t1, t2
   ```

   In your plan, write the order as arrows: `T1 → T2 → T3`.
4. **Start one agent and walk away** (2 min). Go into T1's folder:

   ```bash
   cd ../taskflow-t1
   ```

   Write a prompt for T1 that ends with this **done-contract**:
   *"You are done when `npm run check` exits 0, you have changed only `src/domain/filter.ts` and
   `src/store/memory.ts`, and your last line is `DONE: <files you changed>`."*
   Then start it in the background:

   ```bash
   claude --bg "<your prompt>"
   claude agents          # lists background runs
   claude logs <id>       # shows what one is doing
   ```

   If your version rejects `--bg`: `claude -p "<your prompt>" > run.log 2>&1 &`
   Then `cd -` back to the main repo.
5. **Name the risk** (1 min). One sentence in your plan: what would make these tickets *not* safe to run
   in parallel?
6. **Note where things stand** (as you leave). Write down where the background run's log is and its
   first line of output.

**Done when**
- [ ] No file appears under two tickets in your plan.
- [ ] The merge order is written as arrows and never loops back.
- [ ] The background run has shown some progress, or printed `DONE:`.

**Stuck?** If two tickets need the same file, merge them into one ticket or run them one after the
other. Don't plan to "coordinate".
**Finished early?** Review the stack the way a reviewer would. This should show only T2's change:

```bash
git diff feat/filters-t1...feat/filters-t2
```

**Clean up** (after the debrief):

```bash
git worktree remove ../taskflow-t1
git worktree remove ../taskflow-t2
```

If git refuses because the agent left changes you don't need, add `--force`.

### 3.3 Skill and hook

**Time:** 6 min · **Who:** pairs — one writes the skill, one writes the hook, then swap and review ·
**Hand in:** a commit with both files + three proof lines in `../notes/pr-body.md`

**What you'll do.** Save a task you keep re-explaining as a **skill**, and enforce the part that must
never be skipped with a **hook** that blocks a bad commit.
**Why.** A skill teaches the agent what to do. A hook makes sure the part that matters happens every
time, whoever forgets.

**Steps**

1. **Branch:**

   ```bash
   git switch -c skill-and-hook
   ```

2. **Write the skill** (2 min). Either harden the skill you saved in lab 1.2:

   ```bash
   mkdir -p .claude/skills
   cp -r ../notes/<name> .claude/skills/
   ```

   …or create a new `.claude/skills/<name>/SKILL.md` (40 lines or fewer) from
   `handouts/skill-template.md`. No idea? Use this one:

   ```md
   ---
   name: taskflow-verify
   description: Run the three repo gates before a commit or PR and report pass/fail. Use when asked to verify, before commit, or before opening a PR.
   ---

   1. Run `npm run typecheck`.
   2. Run `npm run check:rules`.
   3. Run `npm test`.
   Stop at the first failure and report the file and line.
   Last line: `verify: PASS` or `verify: FAIL <which gate>`.
   ```

   The `description:` line is the trigger — it says what the skill does *and* when to use it. Either
   way, the skill must say exactly what it prints at the end. (This format is verified on Claude Code
   2.1.251. If your version ignores it, the same steps still work pasted as a normal prompt.)
3. **Write the hook** (2 min). This one blocks any commit that breaks the repo's rules:

   ```bash
   mkdir -p .githooks
   printf '#!/bin/sh\nnode scripts/check-rules.mjs || exit 1\n' > .githooks/pre-commit
   chmod +x .githooks/pre-commit
   git config core.hooksPath .githooks
   ```

   *Optional, Claude Code version* (verified on 2.1.251): add a `hooks` key to
   `.claude/settings.json` that runs your own guard script before every Bash command:

   ```json
   "hooks": { "PreToolUse": [ { "matcher": "Bash",
     "hooks": [ { "type": "command", "command": "node .claude/hooks/guard-commit.mjs" } ] } ] }
   ```

   `.claude/hooks/guard-commit.mjs` *(new, you write it)* reads the tool call as JSON on stdin and
   exits 2 to block. If the format differs in your version, keep the git hook and say so in the PR body.
4. **Prove both work** (1 min).
   - *Skill:* start a **new** `claude` session so it picks up the file, and ask for the task in plain
     words, without naming the skill. You should see it follow the skill's steps and end with the
     output the skill promises.
   - *Hook:* try to commit a rule-breaking line:

     ```bash
     echo "// TODO later" >> src/domain/task.ts
     git add -A
     git commit -m wip
     ```

     You should see `FAIL rule-4 every TODO has an owner (1 compliant, 1 bare)` and **no commit is
     made**. Undo it:

     ```bash
     git reset && git restore src/domain/task.ts
     ```

5. **Commit and write it up** (30 s):

   ```bash
   git add .claude/skills .githooks
   git commit -m "chore: add skill and pre-commit rules hook"
   ```

   In `../notes/pr-body.md` write three lines: `skill fired: <how you saw it>`,
   `hook blocked: <exit code + the message you saw>`, and `restore: <the command that undid the test
   change>`. Swap with your partner and review each other's with `handouts/review-checklist.md` — a
   skill is code: check the trigger, the steps, and the output it promises.

**Done when**
- [ ] The skill is 40 lines or fewer, has a clear trigger line, and says exactly what it prints at the end.
- [ ] The hook refused a bad commit with a message a person can understand.
- [ ] Your partner could repeat both proofs from your PR body alone.

**Stuck?** If the task needs judgment, it goes in the skill. If it must never be skipped, it goes in
the hook. Don't put the same instruction in both.
**Clean up** (to switch the hook off afterwards): `git config --unset core.hooksPath`, then
`git switch main`.

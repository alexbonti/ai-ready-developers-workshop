# Module 2 · Measure, decide, prove

Everything you need for Session 2 is on this page: three labs, one optional lab, and the cards. Work
top to bottom.

Today is about the three steps people skip: check the real state of the repo before you trust it,
settle the decisions before anyone builds, and prove the tests catch bugs after you build.

| Lab | Time |
|---|---|
| [2.1 Write a probe](#lab-21--write-a-probe) | 7 min |
| [2.2 Grill to tickets](#lab-22--grill-to-tickets) | 8 min |
| [2.3 Kill a mutant](#lab-23--kill-a-mutant) | 7 min |
| [2.4 Split the dump (optional)](#lab-24--split-the-dump-optional) | 6 min |

**Setup** is in [module-1.md](module-1.md), in this same folder. Use the same `taskflow` clone and
the same `../notes` folder.

**To undo all changes in the repo** (between labs, or when you get stuck):

```bash
git restore . && git clean -fd
```

## How every lab works

- You work in **pairs** (Lab 2.2 uses groups of three). One person types (the driver). The other
  reads, checks and says what's next (the navigator). Swap halfway.
- Each lab has the same parts: **What and why**, **Steps**, **Done when**, and **Stuck?**
- Run every command from the `taskflow` folder. Anything you write by hand goes in `../notes/`.
- The agent is set up not to read this folder, so the labs stay a fair test. Read them yourself.

---

## Lab 2.1 · Write a probe

**7 min · pairs · swap who types at 3:30**

### What and why

Notes, handoffs and memory files were true when someone wrote them. A command tells you what's true
now. In this lab you get Claude to write a **probe**: a script that reports the real state of the
repo, including what it could *not* check. Then you run it automatically at the start of every
session. A check that stays silent must never look like a pass.

### Steps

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

   You now have a local-only branch, a stash, an untracked file, and a process on port 4310.

2. **Ask Claude for the probe** (3 min). Start `claude` and ask for `scripts/probe.sh` that prints:
   - dirty and untracked files,
   - every local branch, and whether each one exists on a remote,
   - stashes,
   - anything listening on port 4310,

   and ends with a **Could not check** section. Under 40 lines, no new packages. Run it:

   ```bash
   bash scripts/probe.sh
   ```

3. **Run it at session start** (1 min). Open `.claude/settings.json`. Add a `hooks` key next to the
   `permissions` key, inside the outer `{ }` (put a comma after the `permissions` block):

   ```json
   "hooks": {
     "SessionStart": [
       { "hooks": [ { "type": "command", "command": "bash scripts/probe.sh" } ] }
     ]
   }
   ```

   Check the file is still valid JSON (no output means it's fine):

   ```bash
   node -e "JSON.parse(require('fs').readFileSync('.claude/settings.json'))"
   ```

4. **Prove it** (1 min). Quit `claude`, start it again, and ask:

   ```text
   What state is this repo in?
   ```

   Claude should answer from the probe's output (branch, stash, file, port), not by guessing. Copy
   its answer, the probe output, and the **Could not check** lines into `../notes/probe.md`.

5. **Clean up** (1 min). Stop the server in the second terminal with `Ctrl+C`, then:

   ```bash
   cp scripts/probe.sh ../notes/        # keep a copy
   git stash drop
   git branch -D wip/probe-demo
   rm notes.txt
   git restore .claude/settings.json && git clean -fd
   ```

### Done when

- [ ] The probe finds all four pieces of mess.
- [ ] It says `wip/probe-demo` is not on any remote, instead of staying quiet about it.
- [ ] Every check either prints a result or prints why it could not run.

### Stuck?

- Remove one piece of mess and run the probe again. If the output looks just as "clean" as before,
  that check is silent when it should speak.
- Finished early? Add a fake remote, push one branch, and check the probe tells pushed and
  local-only branches apart:

  ```bash
  git init --bare ../origin-test.git
  git remote add test ../origin-test.git
  git push test main
  bash scripts/probe.sh
  git remote remove test && rm -rf ../origin-test.git    # clean up
  ```

---

## Lab 2.2 · Grill to tickets

**8 min · groups of three: product owner, griller, scribe** (in a pair, the product owner also
writes)

### What and why

Every question you don't ask, Claude answers for you, quietly, in code. In this lab you **grill** a
vague feature request: ask the product owner one sharp question at a time until the important
decisions are written down. Then you cut it into three tickets. All of this happens before anyone
writes code.

The request is `briefs/brief-2.md` (saved filters). Keep your spec: Session 3 builds on it.

### Steps

1. **0:00–0:30 · Set up.** Pick roles. Everyone skims `briefs/brief-2.md`; don't solve it yet. The
   scribe copies the spec headings below into `../notes/spec.md`.

2. **0:30–6:00 · Grill.**
   - *Griller:* ask **one question at a time**. No lists, no "and also". Start with the decision that
     would cost the most to get wrong.
   - *Product owner:* answer only from the brief. "Not specified" is a fine answer. If you make
     something up, say "I'm inventing", so it gets written down as an assumption.
   - *Scribe:* write each answer under its heading as soon as it's settled. Unanswered questions go
     under **Open questions**.

3. **6:00–7:00 · Cut three tickets.** Stop the grill, even mid-sentence. Write three tickets below
   the spec, using the ticket fields below. Each ticket should be small enough to hand to Claude in
   one session without filling its context window.

4. **7:00–7:30 · Make them checkable.** Give each ticket:
   - 2–3 acceptance checks that a test or a `curl` command could prove,
   - a blocker, or "none",
   - a door: **one-way** if it's expensive to undo (a data shape, a public API), **two-way** if you
     can simply change it later.

5. **7:30–8:00 · Swap.** Hand your spec to another group. Could they start ticket 2 without asking
   you anything? If not, note what was missing.

### The spec headings

```markdown
# <Feature name>

## Problem
What hurts today, for whom, and how you know.

## Outcome
What is true after this ships. One or two sentences you could see or test.

## Terms
The words this feature needs, with one-line definitions. New words also go in GLOSSARY.md.

## Decisions
- Decision — reason — what we turned down. (A decision that outlives the feature becomes an ADR,
  like the files in docs/adr/.)

## In scope
Bullets.

## Out of scope
Bullets. List generously; this list stops the work from quietly growing.

## Open questions
Owner + deadline. If an open question blocks a ticket, the ticket is blocked.

## Acceptance
The checks that prove it works: commands, scenarios, what should happen.
```

### The ticket fields

```markdown
# <Ticket title>

Blocked by: <ticket numbers, or "none">
Door: one-way / two-way

## Context
What Claude needs to know to start: files, terms, decisions.

## Change
The smallest change that makes sense on its own. More than ~5 files? It's probably two tickets.

## Acceptance
- [ ] <scenario> → <expected result>
- [ ] npm run check is green

## Out of scope
What a reviewer should reject in this ticket.
```

### Done when

- [ ] Every spec heading has at least one line, including two **Out of scope** items and a **Terms**
      line that defines "saved filter".
- [ ] Every acceptance check can be proven by a test or `curl`.
- [ ] Every ticket names a blocker or says "none", and has a door.
- [ ] Another group could start ticket 2 from your spec alone.

### Stuck?

- "Not specified" is an answer, not a failure. The failure is a product owner quietly making things
  up.
- Griller asking two questions at once? The second one gets a worse answer. Ask one.
- Finished early? Take ticket 1 to `claude` and ask:

  ```text
  Restate these acceptance criteria as a test list. Do not write code.
  ```

  If Claude invents a check, your spec has a gap. Write the missing line.

---

## Lab 2.3 · Kill a mutant

**7 min · pairs · swap who types at 3:30**

### What and why

A green test suite only proves something if breaking the code turns it red. In this lab you add a
small bug on purpose (a **mutation**, like `<` becoming `<=`), run the tests, and see whether they
notice. If they stay green, the mutation "survived", and you write the test that catches it.
"Tested" means a bug you added on purpose went red.

**Pick one target**, or any `if`, comparison or `&&` you like in `src/`:

| Target | File | Change this, by hand |
|---|---|---|
| Overdue check | `src/domain/date.ts` | in `isOverdue`, `<` → `<=` |
| Archive sweep | `src/routes/archive.ts` | delete `task.archivedAt === null &&` |
| Title length | `src/routes/tasks.ts` | `> MAX_TITLE_LENGTH` → `>= MAX_TITLE_LENGTH` |
| Empty title | `src/routes/tasks.ts` | the first `title.trim().length === 0` → `false` |

### Steps

1. **Check your backup** (30 s). Both of these should print nothing, so `git restore .` gets you
   back:

   ```bash
   git status --porcelain
   git stash list
   ```

2. **Mutate** (1 min). Make **one** change from the table, by hand, not with Claude. Check it:

   ```bash
   git diff src/          # you should see exactly one changed line
   ```

3. **Run the tests** (30 s).

   ```bash
   npm test
   ```

   Write in `../notes/mutant.md`: the mutation, and red or green. Red? Undo it with
   `git restore src/` and pick another target.

4. **Green means it survived** (4 min). Start `claude` and type:

   ```text
   This mutation survives the suite. Write the smallest test at a public seam that goes red with the mutation and green without it.
   ```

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

   `git diff` doesn't show brand-new files. If the test is in a new file, copy that file to
   `../notes/` instead. Then undo before the next lab.

### Done when

- [ ] The new test fails with the mutation and passes without it. (If it passes both ways, it tests
      nothing.)
- [ ] `git diff src/` is empty: no mutation left behind.
- [ ] You can say how many mutations you tried and how many survived.

### Stuck?

- Claude slow or down? Write the test yourself. The mutation and the test run don't need Claude.
- Test the edge, not the middle: the interesting values sit right at the comparison.
- Finished early? Try a second target. Before you run the tests, guess: red or green?

---

## Lab 2.4 · Split the dump (optional)

**6 min · pairs, then swap screens with the pair next to you** · do it if your group is ahead, or as
homework

### What and why

Claude often hands you one big change. This one is 417 lines in one patch, mixing three
**concerns** (reasons for a change). You'll turn it into three small commits, one concern each, and
write the **PR body**: the description a reviewer reads first. Small commits can be reviewed properly
and undone one at a time. One giant commit can't.

### Steps

1. **Look before you apply** (30 s).

   ```bash
   git status --porcelain     # must print nothing
   git apply --stat fixtures/agent-dump.patch
   ```

   You should see four files and `4 files changed, 417 insertions(+)`. Apply it on a new branch:

   ```bash
   git switch -c split-dump
   git apply fixtures/agent-dump.patch
   git status --short
   ```

   You should see one changed file (`M src/server.ts`) and three new ones (`??`).

2. **Commit 1: the CSV parser** (1 min).

   ```bash
   git add src/domain/import.ts
   git commit -m "feat(import): parse and validate CSV rows"
   ```

3. **Commit 2: the route and its wiring** (1 min).

   ```bash
   git add src/routes/import.ts src/server.ts
   git commit -m "feat(import): add POST /imports dry-run and apply"
   ```

4. **Commit 3: the tests** (1 min).

   ```bash
   git add tests/import.test.ts
   git commit -m "test(import): cover parse, apply, and error paths"
   npm run check
   ```

   `git status` should be clean and `npm run check` should pass.

5. **Write the PR body** (30 s) in `../notes/pr-body.md`, using the template below. The reason for
   the feature is in `briefs/brief-3.md`. Even split into three, about 400 lines is a lot for one
   reviewer, so name the follow-up PR you'd move part of it into.

6. **Swap and review** (2 min). On your neighbor's screen, run:

   ```bash
   git log --oneline -3
   ```

   Read their three commits and their PR body with the review questions below. Leave two concrete
   comments: the file, what's wrong, and what to do.

7. **Clean up.**

   ```bash
   git switch main
   ```

### PR body template

```markdown
## What
One paragraph. What changes for the user, not which files changed.

## Why
The problem, and where it was asked for.

## How verified
Exact commands and what they printed:
- npm run check → green
- manual: <scenario> → <what happened>

## Scope
Touches: <paths>. Deliberately not touched: <paths>.

## Risk and rollback
- One-way door? yes/no (data, outside service, permissions, public API)
- Rollback: which commits to revert, in what order.

## Review notes
Where a reviewer should look hardest, and anything you're unsure about.
```

If a section is hard to fill in, the change isn't ready yet.

### Review questions

- **Correctness:** is there a test that would fail without this change? Does it cover the normal case
  and at least one edge case? Are errors handled where data comes in, not caught and ignored?
- **Scope:** does the diff match the "What"? No unrelated renames, refactors or formatting. Any new
  package has a reason.
- **Commits:** can you describe each one in one sentence? Does each one build on its own?
- **Safety:** no secrets in the diff; text from files or issues isn't followed as instructions.

Start each comment with a label, so the author knows what must change before merging:

```text
blocking:   wrong, unsafe, or can lose data
should-fix: scope, missing test, convention
nit:        style or naming; the author may ignore it
question:   I might be missing context
praise:     do more of this
```

A good comment names the file and line, says what goes wrong, and suggests the smallest fix.

### Done when

- [ ] You can describe each commit in one sentence.
- [ ] `npm run check` passes.
- [ ] No commit message says "update files" or "fix stuff".
- [ ] You can answer: "If the route broke in production, which commits would you revert, and in what
      order?" (Look at what `tests/import.test.ts` imports.)

### Stuck?

- Stage by concern, not by file order. If one file holds two concerns, `git add -p` shows it one
  piece at a time and lets you pick.
- Finished early? Undo the three commits and rebuild them using only `git add -p`:

  ```bash
  git reset HEAD~3     # keeps your changes, removes the commits
  git add -N .         # lets git add -p see the three new files
  git add -p           # y = take this piece, n = skip it
  git status           # proves nothing was left behind
  ```

---

## Cards

### 2.1 · Measure, never read

**Idea:** if a command can answer it, never take it from prose: not a handoff, a memory file or a
ticket comment. Each claim was true when written; then the world moved.

**Use it when:** starting a session, resuming work, or reading any note that describes state.

**Three moves:** run a probe at session start (dirty files, branches, stashes, services); make the
probe say what it could not check; when writing a note, write the command instead of the answer.

**Failure mode:** trusting the obvious one-liner. `git log @{u}..HEAD` only sees the checked-out
branch; `git branch -r --contains <sha>` is the honest check.

**Monday action:** add a `SessionStart` probe to one real repo.

### 2.2 · Grill the plan, pin the language

**Idea:** most bad output is an unresolved decision. Resolve decisions before code, and fix the words
so the model stops inventing synonyms.

**Use it when:** a request is ambiguous, or the same thing has three names in the codebase.

**Three moves:** grill one question at a time (Claude looks facts up, asks you only for decisions);
put new terms in a glossary and real decisions in ADRs; cut the spec into tickets that each fit one
session.

**Failure mode:** the model makes product decisions silently, in code.

**Monday action:** grill your next feature before any code and keep the spec.

### 2.3 · Prove it

**Idea:** a green suite proves nothing on its own. "Tested" means you broke the code and a test went
red.

**Use it when:** before you accept "done", and before you start debugging.

**Three moves:** agree the seams before tests and build one vertical slice per red → green cycle; for
bugs, no theory until one command goes red; mutate a guard and check a test catches it. Rules that
matter go in settings and hooks, not prose.

**Failure mode:** tests that check the recorded value instead of the real one, and survive every
mutant.

**Monday action:** mutate one function in your repo and count the survivors.

---

## Before you leave

- Keep `../notes/spec.md`. Session 3 starts from those three tickets.
- Open [module-1.md](module-1.md) and re-score the AI-ready checklist, Session 2 part. Tick a box only
  if you've done it in a real repo.

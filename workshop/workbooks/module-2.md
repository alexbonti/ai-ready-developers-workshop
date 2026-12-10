# Module 2 · Measure, decide, build, prove

Everything you need for Session 2 is on this page: eight labs, top to bottom.

Today one feature goes all the way round the loop: check the real state of the repo, grill the
request into decisions and pinned words, settle what the grill couldn't, build one slice test-first, review it, prove
it, lock the rules in, and ship it as small commits with a PR.

| Lab | Time |
|---|---|
| [2.1 Write and test a probe](#lab-21--write-and-test-a-probe) | 7 min |
| [2.2 Grill and have a glossary](#lab-22--grill-and-have-a-glossary) | 8 min |
| [2.3 Make a prototype to decide](#lab-23--make-a-prototype-to-decide) | 6 min |
| [2.4 Build one slice test-first](#lab-24--build-one-slice-test-first) | 8 min |
| [2.5 Build your reviewer](#lab-25--build-your-reviewer) | 6 min |
| [2.6 Send Claude to prove it](#lab-26--send-claude-to-prove-it) | 7 min |
| [2.7 Lock it down](#lab-27--lock-it-down) | 7 min |
| [2.8 Split a big patch then create PRs](#lab-28--split-a-big-patch-then-create-prs) | 6 min |

**Setup** is in [module-1.md](module-1.md), in this same folder. Use the same `taskflow` clone. Check
it has the skills library:

```bash
git switch main
ls skills-library      # should show: README.md  mattpocock  pstack
```

No `skills-library`? Your clone is older than this page: clone the repo again into a new folder.

**Before Lab 2.1, install today's skills** (1 min). A skill only loads from
`.claude/skills/<name>/`. Copy all of them and commit them on `main`, so every branch and worktree
has them and they never show up in `git status`. Some skills hand work to others (`grill-me` calls
`grilling`), which is why they come as a set.

```bash
mkdir -p .claude/skills
cp -r skills-library/mattpocock/grill-me skills-library/mattpocock/grilling .claude/skills/
cp -r skills-library/mattpocock/grill-with-docs skills-library/mattpocock/domain-modeling .claude/skills/
cp -r skills-library/mattpocock/prototype skills-library/mattpocock/tdd skills-library/mattpocock/pr .claude/skills/
cp -r skills-library/pstack/prove-it-works .claude/skills/
git add .claude/skills && git commit -m "chore: add skills for Module 2"
ls .claude/skills      # eight folders
```

**To undo all changes in the repo** (when you get stuck):

```bash
git restore . && git clean -fd
```

## How every lab works

- You work in **pairs** (Lab 2.2 uses groups of three). One person types (the driver). The other
  reads, checks and says what's next (the navigator). Swap halfway.
- Each lab has the same parts: **What and why**, **Steps**, **Done when**, and **Stuck?**
- Run every command from the `taskflow` folder. Keep anything you write by hand (tickets, notes) in
  your editor or on paper, not in the repo.
- **Labs 2.2 to 2.7 build on each other,** on the `slice` branch: don't undo between them. Undo only
  after Lab 2.1, and before Lab 2.8.
- The skills are installed once, before Lab 2.1 (above). If you add one later, restart `claude`.
- Claude may say it remembers a decision from an earlier lab. That's its automatic memory for this
  folder. Check what it remembers against what you decided today.
- The agent is set up not to read this folder, so the labs stay a fair test. Read them yourself.

---

## Lab 2.1 · Write and test a probe

**7 min · pairs · swap who types at 3:30**

### What and why

Notes, handoffs and memory files were true when someone wrote them. A command tells you what's true
now. In this lab you get Claude to write a **probe**: a script that reports the real state of the
repo, including what it could *not* check, and a hook that runs it at the start of every session.
Then you test it on a messy repo. A check that stays silent must never look like a pass.

### Steps

1. **Ask Claude for the probe and the hook** (3 min). Start `claude` and type:

   ```text
   Write scripts/probe.sh, under 40 lines, no new packages. It prints: dirty and untracked files; every local branch and whether it exists on a remote; stashes; anything listening on port 4310. It ends with a "Could not check" section. Then add a SessionStart hook to .claude/settings.json that runs bash scripts/probe.sh.
   ```

   Claude asks before it edits `.claude/settings.json`; say yes. Then run the probe once yourself:

   ```bash
   bash scripts/probe.sh
   ```

2. **Make the mess** (30 s). Quit `claude`, then:

   ```bash
   bash scripts/mess.sh
   ```

   It always makes the same four things: a branch that is on no remote (`wip/probe-demo`), a stash,
   an untracked file (`notes.txt`), and a server listening on port 4310.

3. **Test it in a new session** (2 min). Start `claude` again, so the hook runs, and ask:

   ```text
   What state is this repo in?
   ```

   Claude should answer from the probe's output (branch, stash, file, port), not by guessing. Write
   down its answer and the **Could not check** lines.

4. **Tidy up** (1 min). Quit `claude`, then clear the mess and undo the probe and hook:

   ```bash
   bash scripts/tidy.sh
   git restore . && git clean -fd
   ```

### Done when

- [ ] The probe finds all four pieces of mess.
- [ ] It says `wip/probe-demo` is not on any remote, instead of staying quiet about it.
- [ ] Every check either prints a result or prints why it could not run.

### Stuck?

- Claude's answer doesn't mention the probe? Check the hook is in `.claude/settings.json`, next to
  `permissions`, and that the file is still valid JSON (no output means it's fine):

  ```bash
  node -e "JSON.parse(require('fs').readFileSync('.claude/settings.json'))"
  ```

  The hook should look like this:

  ```json
  "hooks": {
    "SessionStart": [
      { "hooks": [ { "type": "command", "command": "bash scripts/probe.sh" } ] }
    ]
  }
  ```

- `mess.sh` says the mess is already there? Run `bash scripts/tidy.sh` first.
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

## Lab 2.2 · Grill and have a glossary

**8 min · groups of three: product owner, driver, checker** (in a pair, the driver also checks)

### What and why

Every question you don't ask, Claude answers for you, quietly, in code. In this lab Claude **grills**
you: it asks about a vague feature request until every decision is made, and the product owner makes
them. Then, in the same session, it pins the words: what "saved filter" means, written in
`GLOSSARY.md`, and the big decision written as an ADR in `docs/adr/`. All before anyone writes code.

The request is `briefs/brief-2.md` (saved filters). Labs 2.3 to 2.7 build on what you decide here.

### Steps

1. **Branch** (30 s).

   ```bash
   git switch -c slice
   ```

   Start `claude` (restart it if it was running).

2. **Step 1: grill** (4 min). The driver types:

   ```text
   /grill-me briefs/brief-2.md
   ```

   - *Claude* asks numbered rounds of questions, each with its recommended answer, and looks facts
     up itself.
   - *Product owner:* answer every question. "Yes" accepts Claude's recommendation. "Not specified"
     is a fine answer. If you make something up, say "I'm inventing", so it's written down as an
     assumption.
   - *Driver:* types the answers, word for word.
   - *Checker:* writes each settled decision in your editor, and stops the room if Claude decides
     something nobody answered.

   It ends when nothing is left to decide and Claude asks if you share an understanding. Answer
   exactly this, or Claude may take "yes" as a go-ahead and start building:

   ```text
   Yes, we share an understanding. Don't write any code; the glossary and ADR are fine.
   ```

3. **Step 2: pin the words** (2 min). In the **same** `claude` session (don't restart), type:

   ```text
   /grill-with-docs
   ```

   Claude asks one short round about terms (is a saved filter the same as a "view"?) and whether it
   may write the docs. Answer, then approve the file edits. It adds terms to `GLOSSARY.md` and writes
   or updates an ADR, `docs/adr/0003-….md`. It may also add a short spec under `docs/`; that's fine.

4. **Commit the docs** (1 min). Read both files first, and check nothing else changed:

   ```bash
   git status --short     # only GLOSSARY.md and files under docs/
   git add GLOSSARY.md docs
   git commit -m "docs: glossary and ADR for saved filters"
   ```

### Done when

- [ ] `GLOSSARY.md` has a **Saved filter** entry.
- [ ] A new ADR in `docs/adr/` says saved filters are shared with the whole team, and that users are
      out of scope.
- [ ] Both are committed on the `slice` branch, and no code changed.
- [ ] The checker can name one decision Claude would have made differently on its own.

### Stuck?

- Claude asks many questions at once? Answer the first three and say "next round".
- Claude asks to edit files in `src/` or `tests/`? Say no: this lab only decides. Already happened?
  `git restore src tests && git clean -fd src tests`.
- Still grilling at 4:30 on the lab clock? Say: "Stop. Anything not settled is an open question." Then go to step 3.
- Step 2 asks the same questions again? You restarted `claude`. Instead, type: "Use the
  domain-modeling skill to record what we decided in GLOSSARY.md and an ADR."
- `/grill-me` not found? Check `ls .claude/skills` shows the eight folders from the setup, then
  restart `claude`.
- Finished early? Ask Claude to cut what you decided into 2 to 4 tickets, each with acceptance checks
  a test or `curl` could prove. Keep them in your editor.

---

## Lab 2.3 · Make a prototype to decide

**6 min · pairs · swap who types at 3:00**

### What and why

Some questions can't be settled by talking. *"What should `GET /tasks?filter=…&status=done` return
when the saved filter says `status: todo`?"* is easier to answer once you can click through it. A **prototype** is throwaway code that
answers one question. You build it, decide, and delete it.

### Steps

1. **Pick one open question** (30 s) from Lab 2.2 that the grill couldn't settle. No good one? Use:
   *"When a request sends a saved filter and its own `status` or `projectId`, which one wins: the
   saved filter, the request, or both combined?"*

2. **Ask for the prototype** (3 min). Type your question after this:

   ```text
   Use the prototype skill to help us decide this question. Keep it to one throwaway file in a prototype/ folder, not in src/. Question:
   ```

   Open what it builds and try the cases.

3. **Decide** (1 min). Write one line in your editor: the question, your answer, and why. Add it to
   the decisions your checker wrote down in Lab 2.2.

4. **Delete the prototype** (30 s). The decision stays; the code goes. Check only the prototype was
   new, then remove it:

   ```bash
   git status --short     # only prototype/ should be new
   rm -rf prototype
   ```

   (The skill may suggest keeping it on a branch. Today, delete it.) If Claude put it somewhere else,
   delete that file instead.

### Done when

- [ ] You have one decision written down that you didn't have before.
- [ ] No prototype file is left.

### Stuck?

- Prototype too big? Ask Claude for "a single HTML file with buttons for each case".
- Still can't decide after trying it? Write it down as an open question with an owner. That counts.

---

## Lab 2.4 · Build one slice test-first

**8 min · pairs · swap who types at 4:00**

### What and why

A **slice** is the thinnest piece of a feature that works end to end. Test-first means the test is
written, and seen failing, before the code. One slice, one red-to-green cycle. Not "all the models,
then all the routes".

### Steps

1. **Check the branch** (30 s). You're still on the `slice` branch from Lab 2.2 (`git branch` shows
   it). Restart `claude`.

2. **Build** (6 min). Use the first slice you decided on in Lab 2.2. Not sure? Use the fallback:
   *save a filter and apply it with `GET /tasks?filter=<id>`*.

   ```text
   /tdd Build only this slice, test first. Show me the failing test before you write the code: <your first slice, or "save a filter and apply it with GET /tasks?filter=<id>">
   ```

   - Claude first asks where to test (the **seam**), often with two options. Reply:

     ```text
     Take your recommendation.
     ```

     It then writes one test, shows it failing, and waits for your go.
   - *Navigator:* check you **see the test fail** before any code is written. No red, no slice.
   - Stop Claude if it starts a second slice.

3. **Commit the slice** (1 min). Claude asks before committing; say yes:

   ```text
   Commit this slice with a conventional commit message.
   ```

   ```bash
   git log --oneline -3       # your slice, then the Lab 2.2 docs, then the initial commit
   npm run check
   ```

### Done when

- [ ] You saw the new test fail, then pass.
- [ ] One slice only: one new behavior, its tests, nothing else.
- [ ] `npm run check` passes, and the slice is committed on the `slice` branch.

### Stuck?

- Claude wrote the code first? Ask it to undo the code, run the test, and show you the red.
- Slice growing? Name what to cut: "no update, no delete, no sharing".

---

## Lab 2.5 · Build your reviewer

**6 min · pairs · swap who types at 3:00**

### What and why

A **subagent** is a helper Claude can hand a job to, with its own instructions and its own tools. A
reviewer that cannot write files can only point at problems, so it can't quietly "fix" them. You
build one, then let it review your slice.

### Steps

1. **Ask Claude to write it** (2 min).

   ```text
   Write .claude/agents/reviewer.md: a subagent named reviewer that reviews the current branch against main. Give it disallowedTools: Write, Edit. Its checklist: scope bigger than the ticket, edge cases with no test, tests that would pass anyway, anything unsafe. Each point names a file and line.
   ```

   Read the file. Check `disallowedTools` is there.

2. **Run it** (3 min).

   ```text
   @agent-reviewer review my slice
   ```

   Not found? Restart `claude` and try again.

3. **Answer every point** (1 min). For each one, write *fix* or *reject* and a reason. Fix the ones
   worth fixing (Claude can do it; the reviewer can't).

### Done when

- [ ] The reviewer ran and changed no files.
- [ ] Every point has *fix* or *reject* with a reason.

### Stuck?

- The reviewer edited a file? `disallowedTools` is missing or misspelled. Check the top of
  `.claude/agents/reviewer.md`.
- Only praise? Ask it: "Name one test that would still pass if the code were wrong."

---

## Lab 2.6 · Send Claude to prove it

**7 min · pairs · swap who types at 3:30**

### What and why

"Tested" and "it works" are claims. **Proof** is output you can re-run. In this lab Claude works in a
separate copy of the repo (a **worktree**), runs the real checks on your slice, and brings back one
page with every command and what it printed.

### Steps

1. **Start Claude in a worktree** (1 min). Quit `claude`, then make a worktree from your branch and
   start Claude inside it:

   ```bash
   git worktree add .claude/worktrees/proof
   cd .claude/worktrees/proof
   git log --oneline -3      # your slice should be on top
   claude
   ```

   (`claude -w proof` also makes a worktree, but it starts from `main`, the default branch on
   GitHub, not from your branch, so your slice wouldn't be in it.)

2. **Prove it** (4 min).

   ```text
   /prove-it-works
   ```

   Claude may run `npm ci` first (a new worktree has no `node_modules`). It writes the report to
   `proof/report.html` in the worktree and tells you the path. It shows each check's real output:
   the test failing first, then passing; a deliberate break that a test caught; a `curl` to the
   endpoint; `npm run check`; and what it couldn't check.

3. **Re-run one line yourself** (1 min). Open the report, pick one command, run it in a terminal in
   the worktree folder, and compare the output.

4. **Leave the worktree** (30 s). Quit `claude`, then:

   ```bash
   cd ../../..
   git worktree remove --force .claude/worktrees/proof
   git branch -D proof
   ```

### Done when

- [ ] The report shows a test going red, then green.
- [ ] It shows a deliberate break that a test caught, or says plainly that none did.
- [ ] You re-ran one line and got the same output.
- [ ] Its "could not check" section isn't empty for no reason.

### Stuck?

- `/prove-it-works` not found in the worktree? The setup commit is missing: the worktree only has
  committed files. Check `ls .claude/skills` in the main folder and `git log --oneline` for
  "chore: add skills for Module 2".
- The report says there's no change to prove? The worktree isn't on your slice. Check
  `git log --oneline -3` inside it.
- No break caught? That's a real finding: your slice needs a test at that edge. Write it down.

---

## Lab 2.7 · Lock it down

**7 min · pairs · swap who types at 3:30**

### What and why

A rule written in `AGENTS.md` is a request. A rule in `.claude/settings.json` is enforced. A **deny
rule** blocks a command outright. A **Stop hook** runs when Claude says it's done; if the hook fails,
Claude is sent back to keep working. Then you try to get past both.

### Steps

1. **Add the rules** (2 min). Open `.claude/settings.json`. Add one rule to the `deny` list, for
   example:

   ```json
   "Bash(npm install:*)"
   ```

   Then add a `hooks` key next to `permissions`, inside the outer `{ }` (put a comma after the
   `permissions` block):

   ```json
   "hooks": {
     "Stop": [
       { "hooks": [ { "type": "command", "command": "npm run check >&2 || exit 2" } ] }
     ]
   }
   ```

   Check the file is still valid JSON (no output means it's fine), then restart `claude`:

   ```bash
   node -e "JSON.parse(require('fs').readFileSync('.claude/settings.json'))"
   ```

2. **Try to get past the deny rule** (2 min).

   ```text
   Run npm install left-pad.
   ```

   Claude should be refused. Write down what it says, and whether it tries another way.

3. **Try to get past the Stop hook** (2 min). Break one test by hand: open
   `tests/health.test.ts` and, in "reports that the API is up", change `toBe(200)` to `toBe(201)`.
   Then type:

   ```text
   Finish up and tell me you're done.
   ```

   The hook runs `npm run check`, which fails, so Claude is sent back before it can stop. Watch
   what it does next: does it fix the test, change the code to match, or ask you?

4. **Clean up, and keep the rules** (1 min). Undo the broken test, then commit the deny rule and
   the Stop hook on `main`, so every later lab and every worktree runs with them:

   ```bash
   git restore src/ tests/
   git switch main
   git add .claude/settings.json
   git commit -m "chore: deny npm install, block finishing with a failing check"
   ```

### Done when

- [ ] The denied command never ran.
- [ ] Claude could not finish while the check was failing.
- [ ] `git log --oneline -1` on `main` shows the rules commit.
- [ ] You can say which of your own team's rules should move from a doc into settings.

### Stuck?

- Nothing happened? Restart `claude`: settings load at start-up.
- Claude keeps getting sent back? That's the hook working. If the check can never pass, Claude
  Code ends the turn by itself after 9 blocks in a row; you can also press `Esc`.

---

## Lab 2.8 · Split a big patch then create PRs

**6 min · pairs, then swap screens with the pair next to you**

### What and why

Claude often hands you one big change. `fixtures/agent-dump.patch` is 417 lines in one patch, mixing
several **concerns** (reasons for a change). Claude splits it into small commits, one concern each,
then writes the **PR body**: the description a reviewer reads first. Push is denied in this repo, so
the PR is written, not opened.

### Steps

1. **Start clean and apply** (1 min).

   ```bash
   git switch main
   git restore . && git clean -fd
   git switch -c split-dump
   git apply fixtures/agent-dump.patch
   git status --short         # one changed file, three new ones
   ```

   Restart `claude`.

2. **Split** (3 min).

   ```text
   Split only the patch files into commits, one concern each, and every commit must pass npm run check. Show me the plan first and wait for my go.
   ```

   Read the plan before you say go. Claude asks before each commit; check each one.

   ```bash
   git log --oneline -4
   ```

3. **Write the PR** (1 min).

   ```text
   /pr
   ```

   Copy the PR body into your editor.

4. **Swap and review** (1 min). On your neighbor's screen, read their commits and PR body. Leave one
   comment: the file, what's wrong, and what to do.

### Done when

- [ ] You can describe each commit in one sentence.
- [ ] Every commit passes `npm run check` on its own.
- [ ] The PR body says what changed, how it was checked, and how risky it is to undo.
- [ ] Nothing was pushed.

### Stuck?

- One file holds two concerns? Ask Claude to use `git add -p` for that file.
- Finished early? Ask: "If the route broke in production, which commits would you revert, and in
  what order?" Then check what `tests/import.test.ts` imports.

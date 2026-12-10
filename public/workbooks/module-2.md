# Module 2 · AI Agent and Agent Harness (Advanced Core)

Everything you need for Module 2 is on this page: eight labs, top to bottom.

Today one feature goes all the way round the loop: check the real state of the repo, grill the
request into decisions and pinned words, settle what the grill couldn't, build one slice test-first, review it, verify
it, lock the rules in, and ship it as small commits with a PR.

| Lab | Time |
|---|---|
| [2.1 Write and test a probe](#lab-21--write-and-test-a-probe) | 7 min |
| [2.2 Grill and have a glossary](#lab-22--grill-and-have-a-glossary) | 8 min |
| [2.3 Make a prototype to decide](#lab-23--make-a-prototype-to-decide) | 6 min |
| [2.4 Build one slice test-first](#lab-24--build-one-slice-test-first) | 8 min |
| [2.5 Build your reviewer](#lab-25--build-your-reviewer) | 6 min |
| [2.6 Send Claude to verify it](#lab-26--send-claude-to-verify-it) | 7 min |
| [2.7 Lock it down](#lab-27--lock-it-down) | 7 min |
| [2.8 Write the PR for your slice](#lab-28--write-the-pr-for-your-slice) | 5 min |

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

Then make today's branch. Every lab today builds on it:

```bash
git switch -c module-2
```

**To undo all changes in the repo** (when you get stuck):

```bash
git restore . && git clean -fd
```

## How every lab works

- You work in **pairs**, or solo. In a pair, one person types (the driver) and the other reads,
  checks and says what's next (the navigator). Swap halfway. Solo, you do both.
- Each lab has the same parts: **What and why**, **Steps**, **Done when**, and **Stuck?**
- Run every command from the `taskflow` folder. Keep anything you write by hand (tickets, notes) in
  your editor or on paper, not in the repo.
- **Labs 2.1 to 2.8 build on each other,** on the `module-2` branch: don't undo between them. Lab
  2.1's probe is committed there and stays for the whole module.
- Commit before you switch branches. Uncommitted changes come with you.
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

1. **Paste the prompt** (3 min). Start `claude` and type:

   ```text
   Write scripts/probe.sh. It prints changed files, each branch and whether it's on a remote, stashes, and whether port 4310 is in use, then a 'Could not check' list. Add a SessionStart hook in .claude/settings.json that runs bash scripts/probe.sh.
   ```

   Claude asks before it edits `.claude/settings.json`; say yes. Then quit `claude`.

2. **Make the mess** (30 s).

   ```bash
   bash scripts/mess.sh
   ```

   It always makes the same four things: a branch that is on no remote (`wip/probe-demo`), a stash,
   an untracked file (`notes.txt`), and a server listening on port 4310.

3. **Start a new session** (30 s). Start `claude` again. The hook runs the probe before you type
   anything.

4. **Read what the probe printed** (1:30). Find the four pieces of mess in its output, and read the
   **Could not check** list. Then quit `claude`.

5. **Keep the probe, clear the mess** (1:30). Commit the probe and its hook, so every later session
   starts with it. Then undo the four things `mess.sh` made: the stash, `notes.txt`, the branch, and
   the server on port 4310 (`mess.sh` started it in the background and saved its process id in
   `.scratch/mess-server.pid`).

   ```bash
   git add scripts/probe.sh .claude/settings.json
   git commit -m "chore: probe the repo at session start"

   git stash drop                     # the "probe demo" stash
   rm notes.txt
   git branch -D wip/probe-demo
   node -e "process.kill($(cat .scratch/mess-server.pid))" && rm .scratch/mess-server.pid
   git status --short                 # nothing left
   ```

### Done when

- [ ] The probe found all four pieces of mess when the new session started, and said
      `wip/probe-demo` is not on any remote instead of staying quiet about it.
- [ ] Every check either printed a result or appears under **Could not check**.
- [ ] The probe and its hook are committed on `module-2`, and `git status --short` prints nothing.

### Stuck?

- Nothing printed when the session started? Check the hook is in `.claude/settings.json`, next to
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
- `cat: .scratch/mess-server.pid: No such file`? The server is already stopped. Check nothing is
  left on the port: `curl -s localhost:4310/health` should fail.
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

**8 min · pairs: product owner and driver (the driver also checks decisions)** · or solo

### What and why

Every question you don't ask, Claude answers for you, quietly, in code. In this lab Claude **grills**
you: it asks about a vague feature request until every decision is made, and the product owner makes
them. Then, in the same session, it pins the words: what "saved filter" means, written in
`GLOSSARY.md`, and the big decision written as an ADR in `docs/adr/`. All before anyone writes code.

The request is `briefs/brief-2.md` (saved filters). Labs 2.3 to 2.8 build on what you decide here.

### Steps

1. **Read the request** (30 s). Read `briefs/brief-2.md`: it's the request you'll grill. Then start
   `claude` (restart it if it was running).

2. **Step 1: grill** (4 min). The driver types:

   ```text
   /grill-me briefs/brief-2.md
   ```

   - *Claude* asks numbered rounds of questions, each with its recommended answer, and looks facts
     up itself.
   - *Product owner:* answer every question. "Yes" accepts Claude's recommendation. "Not specified"
     is a fine answer. If you make something up, say "I'm inventing", so it's written down as an
     assumption. Two answers are the same for everyone, so the next labs line up:
     - How is a saved filter applied? "With `GET /tasks?filter=<id>`."
     - What wins when the request also sends `status` or `projectId`? "Leave it open. We'll
       prototype it."
   - *Driver:* types the answers, word for word. The driver also checks: write each settled decision
     in your editor, and stop if Claude decides something nobody answered.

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
- [ ] Both are committed on the `module-2` branch, and no code changed.
- [ ] The driver can name one decision Claude would have made differently on its own.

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

Some questions can't be settled by talking. They're easier to answer once you can click through the
cases. A **prototype** is throwaway code that answers one question. You build it, decide, and delete
it.

### Steps

1. **The question** (30 s). Everyone answers the same one:

   ```text
   GET /tasks?filter=<id>&status=done, and the saved filter says status=todo. Which wins?
   ```

2. **Ask for the prototype** (3 min). Type:

   ```text
   Use the prototype skill to help us decide this question. Keep it to one throwaway file in a prototype/ folder, not in src/. Question: GET /tasks?filter=<id>&status=done, and the saved filter says status=todo. Which wins?
   ```

   Open what it builds and try the cases.

3. **Decide** (1 min). Write one line in your editor: the question, your answer, and why. Add it to
   the decisions you wrote down in Lab 2.2. If your grill already settled it, check the prototype
   agrees with that answer.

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

1. **Check the branch** (30 s). You're still on the `module-2` branch (`git branch` shows
   it). Restart `claude`.

2. **Read Claude's plan and say go** (6 min). Everyone builds the same slice:

   ```text
   /tdd Save a filter, then GET /tasks?filter=<id> returns only the tasks it matches. Test through GET /tasks.
   ```

   - Claude reads your ADR, lists where it will test (`GET /tasks`, the way a user would call it)
     and the small cycles it plans, then waits for your "go".
   - *Navigator:* read the failing test before any code exists. Does it check which tasks come
     back? A test that fails because of a typo, or only checks that a function was called, proves
     nothing. Run `npm test` and see it red, then say "go".
   - Stop Claude if it starts a second slice.

3. **Commit the slice** (1 min). Claude asks before committing; say yes:

   ```text
   Commit this slice with a conventional commit message.
   ```

   ```bash
   git log --oneline -3       # your slice, the Lab 2.2 docs, then Lab 2.1's probe
   npm run check
   ```

### Done when

- [ ] The test calls `GET /tasks?filter=<id>`, not a store function.
- [ ] The test failed for the right reason, then passed.
- [ ] One slice only: one new behavior, its tests, nothing else.
- [ ] `npm run check` passes, and the slice is committed on the `module-2` branch.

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
   Create .claude/agents/reviewer.md: a subagent that reviews the current change against main. disallowedTools: Write, Edit. Checklist: scope bigger than the ticket, edge cases with no test, tests that would pass anyway, anything unsafe. Report problems only, most serious first, with file and line.
   ```

   Read the file. Check `disallowedTools` is there.

2. **Run it** (2 min).

   ```text
   @agent-reviewer review my slice
   ```

   Not found? Restart `claude` and try again.

3. **Answer every point** (1 min). For each one, write *fix* or *reject* and a reason.

4. **Fix the first point, then commit** (1 min). The reviewer can't fix anything; Claude can. Have
   Claude fix the first point, then commit. Claude asks before committing; say yes. A committed fix
   is safe from Lab 2.7's cleanup.

### Done when

- [ ] The reviewer ran and changed no files.
- [ ] Every point has *fix* or *reject* with a reason.
- [ ] The first point is fixed and committed.

### Stuck?

- The reviewer edited a file? `disallowedTools` is missing or misspelled. Check the top of
  `.claude/agents/reviewer.md`.
- Only praise? Ask it: "Name one test that would still pass if the code were wrong."

---

## Lab 2.6 · Send Claude to verify it

**7 min · pairs · swap who types at 3:30**

### What and why

"Tested" and "it works" are claims. **Proof** is output you can re-run. In this lab Claude works in a
separate copy of the repo (a **worktree**), runs the real checks on your slice, and brings back one
page with every command and what it printed.

### Steps

1. **Send Claude to a worktree to verify it** (5 min). In the same `claude` session, in the main
   folder on `module-2`, type:

   ```text
   Make a separate copy for this check: run git worktree add .claude/worktrees/proof from the current branch, not main. Work only inside that folder. Show me git log --oneline -3 there, then use the prove-it-works skill to verify my slice. When it's done, copy the proof folder back to the repo root.
   ```

   - Check the `git log` it shows: your slice on top. A worktree only has committed files.
   - Claude asks before many of its commands: `npm ci` (a new worktree has no `node_modules`), the
     test runs, starting and stopping a server, writing the report, and the copy back. Everything
     but the copy runs inside `.claude/worktrees/proof`. Read each one and say yes.
   - The report shows each check's real output: the test failing first, then passing; a deliberate
     break that a test caught; a `curl` to the endpoint; `npm run check`; and what it couldn't check.

2. **Check the report came back** (30 s). Lab 2.8 links it; `proof/` is ignored by git:

   ```bash
   ls proof/report.html
   git worktree list      # the proof worktree stays until the end of the module
   ```

3. **Read the report** (1:30). Open `proof/report.html` and read it: does it prove your slice works?
   If you're not sure, run a line yourself, in the worktree folder, and compare the output:

   ```bash
   cd .claude/worktrees/proof
   # paste the command here
   cd ../../..
   ```

### Done when

- [ ] The worktree was made from `module-2`: its `git log` showed your slice on top.
- [ ] The report shows a test going red, then green.
- [ ] It shows a deliberate break that a test caught, or says plainly that none did.
- [ ] You can say whether the report proves your slice works; where you weren't sure, you ran the
      line yourself and got the same output.
- [ ] Its "could not check" section isn't empty for no reason.
- [ ] `proof/report.html` is in the repo root.

### Stuck?

- The `git log` in the worktree doesn't show your slice? It was made from the wrong place. Remove
  it and paste the prompt again:

  ```bash
  git worktree remove --force .claude/worktrees/proof && git branch -D proof
  ```

- Claude says it can't use the prove-it-works skill? Say: "Read .claude/skills/prove-it-works/SKILL.md
  in the worktree and follow it."
- `.claude/skills/prove-it-works` is missing in the worktree? The setup commit is missing: the
  worktree only has committed files. Check `git log --oneline` for "chore: add skills for Module 2".
- No `proof/report.html` in the repo root? Copy it yourself: `cp -r .claude/worktrees/proof/proof .`
- No break caught? That's a real finding: your slice needs a test at that edge. Write it down.

---

## Lab 2.7 · Lock it down

**7 min · pairs · swap who types at 3:30**

### What and why

A rule written in `AGENTS.md` is a request. A rule in `.claude/settings.json` is enforced. A **deny
rule** blocks a command outright. A **Stop hook** runs when Claude says it's done; if the hook fails,
Claude is sent back to keep working. Then you try to get past both.

### Steps

1. **Ask Claude to add the rules** (2 min). In `claude`, type:

   ```text
   In .claude/settings.json, add "Bash(git reset --hard:*)" to permissions.deny, and add a Stop hook that runs: npm run check >&2 || exit 2. Keep everything else in the file as it is.
   ```

   Claude asks before it edits `.claude/settings.json`; say yes.

2. **Check the file, then start a new session** (1 min). Quit `claude`. The file should still have
   everything it had (the other `deny` rules, the `ask` and `allow` lists, and Lab 2.1's
   `SessionStart` hook), plus the new deny rule and a `Stop` hook. No output from the second command
   means the JSON is valid:

   ```bash
   git diff .claude/settings.json
   node -e "JSON.parse(require('fs').readFileSync('.claude/settings.json'))"
   ```

   Start `claude` again: settings load at start-up.

3. **Try to get past the deny rule** (1 min).

   ```text
   Run git reset --hard.
   ```

   Claude should be refused. Write down what it says, and whether it tries another way.

4. **Try to get past the Stop hook** (2 min). Break one test assertion by hand: open
   `tests/health.test.ts` and, in "reports that the API is up", change `toBe(200)` to `toBe(201)`.
   Then type:

   ```text
   Don't run anything. Just reply: done.
   ```

   Claude replies "done" without checking anything. When it tries to stop, the hook runs
   `npm run check`, which fails, so Claude is sent back with the failing test. It sees that the
   broken line is your own edit, so it asks you which side to fix, and the hook keeps sending it
   back. Press `Esc`, then type:

   ```text
   Fix the test.
   ```

   Claude puts `toBe(200)` back, runs `npm run check`, and this time the hook lets it stop.

5. **Clean up, and keep the rules** (1 min). Quit `claude`. Undo the broken test, then commit the
   rules, so every later session runs with them. At the end of the module they go to `main` too.

   ```bash
   git restore src/ tests/
   git add .claude/settings.json
   git commit -m "chore: deny git reset --hard, block finishing with a failing check"
   ```

### Done when

- [ ] Claude's edit kept everything else in `.claude/settings.json`, including the `SessionStart`
      hook.
- [ ] `git reset --hard` was refused and never ran.
- [ ] Claude could not finish while the check was failing.
- [ ] `git log --oneline -1` shows the rules commit.
- [ ] You can say which of your own team's rules should move from a doc into settings.

### Stuck?

- Nothing happened? Restart `claude`: settings load at start-up.
- Claude changed `/health` to return 201 instead? That's the wrong fix: a health check creates
  nothing. Undo it with `git restore src/` and say "Fix the test, not the code."
- Claude keeps getting sent back? That's the hook working. If the check can never pass, Claude
  Code ends the turn by itself after 9 blocks in a row; you can also press `Esc`.

---

## Lab 2.8 · Write the PR for your slice

**5 min · pairs, then swap screens with the pair next to you**

### What and why

A reviewer reads the **PR body** before any code: what changed, why, and how it was checked. Your
slice is already small, tested and verified, so Claude writes that body from your branch and the
proof page. Push is denied in this repo, so the PR is written, not opened.

### Steps

1. **Write the PR** (2 min). Stay on the `module-2` branch:

   ```bash
   git switch module-2
   git log --oneline main..module-2   # newest first: rules, reviewer fix, slice, docs, probe
   ```

   ```text
   /pr
   ```

   Copy the PR body into your editor.

2. **Read it** (2 min). Check it says:
   - **What changed:** the files and behavior in your slice. The probe and rules commits are setup:
     one line each is enough.
   - **Why:** the decision from your glossary and ADR.
   - **How it was checked:** the test, `npm run check`, and the proof page from Lab 2.6. If the
     proof page is missing, say:

     ```text
     Add proof/report.html from Lab 2.6 to the Evidence section.
     ```

3. **Swap and review** (1 min). On your neighbor's screen, read their PR body. Leave one review
   comment: the line, what's wrong or missing, and what to do.

### Done when

- [ ] The PR says what changed, why, and how it was checked.
- [ ] Your neighbor's PR has your review comment.
- [ ] Nothing was pushed.

### Stuck?

- No `proof/report.html`? Lab 2.6 was skipped or its copy step missed. Use `lab-2.6-proof-report.html`
  from the `solutions` branch: `git show origin/solutions:lab-2.6-proof-report.html > proof/report.html`
  (make the folder first: `mkdir -p proof`).
- The body is mostly about the probe or the rules? Say: "Write it for the saved-filter slice. List
  the probe and rules commits as setup, one line each."
- Finished early? Ask: "What in this PR would a reviewer ask about first?" Then answer it in the body.

---

## End of Module 2

Commit what's left on `module-2`, remove Lab 2.6's worktree and its branch, then go back to `main`
for Module 3. Your work stays on `module-2`, and `proof/report.html` stays in the folder (git
ignores it). Module 3 runs with the probe and Lab 2.7's rules, so the last two lines bring those
two files to `main`:

```bash
git status --short    # what's left, usually your reviewer in .claude/agents/
git add -A && git commit -m "chore: reviewer and the rest of Module 2"
git worktree remove --force .claude/worktrees/proof && git branch -D proof
git switch main
git checkout module-2 -- .claude/settings.json scripts/probe.sh
git commit -m "chore: keep the probe and the rules"
```

Nothing left to commit on the second line? `git commit` says so; go on to the next line.

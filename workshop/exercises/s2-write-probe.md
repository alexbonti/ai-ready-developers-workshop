# S2 · Write a probe

**Timebox:** 7 min · **Pairing:** pairs · **Output artifact:** `scripts/probe.sh` *(new)* (or `.mjs`), its output from a fresh session, and one thing it said it could not check

## Goal

Replace "the notes say it's fine" with a command that reports what is true right now, including
what it could not measure, and run it automatically at the start of every session.

## Inputs

- `taskflow`, as attendees cloned it from GitHub: it has an `origin` remote, and the branch you
  create in step 1 is on no remote. A good probe flags that branch as unpushed, and says what it
  could not check (it does not fetch, so it cannot know whether `origin` has moved) instead of
  reporting "nothing unpushed". In the kit's own `starter-repo/` there is no remote at all; the
  probe should then say "could not check push state: no remote configured".
- `.claude/settings.json` — you will add a `SessionStart` hook next to the existing permissions.
- Claude Code open in `taskflow/`. Start the dev server in a second terminal
  (`PORT=4310 npm run dev`) so the port check has something to find.

## Steps

1. **Make some mess** (1 min). The probe needs something to find:

   ```bash
   git switch -c wip/probe-demo
   git commit --allow-empty -m "wip: local only"
   git switch main
   echo "scratch" > notes.txt
   git stash push -u -m "probe demo" && echo "scratch" > notes.txt
   ```

2. **Ask Claude for the probe** (3 min). It must print: dirty and untracked files, local branches and
   whether each exists on a remote, stashes, and anything listening on port 4310. It must end with a
   **Could not check** section. Keep it under 40 lines, no dependencies.
3. **Wire it to SessionStart** (1 min). Add to `.claude/settings.json`:

   ```json
   "hooks": {
     "SessionStart": [
       { "hooks": [ { "type": "command", "command": "bash scripts/probe.sh" } ] }
     ]
   }
   ```

4. **Prove it** (1 min). Start a fresh session and ask: "What state is this repo in?" Claude should
   answer from the probe output, not by guessing.
5. **Clean up** (1 min). `git stash drop`, `git branch -D wip/probe-demo`, `rm notes.txt`. Keep the
   script and hook if you like them; `git restore .claude/settings.json` if not.

## Output artifact

The script, its output from step 4, and the line from its **Could not check** section.

## Success signal

The probe finds all four pieces of mess (untracked file, `wip/probe-demo` on no remote, the stash,
the server on 4310), and its **Could not check** section is honest: no fetch, so `origin` may be
stale (or no remote at all), instead of printing "0 unpushed".

## Hint

Silence must never look like green. Every check either prints a result or prints why it could not
run.

## Stretch

Add `git branch -r --contains <sha>` for each local branch tip once a remote exists (add a bare repo
as a second remote: `git init --bare ../origin-test.git && git remote add test ../origin-test.git`). Push
one branch and check the probe tells them apart.

## Debrief questions

1. What did your first version report for push state, before you added "could not check"?
2. Which line of your notes or handoffs would you replace with a command after this?
3. Why does `git log @{u}..HEAD` miss work on other branches?

## Facilitator notes

**Answer sketch.** `git status --porcelain` (dirty), `git for-each-ref refs/heads` plus
`git branch -r --contains` per branch tip plus `git remote` (branches; with no remote, print "could
not check: no remote configured"; with one, add "not fetched: remote may be stale"),
`git stash list` (stashes), `lsof -i :4310` or `ss -ltn` (port; if neither tool exists, say so).
The trap the deck names: `git log @{u}..HEAD` only checks the checked-out branch against its
upstream, so `wip/probe-demo` is invisible to it.

**Watch for.** Probes that print nothing when a check fails. Pairs who skip step 1: without mess,
every probe looks correct. Hooks pasted outside the top-level object: `settings.json` must still be
valid JSON (`node -e "JSON.parse(require('fs').readFileSync('.claude/settings.json'))"`).

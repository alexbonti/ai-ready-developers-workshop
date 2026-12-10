# Lab 3.4 · Retro and encode: the conversation

Every prompt (typed by the attendee, or a scripted answer) and what Claude said back, in order.
Tool calls are left out; the step pages and transcripts have them.

## Step 2: /retro in the Lab 3.3 session (same session)

**Prompt:**

```text
/retro
```

*Skills loaded: writing-for-agents*

**Claude:**

I couldn't read the implementer's transcript. Its log file gave no results when I searched it, so I can't name the exact command it ran. The findings below come from its report, my own refused commands, `.claude/settings.json`, `package.json`, `AGENTS.md` and the `implement-spec` skill. Here are the candidates, most severe first.

## 1. The implementer's first `git` command was refused (high)

**What happened:** the ticket 05 implementer stopped on its first call, the check of whether its worktree was based on `csv-import`. My own `git -C <worktree> log` was refused too, although `git log` is on the allow list. In this non-interactive session, any command that needs approval is simply refused. The `.claude/settings.json` allow list matches commands by how they start. These forms fail to match:
- `git -C <path> …`
- `cd <worktree> && git …`
- `git reset --keep`, which the skill needs for "resets onto it if not". Only `reset --hard` is listed, and that one is on the deny list.

**Fix:**
- Add `Bash(git reset --keep:*)` to the allow list.
- In the `implement-spec` implementer brief, say: "your working directory is already the worktree; run `git` and `npm` with no `cd` or `-C`."
- Don't allow `Bash(git -C:*)`. It would also match `git -C x push` and get around the `git push` deny rule.

## 2. Agent worktrees start from an old commit (high)

**What happened:** the agent's worktree started at `fdf8d76 docs: add workbooks`, not at `main` or `csv-import`. My guess is that the base is `origin/main`, and local `main` has 7 unpushed commits, so it's well behind. As things stand, every implementer has to reset first, which runs straight into finding 1.

**Fix (pick one):**
- Push `main`. That's your call.
- Change step 4 of the skill so the orchestrator creates each worktree itself. It would run `git worktree add .worktrees/ticket-NN -b ticket-NN <integration-branch>`, which is already allowed, and pass the path to the implementer. The folder should sit inside the repo so commands there don't need approval. Add `.worktrees/` to `.gitignore`.

## 3. `AGENTS.md` names npm scripts that don't exist (medium)

**What happened:** `AGENTS.md` tells agents to run `npm run lint` and `npm run tests`. `package.json` has neither: there's no lint script at all, and the test script is `test`. I copied `npm run lint` into the implementer brief, so step 3 would have failed even if the agent had got that far. Commit `0005` in `internal/lab-runs` fixed this once, but the fix isn't in this repo.

**Fix:**
- Point the "Commands", "Before opening a pull request", "Review checklist" and "Definition of done" lines at `npm run check`.
- This is a mechanical rule, so check it in code instead of writing it down. `scripts/check-rules.mjs` could fail whenever `AGENTS.md` or a skill mentions an `npm run <x>` that isn't in `package.json`.

## 4. No guardrail on commits or merges (medium)

**What happened:** the only guardrail is the `Stop` hook running `npm run check`, and it fires when the main session ends. Commits by implementers and merges into `csv-import` by merger agents are never checked. A bad merge would only be caught at the very end, mixed up with every other ticket's changes.

**Fix:** add a pre-commit hook that runs `npm run check`. The repo has no `.github/`, so a small CI workflow running the same command would do too.

## 5. Calls wasted by the `workbooks/**` read deny rule (low)

**What happened:** because of the `Read(workbooks/**)` deny rule, any shell command that does `cd X && head/cat/ls` needs approval. That cost me two refused calls at the start.

**Fix:** none needed in the repo. Use Read, Glob and Grep for files, which agents should do anyway. If the rule keeps catching agents out, a single line saying so in the implementer brief covers it.

I haven't changed anything yet. Findings 1–3 are what blocked this run. If you want, I can apply the fixes for 1, 2 and 3 in the repo; whether to push `main` is still your call.

--- turn: 51 s, 10 turns
--- skills loaded: writing-for-agents · subagent tool calls: 0 · hook messages: 3

---

## Step 4: make the first suggestion, commit it on main (same session)

**Prompt:**

```text
Make your first suggestion now, on main, then commit it with a message that says what went wrong and how you checked the fix.
```

**Claude:**

First I'll confirm the refusal still happens before the edit. `git reset --keep HEAD` changes nothing, so it's safe to run as a test.
The refusal reproduces. Now I'll make the edits.
The first suggestion isn't applied and nothing is committed. Both edits were refused:

- `.claude/settings.json`: adding `Bash(git reset --keep:*)` to the allow list.
- `.claude/skills/implement-spec/SKILL.md`: telling implementers to run `git` and `npm` with no `cd` or `git -C`, and to use `git reset --keep`.

Files under `.claude/` need write approval, and this session can't show a prompt. I didn't try to get around that with a shell write, because that would bypass the permission you didn't grant.

I did check that the problem still happens: `git reset --keep HEAD` on `main` was refused with "This command requires approval". That is the command implementers need, and the check to rerun once the fix is in.

**To apply it, pick one:**
1. **Allow edits to `.claude/` for this session** (an interactive session, or an allow rule for `Edit(.claude/**)`), then ask me again. I'll make both edits, rerun `git reset --keep HEAD` to show it now goes through, and commit with the message you asked for.
2. **Paste it yourself.** In `.claude/settings.json`, add `"Bash(git reset --keep:*)",` to the `allow` list, after `"Bash(git merge-base:*)"`. In `SKILL.md`, replace the first two lines of step 4 with:
   > Use a fresh **implementer subagent** for each ticket, each in its own worktree on its own branch. Tell each one its working directory is already the worktree, so it runs `git` and `npm` as plain commands, with no `cd` or `git -C`: those forms miss the permission allow list and are refused in background agents. Each implementer subagent:
   > - confirms its worktree is based on the integration branch before starting (`git merge-base --is-ancestor`), and moves onto it with `git reset --keep` if not;

One thing changed outside this session: the start-of-session check now shows no changed files on `main` and a new stash, `stash@{0}: WIP on main`. Your `GLOSSARY.md` change and the `internal/` folder are probably in that stash. I didn't create it and haven't touched it.

--- turn: 24 s, 4 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 3
--- permission denials:
  Bash {"command":"git reset --keep HEAD","description":"Run a no-op keep-reset to test the permission rule"}
  Edit {"file_path":"<taskflow>\\.claude\\settings.json","
  Edit {"file_path":"<taskflow>\\.claude\\skills\\implemen

---

## Step 4: show it working in a fresh session

**Prompt:**

```text
Run the project's checks the way this repo expects, and tell me what you relied on to know how.
```

**Claude:**

I ran `npm run check` and everything passed.

| Step | Script | Result |
|---|---|---|
| Typecheck | `tsc --noEmit` | No errors |
| Repo rules | `node scripts/check-rules.mjs` | All 4 rules pass: no `console.log`, no `as` assertions outside `src/shared`, comment ratio 9.3% (limit 15%), every TODO has an owner |
| Tests | `vitest run --dir tests` | 46 of 46 passed across 5 files |

**How I knew which command to run:**

1. **`package.json`** has a `check` script that runs typecheck, then the rules check, then the tests. This was the main source.
2. **`.claude/settings.json`** has a Stop hook that runs `npm run check >&2 || exit 2`, so a session can't finish while it fails. That confirms `check` is the gate this repo expects. This part of the file is already committed; the only uncommitted change there is an added `git reset --keep` permission.
3. **There's no `AGENTS.md` or `CLAUDE.md` in the repo**, so nothing overrides the above. I didn't read the founder handbook's testing page because your rule is that the repo's own config wins over it.

**What I didn't rely on:** the README. It's out of date in ways that would mislead:
- It says `npm run tests`, but that script doesn't exist. The real one is `npm test` (or `npm run check` for everything).
- It says Node 18+, but `package.json` requires Node 22 or newer.
- It describes SQLite storage, but `docs/adr/0001-in-memory-store.md` records an in-memory store.
- It doesn't list `check` or `check:rules` at all.

I can fix the README if you want; it's a small doc-only change.

--- turn: 33 s, 9 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 4
--- permission denials:
  Bash {"command":"cd \"<taskflow>\" && ls -a && cat AGENTS.md CLAUDE.

---

# Module 2 on its own branch: re-test (2026-12-11, Claude Code 2.1.341)

The change: Module 2 makes `module-2` at setup, right after the skills commit on `main`. Lab 2.1
commits the probe there and undoes `mess.sh` by hand (step 5). Lab 2.2 no longer makes a branch.
Lab 2.7 commits its rules on `module-2`. The close commits what's left, removes the proof worktree,
switches to `main` and copies the probe and the rules there for Module 3.

Headless (`claude -p`, `--setting-sources project,local`), on a fresh clone of the built public
repo (`main` `07ecd63`). The times are Claude's time only.

| Step | What | Time | Result |
|---|---|---|---|
| Setup | Eight skills committed on `main`, `git switch -c module-2` | — | Clean, on `module-2` |
| Lab 2.1 step 1 | The workbook's probe prompt | 38 s | `scripts/probe.sh` written; the hook edit was refused (headless runs can't write `.claude/`) and added by hand exactly as Claude proposed |
| Lab 2.1 steps 2–4 | `bash scripts/mess.sh`, then the probe | — | Found all four: `notes.txt`, `wip/probe-demo` local only, the "probe demo" stash, port 4310 in use; **Could not check**: live remote state |
| Lab 2.1 step 5 | Commit probe and settings; `git stash drop`, `rm notes.txt`, `git branch -D wip/probe-demo`, `node -e "process.kill($(cat .scratch/mess-server.pid))" && rm .scratch/mess-server.pid` | — | `git status --short` empty, no stash, no `wip/probe-demo`, nothing answers on 4310 |
| Lab 2.2 | `/grill-me briefs/brief-2.md`, the fixed answers, "Yes to all…", the scripted close, `/grill-with-docs`, "not a view; yes, write the docs" | 44 + 30 + 14 + 27 + 33 + 16 s | No code written |
| Lab 2.2 step 4 check | `git status --short` | — | Only ` M GLOSSARY.md` and `?? docs/adr/0003-saved-filters-store-task-criteria.md`; committed |
| Lab 2.7 step 5, old wording | Settings changed, then `git switch main` | — | Refused: "Your local changes … would be overwritten by checkout" (main has no probe hook). Hence the new step 5 |
| Lab 2.7 step 5, new | Commit the rules on `module-2` | — | `main..module-2`: rules, docs, probe (no slice in this run) |
| End of Module 2 | `git add -A` + commit (reviewer), remove worktree and `proof`, `git switch main`, `git checkout module-2 -- .claude/settings.json scripts/probe.sh`, commit | — | `main`: skills, probe, `SessionStart` and `Stop` hooks, deny rule; clean; `npm run check` green. The nested worktree never showed in `git status` or `git add -A` |

Caveats: Labs 2.3 to 2.6 were not run (no slice, no real reviewer); the Lab 2.7 rules and the
reviewer file were written by hand to test the git steps only. The pair's answers in Lab 2.2 were
the workbook's two fixed answers plus "yes" to every recommendation.

# 01-deck-prompt

```text
[tool] Bash {"command": "cd \"<taskflow>\" && git branch --show-current && git worktree add .claude/worktree
The `prove-it-works` skill exists in the repo but isn't in my registered skill list, so I'll read it and follow it directly.
[tool] Read {"file_path": "<taskflow>\\.claude\\worktrees\\proof\\.claude\\skills\\prove-it-works\
[tool] Bash {"command": "git diff main...HEAD --stat && git status --short && cat package.json && ls", "description": "Show branch changes and project scripts"}
[tool] Bash {"command": "git diff main...HEAD -- src tests fixtures; cat AGENTS.md | head -60", "description": "Show source and test diff, and agent notes"}
[tool] Bash {"command": "mkdir -p proof && npm ci 2>&1 | tail -3 && npm test 2>&1 | tail -15", "description": "Install deps and run baseline tests in worktree", "timeout": 
Now check 1, red then green: reverse only the `src/` change, keep the test.
[tool] Bash {"command": "export NO_COLOR=1 FORCE_COLOR=0\ngit diff main...HEAD -- src > proof/src-change.patch\n{ echo '$ git apply -R proof/src-change.patch'; git apply -R
Red (3 failed) → green (3 passed). Now check 2, a deliberate break.
[tool] Bash {"command": "export NO_COLOR=1 FORCE_COLOR=0\nf=src/routes/filters.ts\n{ echo \"# Break A: drop the saved status from the criteria\"; echo \"\\$ sed -i 's/if (s
Break A turned one test red; Break B (name validation removed) turned **nothing** red — that's a finding. Now check 3, the real path.
[tool] Bash {"command": "grep -n \"PORT\\|4310\\|health\" src/server.ts; netstat -ano | grep -E ':4311 ' | head", "description": "Check port handling and that 4311 is free"
[tool] Bash {"command": "PORT=4311 npm run dev > proof/03-server.log 2>&1 &\necho $! > proof/.server.pid\nfor i in $(seq 1 30); do curl -s localhost:4311/health && break; s
[tool] Bash {"command": "B=localhost:4311\nrun(){ echo \"\\$ $*\"; \"$@\"; echo; echo; }\n{\nrun curl -s localhost:4311/health\nP=$(curl -s -X POST $B/projects -H 'content-
Real path works. Now stop only the server I started (the process tree for port 4311).
[tool] Bash {"command": "P=$(cat proof/.server.pid); W=$(cat /proc/$P/winpid 2>/dev/null); echo \"bash pid=$P winpid=$W\"; netstat -ano | grep -E ':4311 .*LISTEN'\ntaskkill
[tool] Bash {"command": "MSYS_NO_PATHCONV=1 taskkill /T /F /PID 27196 2>&1; MSYS_NO_PATHCONV=1 taskkill /T /F /PID 27280 2>&1; sleep 2\nL=$(netstat -ano | grep -E ':4311 .*
[tool] Bash {"command": "MSYS_NO_PATHCONV=1 wmic process where \"ProcessId=33368\" get ProcessId,CommandLine 2>&1 | head -3 || powershell -NoProfile -c \"Get-CimInstance Wi
[tool] Bash {"command": "powershell -NoProfile -c \"Get-CimInstance Win32_Process -Filter 'ProcessId=33368' | select ProcessId,CommandLine | fl; Get-CimInstance Win32_Proce
The `tsx watch` parent (33368, from this worktree) is still alive. I'm stopping only that one.
[tool] Bash {"command": "MSYS_NO_PATHCONV=1 taskkill /T /F /PID 33368 2>&1; sleep 1; powershell -NoProfile -c \"(Get-CimInstance Win32_Process | ? { \\$_.CommandLine -like 
Server fully stopped. Check 4, the full gate:
[tool] Bash {"command": "export NO_COLOR=1 FORCE_COLOR=0\n{ echo '$ npm run check'; npm run check 2>&1; echo \"exit=$?\"; } > proof/04-check.txt\n{ echo '$ npm run lint'; n
[tool] Bash {"command": "head -20 proof/04-check.txt; cat proof/03-server.log | head; head -12 proof/01-red.txt", "description": "Inspect check, server log and red-run head
All checks done. Building `proof/report.html` from the saved outputs:
[tool] Bash {"command": "cat > proof/03b-stop.txt <<'EOF'\n$ MSYS_NO_PATHCONV=1 taskkill /T /F /PID 27280      # the node process listening on :4311\nSUCCESS: The process w
Worktree is clean (proof/ is gitignored). Copying the proof folder back to the repo root:
[tool] Bash {"command": "R=\"<taskflow>\"; ls \"$R/proof\" 2>&1; cp -r proof \"$R/\" && ls \"$R/proof\"", "d
Your saved-filters slice works. Six checks passed, one found a gap in the tests, and lint couldn't be run. The proof is in `proof/` at the repo root, and the page to open is `proof/report.html`.

I made the worktree at `.claude/worktrees/proof` from `module-2`. Git gave it a new branch called `proof` because `module-2` is already checked out in the main folder. `git log --oneline -3` there:
```
bef203c feat(filters): save a filter and apply it with GET /tasks?filter=<id> (Lab 2.4)
1fe56dd docs: glossary and ADR for saved filters (Lab 2.2)
c61f091 chore: probe the repo at session start
```

`prove-it-works` isn't in my list of skills I can call, so I read its `SKILL.md` from the repo and followed its steps by hand.

| Check | Result |
|---|---|
| Red, then green | With your source change undone, all 3 filter tests failed. With it put back, all 3 passed. |
| Break A: drop the saved status | Caught: "applies a saved status filter" failed. |
| Break B: remove the "name is required" check | **Not caught: all 27 tests still passed.** |
| Real app on port 4311 | `GET /tasks?filter=<id>` returned 200 with the right task. An unknown filter returned 404, a blank name 400, and a bad status 400. I stopped the server afterwards, and nothing is left on 4311. |
| `npm run check` | Passed: typecheck, the 4 repo rules, and 27/27 tests. |
| Lint | Skipped: `npm run lint` doesn't exist. |

Things to fix:
1. **No test checks `POST /filters` input.** No test covers the blank-name or bad-status 400 responses; I only confirmed them with curl against the running app. Worth re-running by hand once you add a test: remove the name check and run `npm test`. It should then fail.
2. **`AGENTS.md` lists scripts that don't exist.** It tells you to run `npm run lint` and `npm run tests` before a pull request, but `package.json` has neither.
3. **One open decision has no test.** The `TODO(owner)` in `src/routes/tasks.ts` covers it: when you pass `?filter=`, any `?projectId=` or `?status=` on the same request is ignored without warning.

The worktree has no leftover changes, and the deliberate breaks were undone. `proof/` is in `.gitignore`, so it won't show up as a change. The worktree and the `proof` branch are still there. When you're done with them, run `git worktree remove .claude/worktrees/proof` and then `git branch -D proof`.
[result] 128159 ms error= False session be18b257-a696-4a58-a32e-1ef8020a8d73
```

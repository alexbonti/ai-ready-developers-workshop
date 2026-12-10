# 03-fixed-prompt

```text
[tool] Bash {"command": "cd \"<taskflow>\" && git branch --show-current && git worktree add .claude/worktree
[tool] Read {"file_path": "<taskflow>\\.claude\\worktrees\\proof\\.claude\\skills\\prove-it-works\
[tool] Bash {"command": "git diff main...HEAD --stat; git status --short; cat package.json; ls; ls node_modules 2>/dev/null | head -3; cat .gitignore", "description": "Insp
[tool] Bash {"command": "git diff main...HEAD -- src tests; cat AGENTS.md | head -60", "description": "Show source and test diff, read AGENTS.md"}
[tool] Bash {"command": "npm ci 2>&1 | tail -5; node -v", "description": "Install dependencies in the worktree", "timeout": 300000}
Worktree is ready and dependencies are installed. Next I'm running the proof checks: red then green, a deliberate break, a live server, and the full gate.
[tool] Bash {"command": "mkdir -p proof/raw\n{ echo '$ git restore --source=main --worktree -- src'; git restore --source=main --worktree -- src; echo '$ git status --short
[tool] Bash {"command": "head -8 proof/raw/1-red.txt; grep -E \"\u2713|\u00d7|FAIL\" proof/raw/1-red.txt | head\n{ echo \"$ sed -i 's/if (status !== null) criteria.status =
Now the real path on port 4311.
[tool] Bash {"command": "netstat -ano | grep -E \":4311 .*LISTEN\" || echo \"4311 free\"", "description": "Check port 4311 is free"}
[tool] Read {"file_path": "<taskflow>\\.claude\\worktrees\\proof\\src\\server.ts"}
[tool] Bash {"command": "( PORT=4311 npm run dev > proof/raw/server.log 2>&1 & )\nfor i in $(seq 1 30); do curl -s localhost:4311/health && break; sleep 1; done; echo\n{ ec
Works. Now stopping only the server I started (the listener on 4311 and its parent processes).
[tool] Bash {"command": "LPID=$(netstat -ano | grep -E \":4311 .*LISTEN\" | awk '{print $NF}' | head -1); echo \"listener pid=$LPID\"\npowershell -NoProfile -Command \"\\$p
[tool] Bash {"command": "PP=$(powershell -NoProfile -Command \"(Get-CimInstance Win32_Process -Filter 'ProcessId=33420').ParentProcessId\"); powershell -NoProfile -Command 
[tool] Bash {"command": "{ echo '$ taskkill //PID 21324 //T //F   (npm run dev started above, and its children)'; taskkill //PID 21324 //T //F 2>&1; sleep 1; echo '$ netsta
[tool] Bash {"command": "{ echo '$ powershell: taskkill /PID 21324 /T /F   (npm run dev started above, and its children)'; powershell -NoProfile -Command \"taskkill /PID 21
[tool] Bash {"command": "{ echo '$ npm run check'; npm run check 2>&1; echo \"exit=$?\"; } > proof/raw/4-check.txt; grep -vE \"^\\s*$\" proof/raw/4-check.txt | sed 's/\\x1b
All checks are done and the tree is clean. Writing the report now.
[tool] Write {"file_path": "<taskflow>\\.claude\\worktrees\\proof\\.scratch\\build-report.mjs", "co
[tool] Bash {"command": "node .scratch/build-report.mjs && git status --short --ignored | grep -v node_modules; ls proof proof/raw\ncd ../../.. && pwd && ls -d proof 2>/dev
[tool] Bash {"command": "cp -r .claude/worktrees/proof/proof ./proof && ls proof proof/raw && git status --short", "description": "Copy the proof folder to the repo root"}
Your slice passes every check I ran. I did all the work in a separate worktree (`.claude/worktrees/proof`) and wrote the report to `proof/report.html`. That folder is now also copied to the repo root, along with the saved output of each check in `proof/raw/`.

`git log --oneline -3` in the worktree:
```
bef203c feat(filters): save a filter and apply it with GET /tasks?filter=<id> (Lab 2.4)
1fe56dd docs: glossary and ADR for saved filters (Lab 2.2)
c61f091 chore: probe the repo at session start
```
`git worktree add` with no branch name made a new branch, `proof`, at the same commit as `module-2`.

| Check | Result |
|---|---|
| 1. Red, then green | With your code in `src/` reverted to main and the tests kept, all 3 new tests fail. With your code back, all 3 pass. |
| 2. Deliberate break | I removed the line that saves `status` in `src/routes/filters.ts`. Only "applies a saved status filter" failed; the other 26 tests passed. I then undid the edit and `git diff HEAD` was empty. |
| 3. Real app on port 4311 | Saving a filter returned 201 with a `flt_` id. `GET /tasks?filter=<id>` returned 200 with only the Support task. An unknown filter id returned 404 and an invalid status returned 400. I stopped only the server I started, and port 4311 is free again. |
| 4. `npm run check` | Typecheck, the rules check and all 27 tests passed. |

**What I could not check** (also listed in the report):
- **Lint:** `npm run lint` is listed in AGENTS.md, but `package.json` has no lint script and ESLint isn't installed, so it can't be run.
- **Combining filters:** whether `?filter=` can be used together with `?projectId=` or `?status=` is still an open TODO in `src/routes/tasks.ts`. Right now the other parameters are ignored, and no test fixes either behaviour.
- **Input checks on saving a filter:** no tests cover a missing name, a body that isn't a JSON object, or an invalid status. I only tried the invalid status, by hand.
- **Other cases:** a filter with both project and status, or with a project that doesn't exist, is not tested. I also tried only one deliberate break.

The worktree and its `proof` branch are still there. Your main checkout is unchanged apart from the new `proof/` folder, which git ignores.
[result] 110322 ms error= False session ced849b0-1774-4433-b48e-853a35b15572
```

# Step 2: prove it (in the worktree)

Step 025 of the run · Claude prompt · exit 0

## Prompt

```text
/prove-it-works
```

## What Claude did and said

```text
I'll start by finding the change.
[tool] Bash git log --oneline main..HEAD; git status --short; git diff main...HEAD --stat; cat package.json
[tool] Bash git diff main...HEAD -- src tests; cat .gitignore 2>/dev/null; ls; ls node_modules | head -3
No `node_modules` in this worktree. Let me check AGENTS.md and the server's port handling, then install.
[tool] Bash cat AGENTS.md; sed -n 1,60p src/server.ts
Note: AGENTS.md mentions `npm run lint` and `npm run tests`, which aren't in package.json; the skill's gate is `npm run check`, so I'll use that. Installing dependencies:
[tool] Bash npm ci 2>&1 | tail -5; git status --short
Tree is clean. Check 1 — red, then green: revert only `src/` to `main`, keep the test, run it, restore, run again.
[tool] Bash mkdir -p proof
{
echo '$ git checkout main -- src && git status --short'
git checkout main -- src && git status --short

[tool] Bash export NO_COLOR=1 FORCE_COLOR=0
{
echo "\$ sed -i 's/if (status !== null) criteria.status = status;/\/\/ BREAK: status d
[tool] Bash netstat -ano | grep -E ':4311\s' || echo "port 4311 free"
[tool] Bash PORT=4311 npm run dev > proof/server.log 2>&1
[tool] Bash for i in $(seq 1 30); do curl -s localhost:4311/health && break; node -e "setTimeout(()=>{},500)"; done; echo
B=localhos
Real path works. Now I'll stop only the server I started: the process listening on 4311 and its parent tree.
[tool] Bash PID=$(netstat -ano | grep -E ':4311\s.*LISTENING' | awk '{print $NF}' | head -1); echo "listener pid: $PID"
powershell -
It's this worktree's tsx process. Checking the parent chain so I can stop the whole `npm run dev` tree:
[tool] Bash powershell -NoProfile -Command "foreach(\$p in 3772){ \$x=Get-CimInstance Win32_Process -Filter \"ProcessId=\$p\"; \$x |
[tool] Bash powershell -NoProfile -Command "(Get-CimInstance Win32_Process -Filter 'ProcessId=30936').CommandLine"
taskkill //PID 30
[tool] Bash MSYS_NO_PATHCONV=1 taskkill /PID 30936 /T /F; netstat -ano | grep -E ':4311\s.*LISTENING' || echo "port 4311 no longer l
Server stopped (exit 1 is from the forced kill). Check 4 — the full gate:
[tool] Bash export NO_COLOR=1 FORCE_COLOR=0
{ echo '$ npm run check'; npm run check 2>&1; echo "exit code: $?"; } > proof/4-check.tx
Gate green, tree clean. One more look before writing the report: AGENTS.md asks new endpoints to be documented in `fixtures/sample-requests.http`.
[tool] Grep {"pattern":"saved-filters|filter=","path":"fixtures","output_mode":"content"}
Not documented there. Now I'll write the report. The generator goes in `.scratch/` (gitignored); it HTML-escapes the saved outputs and strips terminal colour codes only.
[tool] Write {"file_path":"<scratch>
[tool] Bash node .scratch/build-report.mjs && grep -c 'http' proof/report.html; grep -o '<script\|<link\|@import\|src="http' proof/r
The saved-filters change works: all 6 checks passed, and one extra probe found a test gap. The report is at `proof/report.html`, a single self-contained file that is gitignored and not committed.

| Check | Result |
|---|---|
| 1. Red, then green | ✔ With `src/` reverted to `main`, both new tests fail. With the change restored, both pass. |
| 2. Deliberate break | ✔ I stopped `POST /saved-filters` saving the status criterion. The HTTP test turned red because a done task leaked into the results. The store-level test stayed green, which is expected since it skips the route. |
| 3. Real path | ✔ On `PORT=4311 npm run dev`: saving a filter returns 201, running it returns 200 with only the matching task, an unknown id returns 404, and a bad status returns 400. I stopped only that server tree, and port 4311 is closed. |
| 4. Full gate | ✔ `npm run check` passes: typecheck, all 4 repo rules, and 26/26 tests. |

**Finding:** when I switched off status validation in `POST /saved-filters`, all 26 tests still passed. No test covers any error path of the new endpoints: bad body, missing name, bad criteria, bad status, or the 404 for an unknown filter. AGENTS.md asks for at least one failure path per endpoint. I checked the 400 and 404 responses by hand only.

**What I could not check:**
- **Lint:** AGENTS.md lists `npm run lint` and `npm run tests`, but neither script exists in package.json and ESLint isn't installed, so lint wasn't run. The tests ran under `npm test` as part of the gate.
- **Error paths:** I didn't try the other error paths at all (non-object body, blank name, non-object criteria).
- **Docs:** `fixtures/sample-requests.http` has no saved-filter requests, though AGENTS.md asks for new endpoints to be documented there.
- **Restart:** saved filters are lost when the server restarts, by design of the in-memory store. I didn't test this.

**One to re-run by hand:** check 3. Save a filter with `status: "todo"`, run `GET /tasks?filter=<id>`, and confirm a done task in the same project is not returned.

The working tree is as I found it, except for the gitignored `node_modules/`, `proof/` and `.scratch/build-report.mjs` (the script that builds the report). Its only edit to the outputs is stripping terminal colour codes from the check 1 output, and the report says so.

**Proposed fix (not applied):** AGENTS.md's commands section should either drop `npm run lint` and `npm run tests` or add them as scripts. As it stands, an agent following its checklist will run commands that don't exist.

--- turn: 134 s, 18 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0
```

Full transcript (stream-json): `transcripts/025.jsonl.gz`

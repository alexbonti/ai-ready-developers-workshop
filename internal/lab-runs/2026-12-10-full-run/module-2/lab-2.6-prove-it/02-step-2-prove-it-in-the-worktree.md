# Step 2: prove it (in the worktree)

Step 073 of the run · Claude prompt · exit 0

## Prompt

```text
/prove-it-works
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"926b6abe-e4e1-4c62-9803-9fe2c501cceb","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid"
[HOOK EVENT] hook_progress {"type":"system","subtype":"hook_progress","hook_id":"926b6abe-e4e1-4c62-9803-9fe2c501cceb","hook_name":"SessionStart:startup","hook_event":"SessionStart","stdo
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"926b6abe-e4e1-4c62-9803-9fe2c501cceb","hook_name":"SessionStart:startup","hook_event":"SessionStart","outp
[tool] Bash git log --oneline main..HEAD; echo ---; git diff main...HEAD --stat; echo ---; git status --short; cat package.json
[tool] Bash git diff main...HEAD -- src fixtures; cat tests/saved-filters.test.ts; ls node_modules | head -3; cat AGENTS.md
[tool] Bash ls; ls package-lock.json && npm ci 2>&1 | tail -5; node --version
Dependencies installed. Check 1: red, then green. I'll put main's source back (keeping the new test), run it, then restore.
[tool] Bash mkdir -p proof; ( set -x; git checkout main -- src; rm src/domain/criteria.ts src/routes/saved-filters.ts; git status --
[tool] Bash grep -E "✓|×|FAIL" proof/01-red.txt | sed 's/\x1b\[[0-9;]*m//g' | head -40; git status --short
[tool] Bash export NO_COLOR=1; ( set -x; sed -i 's/if (projectId !== null || status !== null) {/if (projectId !== null \&\& status !
The break turned 2 tests red (400 expected, 200 received) and the undo left `git diff HEAD` empty. Check 3, the real path: let me confirm the server reads `PORT` before starting it.
[tool] Bash grep -n "PORT\|listen\|health" src/server.ts; git check-ignore -v proof || echo "proof/ not ignored"; (netstat -ano | gr
[tool] Bash PORT=4311 npm run dev > proof/03-server.log 2>&1 &
echo "started shell pid $!"
[tool] Bash for i in $(seq 1 30); do curl -s localhost:4311/health && break; sleep 0.5; done; echo; netstat -ano | grep ":4311 .*LIS
[tool] Bash B=localhost:4311
run() { echo "\$ $*"; "$@"; echo; echo; }
{
run curl -s -i $B/health
P=$(curl -s -X POST $B/projects -H
The live server behaves as the tests say. Now I'll stop only the server I started (PID 26616 on 4311, plus its tsx watch parent).
[tool] Bash wmic process where "ProcessId=26616" get ParentProcessId,CommandLine 2>/dev/null || powershell -NoProfile -c "Get-CimIns
[tool] Bash powershell -NoProfile -c "Get-CimInstance Win32_Process -Filter 'ProcessId=26616' | Format-List ProcessId,ParentProcessI
[tool] Bash powershell -NoProfile -c "Get-CimInstance Win32_Process -Filter 'ProcessId=30108' | Format-List ProcessId,ParentProcessI
Both are from this worktree's `npm run dev`. I'll stop that process tree and confirm the port is free.
[tool] Bash { echo '$ taskkill //PID 30108 //T //F'; taskkill //PID 30108 //T //F; sleep 1; echo '$ curl -s -m 2 localhost:4311/heal
[tool] Bash { echo '$ powershell Stop-Process -Id 26616,30108 -Force'; powershell -NoProfile -c "Stop-Process -Id 26616,30108 -Force
Server stopped. Check 4, the full gate:
[tool] Bash export NO_COLOR=1; npm run check > proof/04-check.txt 2>&1; echo "exit=$?" >> proof/04-check.txt; cat proof/04-check.txt
All 4 checks pass. Now I'll build the report. Let me check output sizes so I know what needs trimming.
[tool] Bash wc -l proof/*.txt proof/*.log
[tool] Write {"file_path":"<scratch>
[tool] Bash node proof/build.mjs && grep -c "<script\|https\?://fonts" proof/report.html; grep -o 'class="mark [a-z]*"' proof/report
The saved-filters change on `proof` holds up: all four checks I ran passed. The full report is at `proof/report.html`. It's one self-contained file, and `proof/` is git-ignored.

| Check | Result |
|---|---|
| 1. Red, then green | **Pass.** With `src/` put back to `main` and the new test kept, all 15 new tests failed. With the change restored, all 15 passed. |
| 2. Deliberate break | **Pass.** I changed `\|\|` to `&&` in the guard in `src/routes/tasks.ts` that stops `filter=` being combined with `projectId`/`status`. 2 tests turned red (expected 400, got 200). After undoing it, `git diff HEAD` was empty. |
| 3. Real path | **Pass.** On port 4311, saving a filter returned 201, listing filters returned 200, and `?filter=<id>` returned only the matching task. An unknown id, `filter` combined with `status`, and a bad status each returned 400; a duplicate name returned 409. Plain `?status=todo` still works. |
| 4. Full gate | **Pass.** `npm run check`: typecheck, the 4 repo rules, and 39/39 tests. |

**Not checked (also listed in the report):**
- **The first check is weaker than it looks.** On `main` the `/saved-filters` route doesn't exist, so most tests failed with a 404 rather than on the rule each one is named after. Only the combine guard is proven to have a test that catches it breaking. The other rules weren't broken one at a time: empty criteria, unknown key, unknown project, blank or too-long name, and duplicate name.
- **Untested edges:**
  - a name of exactly 120 characters, the length limit;
  - whether `createSavedFilter` stores a copy of the criteria rather than the caller's object.
- **Not run:**
  - `fixtures/sample-requests.http`, which needs a REST-client extension (the curl calls follow the same steps);
  - the ADR and glossary weren't compared against the code;
  - only Windows and Node 22 were tested;
  - `npm ci` printed audit warnings that I didn't look into.

**To re-run by hand:** start `PORT=4311 npm run dev` and save a filter. Then call `GET /tasks?filter=<id>` without and with `&status=todo`: expect 200 with only matching tasks, then 400.

**Housekeeping:**
- I installed `node_modules` with `npm ci`; it's ignored by git. The working tree is otherwise clean.
- I stopped only the server I started (both processes from this worktree), and nothing is listening on 4311. My first stop attempt used a malformed `taskkill` command and did nothing; the report shows both attempts.
- To rebuild the report from the captured outputs, run `node proof/build.mjs`.

--- turn: 191 s, 20 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 3
```

Full transcript (stream-json): `transcripts/073.jsonl.gz`

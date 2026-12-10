# Lab 2.6 · Prove it: the conversation

Every prompt (typed by the attendee, or a scripted answer) and what Claude said back, in order.
Tool calls are left out; the step pages and transcripts have them.

## Step 2: prove it (in the worktree)

**Prompt:**

```text
/prove-it-works
```

**Claude:**

Dependencies installed. Check 1: red, then green. I'll put main's source back (keeping the new test), run it, then restore.
The break turned 2 tests red (400 expected, 200 received) and the undo left `git diff HEAD` empty. Check 3, the real path: let me confirm the server reads `PORT` before starting it.
echo "started shell pid $!"
run() { echo "\$ $*"; "$@"; echo; echo; }
{
run curl -s -i $B/health
P=$(curl -s -X POST $B/projects -H
The live server behaves as the tests say. Now I'll stop only the server I started (PID 26616 on 4311, plus its tsx watch parent).
Both are from this worktree's `npm run dev`. I'll stop that process tree and confirm the port is free.
Server stopped. Check 4, the full gate:
All 4 checks pass. Now I'll build the report. Let me check output sizes so I know what needs trimming.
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

---

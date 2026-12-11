# Run 1

Times (s): 24-0 34 24-1 64 24-commit 9 25-review 78 25-fix 36 

## Reviewer

The reviewer finished. The main path works, but saving a filter accepts bad input without complaint, and the only test is the success case. The reviewer ran `tests/saved-filters.test.ts` (1 test, passed) but not the full suite, lint or typecheck. I checked the main finding against the code and it holds.

**Fix before merging**

1. **A mistyped status is dropped without an error** (`src/routes/saved-filters.ts:25`). Saving `{projectId: P, status: "dun"}` returns 201 and stores only `{projectId: P}`, so the filter returns every task in P, done ones included. `GET /tasks?status=dun` already returns 400; saving should do the same.
2. **Missing or wrong-type criteria turn into "match everything"** (`saved-filters.ts:19`, `:22`). `criteria: "Support"`, no `criteria` key, or `projectId: 123` all save as `{}` and return every task. Expected: 400.
3. **The name isn't checked** (`saved-filters.ts:18`). An empty name is saved as `""`, there's no length limit, and duplicate names are accepted even though ADR 0003 says names are unique across the workspace. Expected: 400 for an empty name, 409 for a duplicate.
4. **An unknown `projectId` is accepted**, so the filter always returns `[]`. `POST /tasks` rejects unknown projects. The brief's question about deleted projects is still open, so either add a check or leave a `TODO(owner)`.

**Missing tests and process rules**
- There's no failure-path test, which `AGENTS.md:83` requires. `GET /tasks?filter=flt_nope` → 404 isn't covered.
- `?filter=` with an empty value returns 404 instead of being ignored.
- When `filter` is present, other parameters are silently dropped: `?filter=<id>&status=garbage` returns 200. The TODO notes this is undecided, but no test pins the behaviour. Rejecting the mix with 400 until it's decided would be safer.
- The new endpoints aren't in `fixtures/sample-requests.http` (`AGENTS.md:84`).
- The test helpers never check response status codes, so when setup breaks, the failure shows up far from the cause.

**Outside the slice**
- Commit 4a15685 adds a session-start hook to the shared `.claude/settings.json` that runs `scripts/probe.sh` for anyone who opens the repo in Claude Code. The script only reads state today, but it has nothing to do with saved filters and it runs code from the repo on every contributor's machine. The reviewer suggests moving it to its own deliberate change.

**What's fine:** the main test would catch the filter being ignored or only half applied. The id lookup is safe. Leaving list and delete out is fine for one slice.

I can fix items 1–3 and add the failure-path tests test-first if you want.

## Fix the first point, then commit

I fixed the first point and committed it as `486e483` on `module-2`.

- **Fix** (`src/routes/saved-filters.ts:25`): saving a filter with an unknown status now returns 400 with `status must be one of todo, doing, done`, the same message `GET /tasks?status=` gives. Before, it returned 201 and silently dropped the status.
- **Test:** I added a case to `tests/saved-filters.test.ts` that saves `status: "dun"` and expects that 400. Before the fix it failed, getting 201; after the fix it passes.
- **Checks:** the full test suite passes (26 tests) and `npm run typecheck` is clean.

I left the untracked `.claude/agents/` folder out of the commit. The other review points are still open, including the session-start hook in `.claude/settings.json`.

## git after Lab 2.5

```text
486e483 fix: reject an unknown status when saving a filter
d2a3a6e feat: run a saved filter through GET /tasks?filter=<id>
c447b48 docs: glossary and ADR for saved filters (Lab 2.2)
?? .claude/agents/
    
    Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

 src/routes/saved-filters.ts |  5 ++++-
 tests/saved-filters.test.ts | 20 ++++++++++++++++++++
 2 files changed, 24 insertions(+), 1 deletion(-)
check 0
```

# Run 2

Times (s): 24-0 92 24-commit 9 25-review 88 25-fix 33 

## Reviewer

Your slice basically works, but it allows duplicate filter names, which the ADR on this same branch rules out. Most of the error handling also has no tests. The reviewer ran `npm test` (all 26 pass) and `npm run typecheck` (clean). `npm run lint` fails because `package.json` has no `lint` script, though `AGENTS.md` asks for one. That was already missing on `main`.

**Fix before merging**
1. **Duplicate names get through.** ADR 0003 says names are unique across the workspace, but `POST /filters` never checks (`src/routes/filters.ts:18-33`). Posting the same name twice returns 201 both times. I checked this against the code and the ADR myself. There's already a `conflict()` helper (409) in `src/http/respond.ts`.
2. **The `projectId` part of a filter isn't really tested.** In the happy-path test, the only `doing` task is already in the right project. The test would still pass if `projectId` were dropped. Add a `doing` task in another project and check that it's left out.
3. **Bad or unknown criteria are silently dropped.** `criteria: {status: 5}` or `{priority: "high"}` (the brief's own example) is saved as `{}`, so the filter matches every task. These should probably return 400.

**Gaps in the tests**
- **Extra query params are ignored.** `?filter=<id>&status=done` drops `status` without saying so (`src/routes/tasks.ts:72-77`). Pick a rule (ignore, merge or reject) and test it.
- **Failure paths for `POST /filters` aren't tested:** a body that isn't an object, a blank name, missing criteria, an invalid status. `AGENTS.md` wants at least one per new endpoint.
- **Some tests don't check enough.** The test never checks the status or body that `POST /filters` returns. The 404 test checks the status code but not the `{error: {code: "not_found"}}` body.
- **A filter pointing at an unknown or deleted project is accepted**, and running it returns `[]`. The brief raises this case, but nothing decides or tests it.

**Scope and repo rules**
- **The session-start hook doesn't belong in this PR.** Commit d0f46d0 adds `scripts/probe.sh` and the hook in `.claude/settings.json`. It looks like course setup, not part of saved filters, so split it out. The reviewer read the script and says it only reads repo state.
- **No TODO for deferred parts.** The ADR also covers list and delete, which you didn't build. That's a fair slice, but `AGENTS.md` asks for a `TODO(owner):` note when you defer.
- **No examples for the new endpoints.** Neither `POST /filters` nor `GET /tasks?filter=` has one in `fixtures/sample-requests.http`, which `AGENTS.md` requires.

**Minor:** filter names have no length limit (task titles stop at 120 characters). The store also hands back its own filter object rather than a copy, so a caller could change a saved filter. That last one copies what `saveTask` already does.

The reviewer said the route order, the 404 handling, the `flt_` id prefix and reusing `TaskFilter` are all fine. I'd start with the uniqueness check and the `projectId` test. Want me to do those test-first?

## Fix the first point, then commit

I fixed the duplicate-name problem and committed it as `0dec41b` on `module-2`.

**The fix:** `POST /filters` now returns 409 with `{error: {code: "conflict"}}` when a filter with that name already exists. That's the rule ADR 0003 sets. It works the same way `POST /projects` handles duplicate project names.
- `src/store/memory.ts`: new `findSavedFilterByName`, which looks up a filter by name.
- `src/routes/filters.ts`: checks the name before creating the filter, with a comment pointing to the ADR.
- `tests/saved-filters.test.ts`: new test that creates "Support", then expects 409 when it's posted again.

I wrote the test first, and it failed as expected (got 201, wanted 409). After the fix, `npm test` passes (27 of 27) and `npm run typecheck` is clean.

Name matching is exact and case-sensitive, so "Support" and "support" both get in, just as with project names.

The commit has only those three files. The untracked `.claude/agents/` folder is still uncommitted.

## git after Lab 2.5

```text
0dec41b fix: reject duplicate saved filter names with 409
e10943f feat: run saved filters through GET /tasks?filter=<id>
5dea1cc docs: glossary and ADR for saved filters (Lab 2.2)
?? .claude/agents/
    Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

 src/routes/filters.ts       |  6 +++++-
 src/store/memory.ts         |  4 ++++
 tests/saved-filters.test.ts | 11 +++++++++++
 3 files changed, 20 insertions(+), 1 deletion(-)
check 0
```

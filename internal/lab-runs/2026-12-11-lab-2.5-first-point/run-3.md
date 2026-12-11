# Run 3

Times (s): 24-0 102 24-commit 8 25-review 83 25-fix 43 

## Reviewer

The reviewer finished. Your slice works for the happy path, but saving a filter accepts criteria it can't use, and the tests would miss most ways `POST /filters` could break. The reviewer couldn't run the tests, typecheck or lint because they needed permission approval, so everything below comes from reading the code. I checked the top finding in `src/routes/filters.ts` myself and it holds.

**Must fix**
1. **Bad criteria become a filter that returns every task** (`src/routes/filters.ts:20-30`). Keys other than `status` or `projectId` are dropped silently, and so is any non-string value or `"criteria": null`. That includes the brief's own example, `{ "priority": "high" }`. Each one saves as `criteria: {}`, and `GET /tasks?filter=<id>` then returns everything. It should return 400 for unknown keys or non-string values.
2. **Names aren't unique.** ADR 0003 says names are unique across the workspace, but posting the same name twice gives 201 both times.
3. **`filter` combined with other query parameters** (`src/routes/tasks.ts:36-41`). With `?filter=<id>&status=blocked` or `&projectId=X`, the extra parameter is ignored and you get 200 with the full saved set. Without `filter`, the same `status=blocked` returns 400. Either reject the mix or merge the two.

**Should fix**
- An unknown `projectId` is accepted with 201 and the filter quietly returns `[]`. `POST /tasks` rejects the same input. The brief also asks what happens when a filter's project is deleted, and that's unanswered. AGENTS.md says an open question like that needs a `TODO(owner):`, and there isn't one.
- Filter names have no length limit. Projects and task titles cap at 120 characters.

**Tests** (`tests/tasks.test.ts`)
- The happy-path test never checks that `POST /filters` returned 201.
- It only covers `status`. If line 25 (the `projectId` copy) were deleted, no test would fail.
- The 404 test checks the status code but not the `{ error: { code, message } }` body shape that AGENTS.md requires.
- Nothing tests a `POST /filters` that should fail: a non-object body, a blank name, criteria that aren't an object, an invalid status, or a duplicate name.

**Scope**
- `.claude/settings.json` and `scripts/probe.sh` add a hook that runs a 106-line script every time Claude Code starts in this repo. They have nothing to do with saved filters. The script looks read-only, but it should get its own PR and review.
- The glossary entries Open, Overdue and Week aren't used by this slice. That's minor.
- The ADR describes list, get and delete for filters, but only create and run are built. Say in the PR description that the rest is deferred.

Want me to fix items 1–3 and tighten the tests, test-first?

## Fix the first point, then commit

I fixed it and committed it as `642b011` on `module-2`. `POST /filters` now returns 400 for criteria it can't use, so those requests no longer save a filter that matches every task.

**What it rejects** (`src/routes/filters.ts`):
- unknown keys, such as `priority` or `projectid` in the wrong case; the error message lists the allowed keys
- a `status` or `projectId` that isn't a string
- `"criteria": null`

A request with no `criteria` field still saves a filter that matches every task, as before. The reviewer said that should either be stated as intended or rejected, so tell me if you'd rather it return 400 too.

**Tests:** I added one test per rejected case to `tests/tasks.test.ts`, each checking the status code and the error body. All 5 failed before the fix. The full suite now passes (31 tests), and so does `npm run typecheck`. Lint didn't run because `package.json` has no `lint` script, even though AGENTS.md lists `npm run lint`.

The commit includes only those two files. The untracked `.claude/agents/` folder is still uncommitted. The other review points (unique filter names, `filter` combined with other query parameters, the probe hook) are still open.

## git after Lab 2.5

```text
642b011 reject saved filter criteria that would match every task
f593bd6 feat: run saved filters through GET /tasks?filter=<id>
57ecd05 docs: glossary and ADR for saved filters (Lab 2.2)
?? .claude/agents/
    
    Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

 src/routes/filters.ts | 16 +++++++++++++++-
 tests/tasks.test.ts   | 19 +++++++++++++++++++
 2 files changed, 34 insertions(+), 1 deletion(-)
check 0
```

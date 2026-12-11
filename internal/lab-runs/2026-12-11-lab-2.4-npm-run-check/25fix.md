# 25fix (38 s)

I fixed the first point and committed it as `b1669cd` on `module-2`. When you save a filter, `POST /filters` now returns 400 if the criteria contain anything it can't handle. Before, it dropped those keys without telling you and saved a filter that matched every task.

**What it rejects now** (`src/routes/filters.ts`):
- **Criteria keys other than `projectId` and `status`:** for example, `{"priority":"high"}` returns `unsupported criteria: priority`.
- **`projectId` or `status` values that aren't strings:** for example, `5` or `["todo","doing"]` returns `<key> must be a string`.

**Tests:** I added three to `tests/tasks.test.ts`, one for each rejected input, and they failed before the fix. Now the full suite passes (28/28), and so do `typecheck` and `check:rules`. I couldn't run `npm run lint` because that script doesn't exist in the repo.

The untracked `.claude/agents/` folder is still left out of the commit. Bug 2 (duplicate filter names) and the other review points are still open.
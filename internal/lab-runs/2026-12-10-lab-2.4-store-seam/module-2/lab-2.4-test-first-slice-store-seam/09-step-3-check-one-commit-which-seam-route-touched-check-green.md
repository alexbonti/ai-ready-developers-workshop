# Step 3: check (one commit? which seam? route touched? check green?)

Step 014 of the run · shell command · exit 0

## Command

```bash
git restore .claude/settings.json; git log --oneline -3; git show --stat --format= HEAD | tail -8; echo '--- tests call:'; git show HEAD -- tests | grep -oE 'request\(|fetch\(|app\.|createStore|store\.[a-zA-Z]+\(|GET /tasks|/tasks\?filter' | sort | uniq -c; npm run check 2>&1 | grep -E 'Tests |All rules|FAIL'
```

## Output

```text
0dba192 feat: add saved filters and run them via GET /tasks?filter=<id>
d9e413d docs: glossary and ADR for saved filters (Lab 2.2)
be26777 chore: add skills for Module 2
 src/routes/saved-filters.ts |  36 +++++++++++++++
 src/routes/tasks.ts         |   8 ++++
 src/server.ts               |   2 +
 src/store/memory.ts         |  26 +++++++++++
 tests/saved-filters.test.ts | 109 ++++++++++++++++++++++++++++++++++++++++++++
 5 files changed, 181 insertions(+)
--- tests call:
      1 /tasks?filter
      3 fetch(
      3 GET /tasks
      2 store.createProject(
      1 store.createSavedFilter(
      2 store.reset(
      1 store.runSavedFilter(
      1 store.saveTask(
All rules passed.
[2m      Tests [22m [1m[32m26 passed[39m[22m[90m (26)[39m
```

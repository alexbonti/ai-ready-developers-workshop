# Step 2: navigator runs npm test before any code (red?)

Step 009 of the run · shell command · exit 0

## Command

```bash
git status --short; npm test 2>&1 | grep -E '✓|×|FAIL|Tests ' | sed 's/\x1b\[[0-9;]*m//g' | tail -12
```

## Output

```text
 M .claude/settings.json
?? tests/saved-filters.test.ts
 ✓ tests/dates.test.ts (4 tests) 6ms
   × saved filters > running a saved filter returns only the tasks its criteria match 7ms
 ✓ tests/health.test.ts (3 tests) 81ms
 ✓ tests/projects.test.ts (4 tests) 136ms
 ✓ tests/tasks.test.ts (13 tests) 566ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  tests/saved-filters.test.ts > saved filters > running a saved filter returns only the tasks its criteria match
      Tests  1 failed | 24 passed (25)
```

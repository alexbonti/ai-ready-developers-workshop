# Step 2: the commits, each checked on its own

Step 096 of the run · shell command · exit 0

## Command

```bash
git restore .claude/settings.json; git log --oneline main..HEAD; for c in $(git rev-list --reverse main..HEAD); do git checkout -q $c && echo "$(git log --oneline -1) -> $(npm run check >/dev/null 2>&1 && echo pass || echo FAIL)"; done; git checkout -q split-dump; git show --stat --format= main..HEAD -- .claude | head -3
```

## Output

```text
8505819 replay imports by idempotency key
3b7eb6c add POST /imports with dry run
9689f0e add CSV parsing and import planning
9689f0e add CSV parsing and import planning -> pass
3b7eb6c add POST /imports with dry run -> pass
8505819 replay imports by idempotency key -> pass
```

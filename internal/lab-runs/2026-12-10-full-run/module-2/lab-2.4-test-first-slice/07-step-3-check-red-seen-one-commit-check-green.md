# Step 3: check (red seen? one commit? check green?)

Step 062 of the run · shell command · exit 0

## Command

```bash
git restore .claude/settings.json; git log --oneline -3; git show --stat --format= HEAD | tail -6; grep -ciE 'fail|red' <scratch>*.out | tail -0; npm run check 2>&1 | grep -E 'Tests |All rules|FAIL'
```

## Output

```text
8de516e docs(agents): point checks at scripts that exist
bc86acc feat(saved-filters): save criteria and apply them with GET /tasks?filter=<id>
9c30c92 docs: glossary and ADR for saved filters
 AGENTS.md | 9 ++++-----
 1 file changed, 4 insertions(+), 5 deletions(-)
All rules passed.
[2m      Tests [22m [1m[32m39 passed[39m[22m[90m (39)[39m
```

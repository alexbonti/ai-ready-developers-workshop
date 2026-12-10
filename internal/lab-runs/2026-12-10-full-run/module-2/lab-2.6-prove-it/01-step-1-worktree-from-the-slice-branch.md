# Step 1: worktree from the slice branch

Step 072 of the run · shell command · exit 0

## Command

```bash
git worktree add -q .claude/worktrees/proof && git -C .claude/worktrees/proof log --oneline -3
```

## Output

```text
8de516e docs(agents): point checks at scripts that exist
bc86acc feat(saved-filters): save criteria and apply them with GET /tasks?filter=<id>
9c30c92 docs: glossary and ADR for saved filters
```

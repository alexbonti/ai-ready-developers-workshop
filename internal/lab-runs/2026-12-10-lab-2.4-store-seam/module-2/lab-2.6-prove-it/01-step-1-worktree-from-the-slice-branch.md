# Step 1: worktree from the slice branch

Step 024 of the run · shell command · exit 0

## Command

```bash
git worktree add -q .claude/worktrees/proof && git -C .claude/worktrees/proof log --oneline -3
```

## Output

```text
0dba192 feat: add saved filters and run them via GET /tasks?filter=<id>
d9e413d docs: glossary and ADR for saved filters (Lab 2.2)
be26777 chore: add skills for Module 2
```

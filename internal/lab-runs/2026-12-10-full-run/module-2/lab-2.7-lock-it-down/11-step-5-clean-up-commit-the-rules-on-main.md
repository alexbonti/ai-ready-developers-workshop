# Step 5: clean up, commit the rules on main

Step 089 of the run · shell command · exit 0

## Command

```bash
git restore src/ tests/ && git stash -u -q -- .claude/agents 2>/dev/null; git switch -q main && git add .claude/settings.json && git -c user.name=attendee -c user.email=attendee@example.invalid commit -q -m 'chore: deny git reset --hard, block finishing with a failing check' && git log --oneline -1 && git stash pop -q 2>/dev/null; git status --short
```

## Output

```text
34972ea chore: deny git reset --hard, block finishing with a failing check
```

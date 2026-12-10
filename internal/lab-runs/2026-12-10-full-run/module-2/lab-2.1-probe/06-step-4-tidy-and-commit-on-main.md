# Step 4: tidy and commit on main

Step 037 of the run · shell command · exit 0

## Command

```bash
bash scripts/tidy.sh >/dev/null 2>&1; git add scripts/probe.sh .claude/settings.json && git -c user.name=attendee -c user.email=attendee@example.invalid commit -q -m 'chore: probe the repo at session start' && git status --short && git log --oneline -1
```

## Output

```text
2985e41 chore: probe the repo at session start
```

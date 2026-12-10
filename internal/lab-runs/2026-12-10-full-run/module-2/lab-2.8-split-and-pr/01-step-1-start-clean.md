# Step 1: start clean

Step 092 of the run · shell command · exit 0

## Command

```bash
git switch -q main && git restore . && git clean -fd >/dev/null && git switch -c split-dump && git status --short && echo clean
```

## Output

```text
Switched to a new branch 'split-dump'
clean
```

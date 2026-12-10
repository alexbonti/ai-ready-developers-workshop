# Step 1: settings valid, hook present

Step 034 of the run · shell command · exit 0

## Command

```bash
node -e "JSON.parse(require('fs').readFileSync('.claude/settings.json'))" && grep -A3 SessionStart .claude/settings.json
```

## Output

```text
    "SessionStart": [
      {
        "hooks": [
          {
```

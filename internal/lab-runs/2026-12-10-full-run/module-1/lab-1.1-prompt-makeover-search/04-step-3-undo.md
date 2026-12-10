# Step 3: undo

Step 009 of the run · shell command · exit 0

## Command

```bash
git restore . && git clean -fd >/dev/null && git status --short && echo clean
```

## Output

```text
clean
```

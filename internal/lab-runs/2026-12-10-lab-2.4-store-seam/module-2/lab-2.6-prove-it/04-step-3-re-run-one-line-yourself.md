# Step 3: re-run one line yourself

Step 027 of the run · shell command · exit 0

## Command

```bash
npm run check 2>&1 | grep -E 'Tests |All rules'
```

## Output

```text
All rules passed.
[2m      Tests [22m [1m[32m26 passed[39m[22m[90m (26)[39m
```

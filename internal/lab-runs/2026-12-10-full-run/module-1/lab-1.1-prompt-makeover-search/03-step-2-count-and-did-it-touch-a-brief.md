# Step 2: count, and did it touch a brief?

Step 008 of the run · shell command · exit 0

## Command

```bash
echo choices: $(grep -cE '^ *([0-9]+[.)]|[-*]) ' <scratch>); git status --short; cat <scratch>/*.jsonl | grep -o 'briefs/brief-[0-9][^"\\ ]*' | sort | uniq -c; npm run check 2>&1 | grep -E 'Tests |All rules|FAIL|error TS' | head -4
```

## Output

```text
choices: 29
 M fixtures/sample-requests.http
 M src/routes/tasks.ts
 M src/store/memory.ts
 M tests/tasks.test.ts
      2 briefs/brief-1.md
      2 briefs/brief-2.md
      2 briefs/brief-3.md
All rules passed.
[2m      Tests [22m [1m[32m28 passed[39m[22m[90m (28)[39m
```

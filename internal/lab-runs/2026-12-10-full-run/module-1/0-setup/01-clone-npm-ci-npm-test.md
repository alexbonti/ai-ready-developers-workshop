# Clone, npm ci, npm test

Step 003 of the run · shell command · exit 0

## Command

```bash
git clone -q https://github.com/giatinhuynh/taskflow.git taskflow && cd taskflow && git log --oneline && npm ci --cache '<scratch>' --no-audit --no-fund 2>&1 | tail -2 && npm test 2>&1 | grep -E 'Tests '
```

## Output

```text
ce8dc22 docs: add workbooks
82f50ed chore: initial commit
npm notice To update run: npm install -g npm@12.2.3
npm notice
[2m      Tests [22m [1m[32m24 passed[39m[22m[90m (24)[39m
```

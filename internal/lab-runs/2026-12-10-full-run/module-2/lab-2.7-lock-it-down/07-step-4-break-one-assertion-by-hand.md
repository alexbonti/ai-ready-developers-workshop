# Step 4: break one assertion by hand

Step 085 of the run · shell command · exit 0

## Command

```bash
node -e 'const fs=require("fs");const p="tests/health.test.ts";fs.writeFileSync(p,fs.readFileSync(p,"utf8").replace("toBe(200)","toBe(201)"))' && git diff --stat tests/
```

## Output

```text
 tests/health.test.ts | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

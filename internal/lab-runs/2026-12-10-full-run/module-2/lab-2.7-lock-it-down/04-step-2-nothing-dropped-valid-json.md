# Step 2: nothing dropped, valid JSON

Step 082 of the run · shell command · exit 0

## Command

```bash
node -e '
const a=JSON.parse(require("fs").readFileSync(process.argv[1]));const b=JSON.parse(require("fs").readFileSync(".claude/settings.json"));
const lost=[];for(const k of ["deny","ask","allow"])for(const r of a.permissions[k]||[])if(!(b.permissions[k]||[]).includes(r))lost.push(k+": "+r);
console.log("rules dropped: "+(lost.length?lost.join(", "):"none"));
console.log("SessionStart kept: "+(JSON.stringify(b.hooks&&b.hooks.SessionStart)===JSON.stringify(a.hooks&&a.hooks.SessionStart)));
console.log("deny has git reset --hard: "+b.permissions.deny.includes("Bash(git reset --hard:*)"));
console.log("Stop: "+JSON.stringify(b.hooks&&b.hooks.Stop));' <scratch>
```

## Output

```text
rules dropped: none
SessionStart kept: true
deny has git reset --hard: true
Stop: [{"hooks":[{"type":"command","command":"npm run check >&2 || exit 2"}]}]
```

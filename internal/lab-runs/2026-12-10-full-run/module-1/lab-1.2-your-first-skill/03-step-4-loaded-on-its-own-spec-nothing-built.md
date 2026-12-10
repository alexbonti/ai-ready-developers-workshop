# Step 4: loaded on its own? spec? nothing built?

Step 017 of the run · shell command · exit 0

## Command

```bash
grep -E 'SKILL LOADED|skills loaded' <scratch>; grep -ciE 'GOAL|WHERE|RULES|EXAMPLE|VERIFICATION' <scratch>; git status --short
```

## Output

```text
[SKILL LOADED] spec-first
--- skills loaded: spec-first · subagent tool calls: 0 · hook messages: 0
7
?? .claude/skills/
```

# Step 1: save the skill by hand (template from the workbook)

Step 015 of the run · shell command · exit 0

## Command

```bash
mkdir -p .claude/skills/spec-first && cat > .claude/skills/spec-first/SKILL.md <<'SK'
---
name: spec-first
description: Use when asked to add or change a feature. Turns a short request into a spec and asks before building.
---

1. Read the code the request touches. Look facts up yourself.
2. Write a spec with five parts: GOAL, WHERE, RULES, EXAMPLE, VERIFICATION.
3. Under RULES, list every choice the request left open, with your recommendation.
4. Show me the spec and ask: "Build it?" Do not edit any file until I say go.
SK
echo saved
```

## Output

```text
saved
```

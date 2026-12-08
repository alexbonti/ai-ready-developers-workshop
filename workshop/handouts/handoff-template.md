# Handoff template

Write this when a session reaches its budget (about 150–200k tokens) and the work is not done. The
next agent starts lean: point at things, do not copy them.

```markdown
# HANDOFF: <ticket or feature>

Ticket: <link>
Spec: <path>
Decisions: <ADR or ticket links>
Done so far: <commit shas, one line each>
Next: <the one next step, test-first>
Open questions: <only the ones the next session must decide>
Load these skills: <names>
Check first: <the command that shows the real state, e.g. npm run check, git status>
```

## Rules

- Links, not pasted content. The spec and commits already exist.
- No state the next agent can measure ("tests pass", "branch is pushed"). Give the command instead.
- One next step, not a plan. The plan lives in the map and tickets.

# Skill template

Copy to `.claude/skills/<name>/SKILL.md` (shared with the repo) or `~/.claude/skills/<name>/SKILL.md`
(just you). Keep it short enough to read in a minute.

```markdown
---
name: <three-words-max>
description: Use when <the situation, in the words you would actually type>. <What it makes Claude do.>
---

<!-- When it applies, in one line. Delete if the description already says it. -->

1. <First step. A verb: read, ask, run, write.>
2. <Next step.>
3. <Next step.>

Stop when <the condition that means the skill is done>.

Never <the one shortcut the model will be tempted to take>.
```

## Checks before you save it

- [ ] The description says **when**, not what it is. "Use when the user asks to plan a feature" beats
      "A planning skill".
- [ ] Every line changes what Claude does. Advice ("write clean code") gets cut.
- [ ] There is a stop condition.
- [ ] You tested it from a fresh session with a normal sentence, without typing its name.

## Growing your kit

Add one skill when a pain repeats, use it for a week, edit it when it misfires, and delete what you
do not use. Every installed skill's description is in context every session.

Collections worth reading (pick by your task, none is best): `mattpocock/skills` (small, editable
engineering skills), `addyosmani/agent-skills` (the whole lifecycle, define → plan → build → verify →
review → ship, with a command per stage), Lauren Tan's `pstack` (one mode that routes to the right
playbook and checks the work; a Cursor plugin with community ports for Claude Code).

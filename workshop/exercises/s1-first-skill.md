# S1 · Your first skill

**Timebox:** 8 min · **Pairing:** pairs, swap driver at 4:00 · **Output artifact:** `.claude/skills/<name>/SKILL.md` plus the one sentence that made it load

## Goal

Turn a prompt you keep retyping into a skill, then prove that Claude loads it from an ordinary
request, without you typing its name.

## Inputs

- `handouts/skill-template.md` — the skeleton: front matter, when to use, steps, stop condition.
- Your own retyped prompt. If you have none, use one from the facilitator notes below.
- Optional reading: one short skill from [mattpocock/skills](https://github.com/mattpocock/skills),
  for example `grilling` or `tdd`, to see how a good one reads.
- `taskflow` on clean `main`, Claude Code open in `starter-repo/`.

## Steps

1. **Pick the prompt** (1 min). Something you have typed into an agent more than twice. Write it
   down unchanged.
2. **Write the description first** (2 min). Copy `handouts/skill-template.md` to
   `.claude/skills/<name>/SKILL.md`. The `description` decides when the skill loads, so write it as
   "Use when …" in the words you would actually type.
3. **Write the body** (1 min). Steps and rules only, no background. Add a stop condition. Keep it
   under 30 lines.
4. **Swap driver. Test it cold** (3 min). Start a fresh Claude Code session (`/clear` is not enough
   if the skills folder is new; restart). Type a normal request that should trigger it, without
   naming the skill. Watch whether Claude says it is using the skill.
5. **Fix the description** (1 min). If it did not load, the description is almost always the
   problem: rewrite it with the words from the request you just typed, restart, try again.

## Output artifact

The `SKILL.md`, and one line: "It loaded when I typed: …" or "It did not load because …".

## Success signal

The skill loads from an everyday sentence, and its steps change what Claude does: it asks the
question, runs the check, or follows the order you wrote.

## Hint

A description that says what the skill *is* ("A skill for planning") rarely fires. One that says
*when* to use it, in the user's words ("Use when the user asks to plan, design or scope a feature
before code"), usually does.

## Stretch

Install one skill from a public collection and read it before you run it. Mark one line you would
change for `taskflow`, change it, and say why.

## Debrief questions

1. What did you have to change in the description before it loaded?
2. Which line in the body changed Claude's behaviour the most?
3. Would this skill belong in the repo (shared with the team) or your home folder (just you)?

## Facilitator notes

**Fallback prompts if a pair has none.**

- "Before you build anything, ask me one question at a time until every decision is made."
- "Before you fix this bug, give me one command that reproduces it and goes red."
- "Show me the plan before editing. One change per turn." (from the prompt makeover)

**What good looks like.**

```markdown
---
name: plan-first
description: Use when the user asks to add, build or change a feature in taskflow. Interview them before any code.
---
1. Read AGENTS.md and the brief they point at.
2. Ask one question at a time. Look facts up yourself; ask only for decisions.
3. Stop when nothing is left to decide. Write the decisions as a short plan.
4. Show the plan. Do not edit files until the user says go.
```

**Watch for.** Skills that are a paragraph of advice ("write clean, well-tested code"). Ask: what
would Claude do differently because of this line? If nothing, cut it. Pairs who name the skill in
the test request: that proves nothing about the description; make them retest with a plain sentence.

**Why this matters later.** Module 2's loop is built from skills like this one, and Module 3's
"Skill and hook" exercise adds enforcement on top.

# Lab 1.2 · Your first skill

**8 min · pairs · swap who types at 4:00**

## What and why

A skill is a short file of steps that Claude loads by itself when your request matches it. If you
type the same instruction three times, save it once as a skill. In this lab you write one and check
that it loads without you naming it.

## Steps

1. **Pick something you keep typing.** No idea? Use one of these:
   - *"Before you build anything, ask me one question at a time until every decision is made."*
   - *"Before you fix a bug, give me one command that shows the bug failing."*
   - *"Show me the plan before editing. One change per turn."*

2. **Make the file.** Pick a short name, for example `plan-first`:

   ```bash
   mkdir -p .claude/skills/plan-first
   ```

   Create `.claude/skills/plan-first/SKILL.md` and fill in this template by hand:

   ```markdown
   ---
   name: plan-first
   description: Use when I ask to add, build or change a feature. Interview me before any code.
   ---

   1. Ask one question at a time.
   2. Look facts up yourself; ask me only for decisions.
   3. Stop when nothing is left to decide, and show me a short plan.
   4. Do not edit files until I say go.
   ```

   The **description** line decides when the skill loads. Write it as *"Use when …"*, in the words
   you'd really type.

3. **Swap who types. Test it.** Quit `claude` and start it again (a new skills folder needs a
   restart). Type a normal request, **without** the skill's name, for example:

   ```text
   Let's add a priority filter to tasks.
   ```

   Claude should say it's using your skill, then follow your steps.

4. **Didn't load?**
   - Type `/plan-first` to check the skill itself works.
   - Then rewrite the description using the words you just typed, restart, and try again.

5. **Save it before you undo**, because undoing deletes new files:

   ```bash
   cp -r .claude/skills/plan-first ../notes/
   ```

   In `../notes/skill.md`, write: *"It loaded when I typed: …"*

## Done when

- [ ] The skill loads from a normal sentence that doesn't name it.
- [ ] Claude follows your steps (asks first, or shows a plan, or whatever you wrote).
- [ ] You can say what you changed in the description to make it load.

## Stuck?

- Check the path is exactly `.claude/skills/<name>/SKILL.md`.
- Check the top has both `name:` and `description:` between the two `---` lines.
- A description that says *what* it is ("A planning skill") rarely loads. One that says *when*
  ("Use when I ask to build a feature") usually does.

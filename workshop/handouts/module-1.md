# Module 1 · Prompts, skills and the agent file

Everything you need for Session 1 is on this page: setup, then three labs. Work top to bottom.

| Lab | Time |
|---|---|
| [1.1 Prompt makeover](#lab-11--prompt-makeover) | 8 min |
| [1.2 Your first skill](#lab-12--your-first-skill) | 8 min |
| [1.3 Prune AGENTS.md](#lab-13--prune-agentsmd) | 6 min |

Sessions 2 and 3 are in [lab-steps.md](lab-steps.md).

## Set up once

Open a terminal (on Windows, use Git Bash or WSL), then run:

```bash
git clone https://github.com/giatinhuynh/taskflow.git
cd taskflow
npm ci
npm test               # should end with: Tests  24 passed (24)
mkdir -p ../notes      # your notes go here, next to the repo
```

**Why `../notes`?** Between labs you undo all changes in the repo. Notes kept outside the repo are
never deleted.

**To undo all changes in the repo** (between labs, or when you get stuck):

```bash
git restore . && git clean -fd
```

## How every lab works

- You work in **pairs**. One person types (the driver). The other reads, checks and says what's next
  (the navigator). Swap halfway.
- Each lab has the same parts: **What and why**, **Steps**, **Done when**, and **Stuck?**
- The agent is set up not to read this folder, so the labs stay a fair test. Read them yourself.

---

## Lab 1.1 · Prompt makeover

**8 min · pairs · swap who types at 4:00**

### What and why

When you give Claude a lazy prompt, it still writes code that works. But it quietly makes lots of
choices for you. In this lab you find those choices, then write a prompt that makes them yourself.

### Steps

1. **Run a lazy prompt.** Start `claude` and type:

   ```text
   Add search to the tasks endpoint.
   ```

   Let it finish. Copy the prompt into `../notes/prompt.md`.

2. **Ask what it chose for you.** In the same session, type:

   ```text
   List every decision you made that my request did not specify. One line each.
   ```

   You'll get 15 to 20 lines, like *"Only the task title is searched"* or *"Archived tasks show up in
   results"*. Copy them into your notes.

3. **Mark each line.**
   - ✓ = you agree
   - ✗ = you'd have done it differently
   - ? = you didn't know that was a choice

   Write the count, for example: `Lazy prompt: 17 choices, 4 ✗, 3 ?`

4. **Write a better prompt.** Use the five questions below. Turn every ✗ and ? into a sentence.

5. **Undo, then try the better prompt** in a **new** `claude` session:

   ```bash
   git restore . && git clean -fd
   ```

   Ask the same question from step 2, mark the new list, and write the new count.

6. **Undo again** so the next lab starts clean.

### The five questions a good prompt answers

| Question | Example for search |
|---|---|
| **Goal:** what do I want, and why? | Let users find tasks by name, because lists are getting long. |
| **Where:** which files should it look at? | `GET /tasks` in `src/routes/tasks.ts`, tests in `tests/tasks.test.ts`. |
| **Rules:** what must or mustn't happen? | Search title only. Skip archived tasks. Empty search returns 400. No new packages. |
| **Example:** what does good output look like? | `GET /tasks?q=report` returns tasks with "report" in the title. |
| **Done:** how do I check it's finished? | `npm run check` passes, with a test for each rule. |

End with: *"Show me your plan before you change anything."*

### Done when

- [ ] Your better prompt has no ✗ left. A few new ✓ are fine.
- [ ] Your notes have both prompts and both counts.
- [ ] You can say which choice surprised you most.

### Stuck?

- Too many ✗ to fix? Pick the three that matter most and write only those.
- Short list from Claude? Ask: *"What did you decide about empty search, archived tasks, and files
  you changed outside the route?"*
- Finished early? Undo, open a new session, try *"Add sorting to the tasks endpoint."* and ask the
  same question. Where did its answers come from?

---

## Lab 1.2 · Your first skill

**8 min · pairs · swap who types at 4:00**

### What and why

A skill is a short file of steps that Claude loads by itself when your request matches it. If you
type the same instruction three times, save it once as a skill. In this lab you write one and check
that it loads without you naming it.

### Steps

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

### Done when

- [ ] The skill loads from a normal sentence that doesn't name it.
- [ ] Claude follows your steps (asks first, or shows a plan, or whatever you wrote).
- [ ] You can say what you changed in the description to make it load.

### Stuck?

- Check the path is exactly `.claude/skills/<name>/SKILL.md`.
- Check the top has both `name:` and `description:` between the two `---` lines.
- A description that says *what* it is ("A planning skill") rarely loads. One that says *when*
  ("Use when I ask to build a feature") usually does.

---

## Lab 1.3 · Prune AGENTS.md

**6 min · pairs · swap who types at 3:00**

### What and why

`AGENTS.md` is the file Claude reads at the start of every session, and it trusts every line. This
repo's file is too long, and some of it is wrong. You'll cut it to 80 lines or fewer and keep only
what's accurate.

### Steps

1. **Check the length.**

   ```bash
   wc -l AGENTS.md        # shows 114
   ```

2. **Check every command in it.** Run each one, or look for it under `"scripts"` in
   `package.json`. A command that doesn't exist fails with `Missing script`. Mark those.

3. **Ask Claude for traps.** In `claude`, type:

   ```text
   Read AGENTS.md, package.json, scripts/check-rules.mjs and the files in docs/adr/.
   List the traps a new developer would fall into. Don't edit anything yet.
   ```

   Keep only the traps you can see for yourself in those files.

4. **Rewrite it with five sections.** Claude can draft it; you read every line.

   | Section | Keep | Remove |
   |---|---|---|
   | Commands | Commands that really run, like `npm test` | Commands that don't exist |
   | Folder map | Which folder holds what | A description of every file |
   | Team rules | Rules you'd point out in a code review | Vague advice like "write clean code" |
   | Traps | Mistakes that cost an hour | Long stories about past bugs |
   | Hard limits | No secrets, no new packages | Rules nobody enforces |

5. **Check it again.**

   ```bash
   wc -l AGENTS.md        # 80 or less
   npm run check          # all rules pass, 24 tests pass
   ```

   Too long? Delete the least useful line. Never delete a command that works.

### Done when

- [ ] 80 lines or fewer.
- [ ] Every command in it runs.
- [ ] It has three traps you checked yourself.
- [ ] No line would be just as true in any other repo.

### Stuck?

Ask of each line: *"Would this be true in any repo?"* If yes, cut it.

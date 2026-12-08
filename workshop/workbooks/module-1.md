# Module 1 · Prompts, skills and the agent file

Everything you need for Session 1 is on this page: setup, then three labs. Work top to bottom.

| Lab | Time |
|---|---|
| [1.1 Prompt makeover](#lab-11--prompt-makeover) | 8 min |
| [1.2 Your first skill](#lab-12--your-first-skill) | 8 min |
| [1.3 Prune AGENTS.md](#lab-13--prune-agentsmd) | 6 min |

Modules 2 and 3 are in [module-2.md](module-2.md) and [module-3.md](module-3.md), in this folder.

Before you start, score yourself on the [AI-ready checklist](#ai-ready-checklist) at the bottom of this page.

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

---

## Cards

The three ideas of this module, one card each. The rules behind all of them: **you own the review; small diffs; verify, don't trust.**

### 1.1 · A prompt is a spec, not a wish

**Idea:** a vague prompt still gets working code, plus a dozen product decisions nobody asked you
about. Every gap in the prompt is a decision the agent makes for you.

**Use it when:** any change bigger than a one-line fix, and always when you catch yourself writing
"make it better".

**Three moves:** goal and the *why*; context, constraints and an example; a definition of done that a
command can check. Ask for the plan before any edit. To find the gaps, ask: "List every decision you
made that my request did not specify."

**Failure mode:** green tests on a feature that behaves the way the agent chose, not the way you
would have.

**Monday action:** rewrite your next prompt with the five questions from Lab 1.1.

---

### 1.2 · Skills over prompts

**Idea:** a prompt you keep retyping is a skill waiting to be written. A skill is a short file Claude
loads by itself when the task matches its description.

**Use it when:** you have typed the same instruction three times, or the agent keeps skipping the
same step (asking first, testing first, reproducing first).

**Three moves:** write the description as "Use when …" in your own words; keep the body to steps and
a stop condition; test it from a fresh session without naming it.

**Failure mode:** installing a whole stack on day one and not knowing which skill fired or why. No
collection is best; grow your kit one skill at a time and delete what you do not use.

**Monday action:** write one skill like the one in Lab 1.2 for the prompt you retype most.

---

### 1.3 · Context is a budget, not a capacity

**Idea:** the model is sharpest early in the window. As it fills, it loses earlier decisions, reasons
less well, and every turn costs more because the whole context is re-sent.

**Use it when:** a session is getting long, or you are about to paste a lot of files or logs.

**Three moves:** finish a piece of work inside roughly 150–200k tokens, then start fresh or hand off;
keep the agent file and memory short and true (decisions, not state); send wide searches and heavy
reading to subagents so only conclusions come back.

**Failure mode:** one marathon session that drifts, forgets what it agreed, and gets expensive.

**Monday action:** watch the context % on your next task and note where you started a fresh session.

---

## AI-ready checklist

Use it three times: before Session 1 (honest baseline), at the end of each session (what you can now
do), and two weeks later (what actually stuck). Tick the box only if you did it in a real repo, not
in the practice repo.

### Module 1 — foundations

- [ ] I write prompts that state the goal, the context, the constraints and the definition of done.
- [ ] I have turned at least one prompt I kept retyping into a skill, and it loads on its own.
- [ ] I install skills one at a time, read them first, and delete the ones I do not use.
- [ ] I watch the context % and start fresh or hand off before the session gets heavy.
- [ ] My repo has an `AGENTS.md`/`CLAUDE.md` under ~80 lines with exact commands and gotchas.
- [ ] My agent memory holds decisions and traps, not state.

### Module 2 — the loop and measurement

- [ ] A probe tells me the real repo state at the start of every session, including what it cannot check.
- [ ] Before a feature I grill the plan one question at a time and write a short spec.
- [ ] New domain terms go in a glossary; real decisions become ADRs.
- [ ] I slice work into tickets that each fit one session, with explicit blockers.
- [ ] I do not debug before I have one command that goes red on the bug.
- [ ] I have broken code on purpose to check a test catches it.
- [ ] `git push` needs my approval, and agent changes land as small commits that are safe to undo.

### Module 3 — the multipliers

- [ ] I plan big work as a map: destination, decisions linked to tickets, fog, out of scope.
- [ ] I hand off heavy sessions with a short doc that links instead of copying.
- [ ] I can run two agents in parallel on separate worktrees without merge hell.
- [ ] Any unattended run I start commits locally, never pushes, and gets reviewed.
- [ ] I write traps with Why and How to apply, and keep longer reasoning in a vault.
- [ ] At least one non-negotiable is enforced by a hook or CI, not by memory.

### How to read your score

- **0–8:** start with Module 1 this week; do not add tooling until the baseline is habit.
- **9–14:** solid. Pick two unchecked items from Module 2 and one from Module 3.
- **15+:** you are ready to teach a colleague; walk them through your skills, probe and map.

### The five things that matter most

1. You own the review. The agent does not.
2. Small diffs, always.
3. Verify, don't trust — a passing test is the argument.
4. Memory lives in files, not in chat.
5. Every repeated correction becomes a rule, a skill or a check.

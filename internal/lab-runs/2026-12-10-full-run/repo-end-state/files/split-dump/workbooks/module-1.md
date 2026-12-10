# Module 1 · Prompts, skills and the agent file

Everything you need for Module 1 is on this page: setup, then three labs. Work top to bottom.
**Nothing in these labs gets committed.** You try things, look at what Claude did, then undo.

| Lab | Time |
|---|---|
| [1.1 Prompt makeover: search](#lab-11--prompt-makeover-search) | 8 min |
| [1.2 Your first skill: spec first](#lab-12--your-first-skill-spec-first) | 8 min |
| [1.3 Prune AGENTS.md](#lab-13--prune-agentsmd) | 6 min |

Modules 2 and 3 are in [module-2.md](module-2.md) and [module-3.md](module-3.md), in this folder.

## Set up once

Open a terminal (on Windows, use Git Bash or WSL), then run all four lines. The slide shows only
the clone, but the labs need `npm ci`: Lab 1.3 and every "npm run check passes" depend on it.

```bash
git clone https://github.com/giatinhuynh/taskflow.git
cd taskflow
npm ci
npm test               # should end with: Tests  24 passed (24)
```

Stay on `main`. There is no lab branch, because nothing here gets committed.

**Undo a lab's changes** (also deletes new files, like your skill):

```bash
git restore . && git clean -fd
```

After Lab 1.2, this deletes your skill too. Copy `.claude/skills/<name>/SKILL.md` somewhere outside
the repo first if you want to keep it.

## How every lab works

- You work in **pairs**. One person types (the driver). The other reads, checks and says what's next
  (the navigator). Swap halfway.
- Each lab has the same parts: **What and why**, **Steps**, **Done when**, and **Stuck?**
- The agent is set up not to read this folder, so the labs stay a fair test. Read them yourself.
- Keep anything you write (prompts, counts, notes) in your editor or on paper, not in the repo.

---

## Lab 1.1 · Prompt makeover: search

**8 min · pairs · swap who types at 4:00**

### What and why

When you give Claude a lazy prompt, it still writes code that works. But it quietly makes lots of
choices for you. In this lab you find those choices, then write a prompt that makes them yourself.
You only build once, with the lazy prompt. The good prompt stops at a plan.

### Steps

1. **Run the lazy prompt.** Start `claude` and type:

   ```text
   Add search to the tasks endpoint.
   ```

   Let it finish.

2. **Ask what it decided for you.** In the same session, type:

   ```text
   List every decision you made that my request did not specify. One line each.
   ```

   Mark each line: ✓ you agree, ✗ you'd have done it differently, ? you didn't know it was a choice.
   Write the count, for example: `Lazy prompt: 17 choices, 4 ✗, 3 ?`

3. **Undo, then rewrite the prompt.** Quit `claude` and undo its changes:

   ```bash
   git restore . && git clean -fd
   ```

   Write a new prompt with the five questions below. Turn every ✗ and ? into a rule, until no ✗ is
   left. End it with: *"Show me your plan before you change anything."*

4. **Run your new prompt in a new session and read the plan.** Start `claude` again and paste your
   prompt. Read the plan it shows you and mark it the same way. **Stop there: don't build.** Quit
   `claude` when you're done.

### The five questions a good prompt answers

| Part | Question | Example for sorting |
|---|---|---|
| **GOAL** | What do I want, and why? | Let users see their tasks in a useful order. |
| **WHERE** | Which files should it look at? | `GET /tasks` in `src/routes/tasks.ts` |
| **RULES** | What must or mustn't happen? | `sort=dueDate` or `sort=title`, ascending. Tasks with no due date go last. Any other sort value returns 400. No new packages. Don't touch `README.md`. |
| **EXAMPLE** | What does good output look like? | `?sort=dueDate` lists the earliest due task first. |
| **VERIFICATION** | How do I check it's finished? | `npm run check` passes, with a test per rule. |

The example is sorting, the one from the slides. Write your own for search.

### Done when

- [ ] Your new prompt gets a plan with no ✗ in it.
- [ ] You and your pair have seen both counts: the choices in the lazy run, and the choices left in
      the plan.

### Stuck?

- Too many ✗ to fix in time? Write rules for the three that matter most.
- Short list from Claude? Ask: *"What did you decide about empty search, archived tasks, and files
  you changed outside the route?"*
- Claude started building anyway? Press `Esc`, say *"Stop. Plan only."*, and undo afterwards.

---

## Lab 1.2 · Your first skill: spec first

**8 min · pairs · swap who types at 4:00**

### What and why

In Lab 1.1 you turned a short request into a spec before building. That's a habit worth keeping, and
you shouldn't have to retype it. A **skill** is a short file of steps that Claude loads by itself
when your request matches its description. In this lab you save the habit as a skill and check that
it loads without you naming it.

### Steps

1. **Save your Lab 1.1 habit as a skill.** Make the folder:

   ```bash
   mkdir -p .claude/skills/spec-first
   ```

   Create `.claude/skills/spec-first/SKILL.md` and fill in this template by hand:

   ```markdown
   ---
   name: spec-first
   description: Use when asked to add or change a feature. Turns a short request into a spec and asks before building.
   ---

   1. Read the code the request touches. Look facts up yourself.
   2. Write a spec with five parts: GOAL, WHERE, RULES, EXAMPLE, VERIFICATION.
   3. Under RULES, list every choice the request left open, with your recommendation.
   4. Show me the spec and ask: "Build it?" Do not edit any file until I say go.
   ```

   The **description** line decides when the skill loads. Write it as *"Use when …"*, in the words
   you'd really type. *"Use when asked to add or change a feature…"* loads. *"spec skill"* doesn't:
   it says what the skill is, not when to use it.

2. **Restart Claude.** Quit `claude` and start it again. A new skills folder needs a restart.

3. **Swap who types. Ask for a feature, without naming your skill:**

   ```text
   Add pagination to the search results.
   ```

4. **Check it loaded on its own and wrote a spec.** Claude should say it's using `spec-first`, show
   a spec with the five parts, and ask before building. **Stop there: don't build.** Say no, then
   quit `claude`.

### Done when

- [ ] Your skill loaded on its own, and Claude showed you a spec and asked before building.

### Stuck?

- Didn't load? Check the path is exactly `.claude/skills/spec-first/SKILL.md`, that the top has both
  `name:` and `description:` between the two `---` lines, and that you restarted `claude`.
- Still nothing? Type `/spec-first` to check the skill itself works. If it does, the description is
  the problem: rewrite it with the words you just typed, restart, and try again.
- Want to keep the skill? Copy it outside the repo before you undo.

---

## Lab 1.3 · Prune AGENTS.md

**6 min · pairs · swap who types at 3:00**

### What and why

`AGENTS.md` is the file Claude reads at the start of every session, and it trusts every line. This
repo's file is too long, and some of it is wrong. You'll have Claude prune it, then check its work
line by line. Shorter is a side effect; the goal is that every line is true and useful.

### Steps

1. **Read `AGENTS.md`.** Mark the lines that look wrong, stale or generic. Check commands against
   `"scripts"` in `package.json`.

2. **Paste the cleanup prompt** into `claude`:

   ```text
   Clean up AGENTS.md. Keep only what you couldn't work out by reading this repo:
   - commands that actually run (check package.json)
   - traps specific to this repo, each with the file where it happens
   - conventions that differ from the usual default
   Cut generic advice, status notes and TODOs, and anything the code already shows
   (folder layout, tech stack).
   Show me the diff before you save.
   ```

3. **Compare Claude's cut with your marks.** For any line you disagree on (kept or cut), open the
   file it names and check who's right. Then let it save.

4. **New session.** Quit `claude`, start it again, and type:

   ```text
   Run the checks for this repo.
   ```

   Watch which commands it runs.

### Done when

- [ ] You agree with every line left in `AGENTS.md`.
- [ ] Claude ran checks that exist.

### Stuck?

- Not sure about a line? Ask of it: *"Would this be true in any repo?"* If yes, it's generic: cut it.
- Claude ran a command that doesn't exist? Something wrong survived the cleanup. Find the line.

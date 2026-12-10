# Module 1 · Claude Foundations

Everything you need for Module 1 is on this page: setup, then three labs. Work top to bottom.
**Nothing in these labs gets committed.** You try things, look at what Claude did, then undo.

| Lab | Time |
|---|---|
| [1.1 Prompt makeover: search](#lab-11--prompt-makeover-search) | 8 min |
| [1.2 Your first skill: spec first](#lab-12--your-first-skill-spec-first) | 8 min |
| [1.3 Make AGENTS.md short and accurate](#lab-13--make-agentsmd-short-and-accurate) | 6 min |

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

**8 min · pairs**

### What and why

When you give Claude a lazy prompt, it still writes code that works. But it quietly makes the
important decisions for you. In this lab Claude lists those decisions before it builds anything,
then you write a spec prompt that makes them yourself. Nobody builds or commits in this lab.

### Steps

1. **Run the lazy prompt.** Start `claude` and paste:

   ```text
   Don't write any code yet. Add search to the tasks endpoint.
   First, list the 5 most important decisions you'd make that I haven't specified. One short line each.
   ```

2. **Write a spec prompt that decides all 5.** In your editor or on paper, write a new prompt using
   the five parts below. Every decision on Claude's list must be answered by a line of your spec.

3. **Swap.** Your partner reads your spec as if they were Claude: what would Claude still decide for
   you? Write each one down.

4. **Fix those gaps.** Add a line for each, then swap back if there's time.

**Keep your spec text.** Lab 1.2 turns it into a skill.

### The five parts of a spec

| Part | What it answers | Example from the sorting demo |
|---|---|---|
| **Goal** | What do you want to achieve, and why? | `GOAL:` Let users see their tasks in a useful order. |
| **Context** | Where should Claude look? Which files? | `WHERE:` `GET /tasks` in `src/routes/tasks.ts` |
| **Constraints** | What must or mustn't happen? What must it not touch? | `RULES:` `sort=dueDate` or `sort=title`, ascending. Tasks with no due date go last. Any other sort value returns 400. No new packages. Don't touch `README.md`. |
| **Examples** | What does good output look like? | `EXAMPLE:` `?sort=dueDate` lists the earliest due task first. |
| **Verification** | Which command or check proves it's finished? | `VERIFICATION:` `npm run check` passes, with a test per rule. |

The example is sorting, the one from the demo. Write your own for search.

### Done when

- [ ] Your partner can't find a decision Claude would still make for you.

### Stuck?

- Claude started coding anyway? Press `Esc`, undo with `git restore . && git clean -fd`, and run the
  prompt again in plan mode: `claude --permission-mode plan`.
- A rule like "handle edge cases sensibly"? It decides nothing. Say which case, and what happens.
- Finished early? Run your spec in a new session, ending it the same way (*"Don't write any code
  yet … list the 5 most important decisions you'd make that I haven't specified"*), and compare the
  two lists.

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

## Lab 1.3 · Make AGENTS.md short and accurate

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

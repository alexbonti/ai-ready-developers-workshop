# Start here

Everything you need for the labs is in this `handouts/` folder. Each lab is one short file.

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

## The labs

| Session | Lab | File | Time |
|---|---|---|---|
| 1 | 1.1 Prompt makeover | [lab-1.1-prompt-makeover.md](lab-1.1-prompt-makeover.md) | 8 min |
| 1 | 1.2 Your first skill | [lab-1.2-first-skill.md](lab-1.2-first-skill.md) | 8 min |
| 1 | 1.3 Prune AGENTS.md | [lab-1.3-prune-agents-md.md](lab-1.3-prune-agents-md.md) | 6 min |
| 2 | 2.1 to 2.4 | [lab-steps.md](lab-steps.md), Session 2 | |
| 3 | 3.1 to 3.3 | [lab-steps.md](lab-steps.md), Session 3 | |

## How every lab works

- You work in **pairs**. One person types (the driver). The other reads, checks and says what's next
  (the navigator). Swap halfway.
- Each lab file has the same parts: **What and why**, **Steps**, **Done when**, and **Stuck?**
- The agent is set up not to read this folder, so the labs stay a fair test. Read the files yourself.

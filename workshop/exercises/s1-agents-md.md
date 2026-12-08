# S1 · AGENTS.md

**Time:** 6 min · **Who:** pairs, driver and navigator, swap at 3:00 · **You'll hand in:** a shorter `AGENTS.md` (80 lines or fewer) with three gotchas

The driver types. The navigator reads, checks, and says what comes next. A "gotcha" is a rule that
a new contributor would easily miss.

## Goal

This repo's `AGENTS.md` is too long, and parts of it are false. The agent reads it at the start of
every session and trusts it. Cut it down to a short, true map of the project. While you check it, add
three gotchas the agent found.

## What you need

- `AGENTS.md`, the file to fix. It is 114 lines long.
- `package.json`, which lists the real scripts.
- `scripts/check-rules.mjs`, the repo's automatic rule checks.
- `docs/adr/0001-in-memory-store.md` and `docs/adr/0002-dates-are-calendar-days.md`. These two
  decision records (ADRs) each contain a real gotcha.
- `.claude/settings.json`, an example list of allowed commands.
- `handouts/concept-cards.md`, the AGENTS.md card.

## Steps

1. **Test every command** (1 min). For each command in `AGENTS.md`, run it, or look for it in the
   `"scripts"` section of `package.json`. Mark each one that fails.

   ```bash
   wc -l AGENTS.md
   ```

   You should see: `114 AGENTS.md`. A command that does not exist fails with
   `npm error Missing script: "…"`.
2. **Mark the filler** (1 min). Mark every sentence that is generic advice, or that is not true in
   this repo.
3. **Ask the agent for gotchas** (2 min). In `claude`, paste:
   *"Read `AGENTS.md`, `package.json`, `scripts/check-rules.mjs` and both ADRs. List the rules a new
   contributor would miss, as gotchas. Do not edit yet."*
   Keep only the gotchas that are true here and that you checked yourself.
4. **Rewrite** (2 min). Keep only five sections: commands, architecture map, conventions, gotchas,
   never-do. Put the commands you checked in a table. Delete everything else.
5. **Check the length.**

   ```bash
   wc -l AGENTS.md
   ```

   It must be 80 or less. If it is too long, delete the least useful line and check again. Never
   delete a working command.
6. **Check it all still works.** Run every command left in the file. Then run:

   ```bash
   npm run check
   ```

   You should see `All rules passed.` and `Tests 24 passed (24)`. The agent may draft the edit, but
   you read the diff line by line.

## What you'll have at the end

- `AGENTS.md` at 80 lines or fewer, with three gotchas.
- The number `wc -l` printed.
- The list of commands you removed.

## How you know it worked

- Every command in the file runs.
- No sentence in it would be equally true in any other repo.
- A new contributor could start work from this file alone.

## If people get stuck

Ask of each line: "Would this be true in any repo?" If yes, cut it.

## If they finish early

Propose three permission rules for `.claude/settings.json`: one for read-only commands, one for test
runs, and one that blocks network access. Match the format already in the file. The current format is
`permissions.allow` / `permissions.deny` (verified on 2.1.251). If your version differs, write down
what the rule should do and confirm it with the facilitator.

## Questions for the debrief

1. Which false claim would have cost you the most time? How would you find it without running it?
2. What is the difference between a convention and a never-do rule?
3. Where should a gotcha live: in `AGENTS.md`, in an ADR, or in a test?

## Facilitator notes

**Answers for steps 1 and 2.** In step 1, `npm run lint` is the first command that fails. In step 2,
the testing policy starts with "Never edit tests". In this repo, tests change together with the
feature, so that rule as written blocks normal work.

**Solution sketch.** A good result is about 60–75 lines:

- **Commands table:** `dev`, `start`, `test`, `test:watch`, `typecheck`, `check:rules`, `check`.
- **Architecture map** in five lines: `src/server.ts` → `src/http` → `src/routes` → `src/domain` →
  `src/store`.
- **Conventions:** strict TypeScript; no `as` casts outside `src/shared/`; no bare `TODO` (use
  `TODO(owner):`); comment ratio under 15%.
- **Gotchas:** the store resets on restart (ADR 0001); due dates are local calendar days (ADR 0002);
  `npm run check` runs three gates (the repo's checks: tests, typecheck, rules).
- **Never-do:** never commit `node_modules/`; never bypass `check:rules`.

The three gotchas the agent usually finds are the in-memory reset, calendar-day dates, and the cast
and comment rules.

**What bad looks like.** A 95-line file that still lists `npm run lint`. It adds generic advice
("write clean code", "add tests") and lists gotchas from the agent that nobody checked. A short file
that is wrong is worse than a long one, because the next agent trusts it.

**What to watch for.** Pairs deleting the commands section. Pairs turning the file into a changelog.
Ask them one question: "What will the agent do differently after reading this line?"

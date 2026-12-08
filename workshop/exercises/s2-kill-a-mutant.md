# S2 · Kill a mutant

**Timebox:** 7 min · **Pairing:** pairs, swap driver at 3:30 · **Output artifact:** the mutation, and the test that now catches it

## Goal

See that a green suite proves nothing on its own: break the code on purpose, watch the tests stay
green, then write the test that goes red.

## Inputs

- `taskflow` on clean `main`: `npm test` green (24 tests).
- Pick one target from the list below, or any `if`, comparison or `&&` you like in `src/`.
- Claude Code open in `starter-repo/`.

| Target | File | Try this mutation |
|---|---|---|
| Overdue check | `src/domain/date.ts` | `<` → `<=` in `isOverdue` |
| Archive sweep | `src/routes/archive.ts` | delete `task.archivedAt === null &&` |
| Title length | `src/routes/tasks.ts` | `> MAX_TITLE_LENGTH` → `>= MAX_TITLE_LENGTH` |
| Empty title | `src/routes/tasks.ts` | `title.trim().length === 0` → `false` |

## Steps

1. **Back up** (30 s). `git stash list` is empty and `git status --porcelain` is empty, so
   `git restore .` is your backup.
2. **Mutate** (1 min). Make one change from the table by hand. One change only.
3. **Run** (30 s). `npm test`. Write down: red or green?
4. **If green, the mutant survived** (4 min). Ask Claude: "This mutation survives the suite. Write
   the smallest test at a public seam that goes red with the mutation and green without it." Run it
   both ways: with the mutant (red) and after `git restore src/` (green).
5. **Restore** (30 s). `git restore src/` and keep only the new test. `npm run check` green.

## Output artifact

One line naming the mutation, and the test file diff.

## Success signal

The new test fails with the mutant and passes without it. If it passes both ways, it tests nothing.

## Hint

Test the edge, not the middle: for `isOverdue`, the interesting cases are "due today" and "due at
the exact moment", not 2020 and 2999.

## Stretch

Try the archive-sweep mutation. The test it needs hits `POST /archive/run`, which has no test at
all, so it also closes an untested path.

## Debrief questions

1. How many of your mutants survived before you wrote a test?
2. Did reading the tests tell you they were weak, or did you only find out by breaking the code?
3. Where would you run this on your own repo first?

## Facilitator notes

**Answer key (verified on `main`, 24 tests).** Every mutation in the table survives: the suite stays
24/24 green. The repo contract (facilitator-only) lists them under *Mutation survivors*.

- `isOverdue` `<` → `<=`: no test sits on the boundary. A test with `now` exactly at
  `dueDate T00:00:00Z` catches it.
- The overdue check also hides the seeded timezone bug (fault 1): a task due *today* is overdue from
  00:00 UTC. A boundary test is the natural place to discover it; that is a good moment to point at
  ADR 0002.
- Archive sweep: `POST /archive/run` is untested (fault 3), so any mutation there survives.
- Title length and empty title: the route inlines its own check and nothing tests 120 vs 121
  characters or a blank title; `validateTaskTitle` exists but is never called (fault 2).

**Watch for.** Pairs letting Claude make the mutation and the test together: the human makes the
mutation, so they know the test is honest. Pairs leaving a mutant in `src/`: check `git diff src/`
is empty before they move on.

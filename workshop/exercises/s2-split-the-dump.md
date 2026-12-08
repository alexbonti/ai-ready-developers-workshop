# S2 · Split the dump

**Time:** 6 min (4 min to split, 2 min to swap and review) · **Who:** pairs, then swap screens with the pair next to you · **You'll hand in:** three commits, a PR body in `../notes/pr-body.md`, and two review comments

## Goal

An agent produced one big change of 400+ lines. Turn it into three small commits that a reviewer can
read. Each commit has one concern (one reason for the change) and a clear message. Write a PR body
for it. Then review another pair's commits with the checklist.

A PR body is the description a reviewer reads: what changed, why, and how you checked it. Nobody
pushes during the labs, so there is no real PR. You write the PR body in `../notes/pr-body.md`.

## What you need

- A clean `main` branch: `git status --porcelain` prints nothing.
- `fixtures/agent-dump.patch`: one change, three concerns, 400+ lines.
- `briefs/brief-3.md`: the feature the patch builds.
- `handouts/pr-template.md`: what changed, why, how you checked it.
- `handouts/review-checklist.md`: questions to ask during review.

## Steps

1. **Look before you apply** (30 s).

   ```bash
   git apply --stat fixtures/agent-dump.patch
   ```

   You should see the four files and `4 files changed, 417 insertions(+)`. Then apply it on a new
   branch:

   ```bash
   git switch -c split-dump
   git apply fixtures/agent-dump.patch
   git status --short
   ```

   You should see ` M src/server.ts` and three new files marked `??`.
2. **Commit 1: the CSV parser** (1 min). This commit stands on its own: types and validation, no
   route.

   ```bash
   git add src/domain/import.ts
   git commit -m "feat(import): parse and validate CSV rows"
   ```

3. **Commit 2: the route and its wiring** (1 min).

   ```bash
   git add src/routes/import.ts src/server.ts
   git commit -m "feat(import): add POST /imports dry-run and apply"
   ```

4. **Commit 3: the tests** (1 min). Then run the gates (the repo's checks):

   ```bash
   git add tests/import.test.ts
   git commit -m "test(import): cover parse, apply, and error paths"
   npm test
   npm run typecheck
   npm run check:rules
   ```

   `npm run check` runs all three in one command.
5. **Write the PR body** (30 s) in `../notes/pr-body.md`. Use `handouts/pr-template.md`. Cover what
   changed, why, how you checked it, the risk, and how you would undo it. Even split into three, the
   patch is about 400 lines. That is at the limit of what one reviewer can read well. So also name the
   follow-up PR, or the stacked PRs (a chain of small PRs, each built on the one before), that would
   make it comfortably smaller.
6. **Swap and review** (2 min). Go to your neighbor's screen and run:

   ```bash
   git log --oneline -3
   ```

   Read their three commits and their PR body. Use `handouts/review-checklist.md`. Leave two
   concrete comments: the file, what is wrong, and what to do.

## What you'll have at the end

- Three commits on the `split-dump` branch.
- A PR body in `../notes/pr-body.md`, following the PR template.
- Two comments on your neighbor's branch.

## How you know it worked

- A reviewer can describe each commit in one sentence.
- `npm run check` passes at every commit.
- You can say which commits must be reverted together, and in what order.
- The PR body names the size risk, or the follow-up PR.
- No commit message says "update files" or "fix stuff".

The messages use the conventional commit format: a type, a scope in brackets, and a short summary,
for example `feat(import): …` or `test(import): …`.

## If people get stuck

Stage by concern, not by file order. If one concern is spread over two places in one file, use
`git add -p`. It shows the file one hunk (one block of changed lines) at a time, and you pick which
hunks to stage.

## If they finish early

Undo the three commits and build them again using only `git add -p`:

```bash
git reset HEAD~3     # keeps your changes, removes the commits
git add -N .         # lets git add -p see the three new files
git add -p           # y = take this hunk, n = skip it
```

When you finish, run `git status` to prove that no hunk was left behind.

Clean up afterwards with `git switch main`.

## Questions for the debrief

1. If the dry-run endpoint were wrong in production, which commit would you revert, and what would
   survive?
2. Which is easier to review: three commits of 100–150 lines, or one of 400? Why?
3. What makes a commit bisectable? (`git bisect` finds the commit that broke something by testing
   commits one by one.)

## Facilitator notes

**Solution sketch.** The three concerns match the patch exactly:

| Commit | Files | What it holds |
|---|---|---|
| 1 | `src/domain/import.ts` | CSV parsing, row validation, `ImportPlan` |
| 2 | `src/routes/import.ts` + `src/server.ts` wiring | `POST /imports` dry-run and apply |
| 3 | `tests/import.test.ts` | Tests for both |

- Messages use the conventional commit format, and each one is about one concern.
- The PR body states the feature from `brief-3`, the risk, and the checks that were actually run
  (`npm test`, `npm run typecheck`, `npm run check:rules`).
- Each commit passes the checks on its own (verified), so the history is bisectable: `git bisect`
  can test any commit and get a meaningful result. That is the answer to debrief question 3.

**The revert answer.** Reverting only commit 2 (the route) does **not** work cleanly.
`tests/import.test.ts` imports `src/routes/import.ts`, so typecheck fails. The correct move is to
revert the tests and then the route, newest first:

```bash
git revert HEAD HEAD~1
```

The gates stay green, and the parser survives without its route. If a pair says "revert the route,
the tests survive", they have not checked what the tests import. Have them run it.

**What bad looks like.**

- One commit titled "feat: csv import", with the whole patch in it.
- A PR body that says "see diff".
- Review comments only about formatting.
- Three commits where the middle one does not build.
- Commits split by file instead of by concern, for example domain and route together, tests in
  another commit.

**What to watch for.**

- Pairs applying the patch on a repo that already has changes. Stop them. Run
  `git status --porcelain`, then `git stash -u`, then try again.
- Pairs who commit before staging by concern. Show them `git reset --soft HEAD~1` once. It undoes the
  last commit but keeps the changes. They will need it in real work.

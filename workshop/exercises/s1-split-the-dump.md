# S1 · Split the dump

**Timebox:** 6 min — 4 min split, 2 min swap and review · **Pairing:** pairs, then swap screens with a neighboring pair · **Output artifact:** three commits, a PR body, two review comments

## Goal

Turn a single ≥400-line agent patch into three reviewable commits with conventional messages and a PR body a reviewer can act on, then review someone else's history with the checklist.

## Inputs

- Clean `main`: `git status --porcelain` empty.
- `fixtures/agent-dump.patch` — one change, three logical concerns, ≥400 lines.
- `briefs/brief-3.md` — the feature the patch implements.
- `handouts/pr-template.md` — what / why / how verified.
- `handouts/review-checklist.md` — review prompts.

## Steps

1. **Inspect before applying** (30 s). `git apply --stat fixtures/agent-dump.patch` shows the four files. Then `git switch -c split-dump` and `git apply fixtures/agent-dump.patch`; check `git status --short`.
2. **Commit 1, domain** (1 min). `git add src/domain/import.ts`, then commit `feat(import): parse and validate CSV rows`. It stands alone: types and validation, no route.
3. **Commit 2, route and wiring** (1 min). `git add src/routes/import.ts src/server.ts`, then commit `feat(import): add POST /imports dry-run and apply`.
4. **Commit 3, tests** (1 min). `git add tests/import.test.ts`, then commit `test(import): cover parse, apply, and error paths`. Run `npm test`, `npm run typecheck`, `npm run check:rules`.
5. **Write the PR body** (30 s). Use `handouts/pr-template.md`: what changed, why, how verified, risk and revert plan. The patch is about 400 lines, at the edge of the reviewer budget even when split, so also name the follow-up PR or stacked diff that would bring it comfortably under.
6. **Swap and review** (2 min). Trade screens with a neighbor: read `git log --oneline -3` and their PR body, apply `handouts/review-checklist.md`, leave two concrete comments.

## Output artifact

Three commits on `split-dump`, a PR body in the PR template, and two comments on a neighbor's branch.

## Success signal

A reviewer can restate each commit in one sentence; `npm run check` is green; each commit would revert independently; the PR body names the size risk or the follow-up PR; no message says "update files" or "fix stuff".

## Hint

Stage by concern, not by file order; if one concern sits in two places in one file, split the hunk with `git add -p`.

## Stretch

Delete your notes and rebuild the three commits using only `git add -p` through the unstaged patch, proving with `git status` that no hunk is left behind.

## Debrief questions

1. If the dry-run endpoint were wrong in production, which commit do you revert, and what survives?
2. Which is easier to review: three commits of 100–150 lines or one of 400? Why?
3. What makes a commit bisectable?

## Facilitator notes

**Solution sketch.** The three concerns are exactly the patch contract: `src/domain/import.ts` (CSV parse, row validation, `ImportPlan`), `src/routes/import.ts` plus `src/server.ts` wiring (`POST /imports` dry-run and apply), and `tests/import.test.ts` (coverage for both). Messages are conventional and concern-scoped. The PR body states the feature from `brief-3`, the risk, and the verification actually run (`npm test`, `npm run typecheck`, `npm run check:rules`). Reverting commit 2 leaves the parser and its tests intact, which is the whole point.

**What bad looks like.** One commit titled "feat: csv import" with the patch applied wholesale, a PR body that says "see diff", and review comments about formatting. Also bad: three commits where the middle one does not build, or messages that split by file instead of by concern — domain and route together, tests in another commit.

**Watch for.** Pairs applying the patch on a dirty tree: stop, run `git status --porcelain`, `git stash -u`, retry. Pairs who commit before staging by concern: show `git reset --soft HEAD~1` once; it is the recovery they will need in real work.

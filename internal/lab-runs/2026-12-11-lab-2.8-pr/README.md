# Lab 2.8 `/pr`, twice on one clone (2026-12-11, Claude Code 2.1.341)

Headless, one fresh clone of the built public repo taken through Labs 2.4 → 2.6 by Claude: the
`/tdd` prompt then ending "run npm test, and commit", the `solutions` reviewer with "Fix the first
point, then commit.", and Lab 2.6's worktree prompt (`proof/report.html` copied back). Then
`git switch module-2` and `/pr`, each in a new session. Same harness as
`../2026-12-11-lab-2.5-first-point/` (the `git commit` ask rule dropped on `main` for headless).

| | PR 1 (39 s) | PR 2 (38 s) |
|---|---|---|
| What changed | Diff sketch of `GET /tasks` and `POST /saved-filters`, file tree | Same, plus a list of the docs and the probe |
| Why | "named, workspace-wide task criteria (ADR 0003)"; no user reason | "belongs to the workspace, not to a person (ADR 0003)"; no user reason |
| How checked | Before: new test red on `main`'s `src/` (404 vs 201). After: typecheck, 4 rules, 25/25 | Before: same. After: `npm test` 25/25 only |
| What could break | Unknown `?filter=` returns every task; ADR's list/delete/unique not built; probe out of scope | Unknown `?filter=`; probe runs for everyone (ADR gaps listed outside the body) |
| Undo | "two-way door… a revert loses nothing" | Same |
| Brief 2 / ADR 0003 | Brief not mentioned; ADR named, path in the tree | Brief not mentioned; ADR named and listed by path |
| `proof/report.html` | Not mentioned | Not mentioned |

Branch: 4 commits, 9 files, +279/−1. Each commit passes `npm test` alone; the slice commit fails
`npm run check` (rule 2, an `as` assertion), and the Lab 2.5 reviewer's first point was that rule,
fixed by a one-line commit. That led to Lab 2.4's prompt saying "run npm run check".

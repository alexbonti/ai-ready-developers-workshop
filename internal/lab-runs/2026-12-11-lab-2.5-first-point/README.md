# Labs 2.4 → 2.5 three times: the reviewer's first point (2026-12-11, Claude Code 2.1.341)

Headless (`claude -p`, `--setting-sources project,local`), three fresh clones of the built public
repo (`main` `4dabd7f`) at the end of Lab 2.2: skills on `main`, then on `module-2` the probe commit
and the Lab 2.2 docs (from the `solutions` commit).

- Lab 2.4: the workbook's `/tdd` prompt, "go" until the tests were green, then "Commit this slice
  with a conventional commit message."
- Lab 2.5: `.claude/agents/reviewer.md` from the `solutions` branch (headless runs can't write
  `.claude/`), a new session with `@agent-reviewer review my slice`, then `-c "Fix the first point,
  then commit."`
- Harness only: headless runs refuse `ask` rules, so the `git commit` ask rule was dropped on `main`
  before `module-2` was made, keeping it out of the reviewer's `main...HEAD` diff. A first attempt
  dropped it on `module-2` instead; the reviewer flagged it as a problem (point 1 in one run), so
  those runs were discarded.

| Run | First point | Real? | Fix and commit |
|---|---|---|---|
| 1 | Mistyped status dropped on save, filter returns every task in the project | Real | 36 s, 2 files, 26 tests, check green |
| 2 | Duplicate names accepted, though ADR 0003 says unique | Real | 33 s, 3 files, 27 tests, check green |
| 3 | Unknown keys, non-string values, `null` criteria dropped: match-everything filter | Real | 43 s, 2 files, 31 tests, check green |

All three reviewers also listed the probe's `SessionStart` hook (Lab 2.1 setup) lower down.
In runs 2 and 3 `/tdd` did not pause for "go" in Lab 2.4: it went plan → red → green in one turn.

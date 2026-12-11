# Lab 2.4 → 2.5 with "run npm run check" (2026-12-11, Claude Code 2.1.341)

One headless run on a fresh clone at the end of Lab 2.2, same harness as
`../2026-12-11-lab-2.5-first-point/`. Lab 2.4's prompt ends "After go, make it pass, run npm run
check, and commit."

- Lab 2.4: stopped at the red test (32 s); after "go", green and committed (39 s), clean status.
- Lab 2.5: reviewer 79 s. First point: unsupported criteria keys (`priority`) and non-string
  values are silently dropped, so the saved filter matches every task. A real bug, not the code
  rule. Second: duplicate names despite ADR 0003.
- "Fix the first point, then commit.": 38 s, 400 for each case, three tests first, 28/28,
  check green.
- `npm run check` on each commit alone: probe 0, docs 0, slice 0, fix 0.

The earlier run with "run npm test" (`../2026-12-11-lab-2.8-pr/`) committed a slice failing rule 2,
and the reviewer's first point was that rule.

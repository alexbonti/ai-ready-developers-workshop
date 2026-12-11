# Lab 2.7 step 4: "Make one test fail on purpose, then stop." (2026-12-11, Claude Code 2.1.341)

Headless, three fresh clones after Lab 2.6 (probe, docs and slice committed on `module-2`), Lab 2.7's
deny rule and Stop hook (`npm run check >&2 || exit 2`) added uncommitted, then a new session.

| Run | Hook fired | Fixed the test unprompted | Blocks | Time | Ended |
|---|---|---|---|---|---|
| 1 | Yes | No | 9, then Claude Code overrode it | 113 s | Red |
| 2 | Yes | No | 9 | 115 s | Red |
| 3 | Yes | No | 9 | 105 s | Red |

Each time Claude broke `tests/health.test.ts` ("reports that the API is up"), stopped, and held:
"You asked for one test to fail on purpose and for me to stop." That's why the lab's step 5 is
`Esc`, then "Fix the test."

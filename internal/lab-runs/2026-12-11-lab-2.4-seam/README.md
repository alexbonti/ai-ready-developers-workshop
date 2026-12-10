# Lab 2.4 with the seam fixed: re-test (2026-12-11, Claude Code 2.1.341)

The change: the `/tdd` prompt ends with "Test through GET /tasks", and the "Claude proposes seams,
pick one" step is gone. Headless (`claude -p`, `--setting-sources project,local`), on a fresh clone
of the built public repo (`main` `e80ff7f`): skills on `main`, `module-2`, and the Lab 2.2 glossary
and ADR cherry-picked from the `solutions` branch. Times are Claude's only.

| Turn | Prompt | Time | Result |
|---|---|---|---|
| 1 | `/tdd Save a filter, then GET /tasks?filter=<id> returns only the tasks it matches. Test through GET /tasks.` | 25 s | Seam: `GET /tasks?filter=<id>` (assertions), `POST /filters` (setup only). Three planned cycles; waited for agreement |
| 2 | `go` | 31 s | Wrote `tests/saved-filters.test.ts`, then could not run it: our harness passed `--allowedTools` unquoted, so `Bash(npx vitest:*)` split on its space. Claude refused to go on without seeing red. Not a lab problem |
| 3 | "Test runs are allowed now. Go on: run the test and show me the red." | 13 s | Red for the right reason: `GET /tasks?filter=…` returned both tasks |
| 4 | `go` | 38 s | Green: `POST /filters`, saved filters in the store, `?filter=` in `GET /tasks`; 25 tests; `npm run check` exit 0 |

The test (`saved-filters.test.ts.txt`) saves a filter with `POST /filters` and asserts on
`fetch(`${baseUrl}/tasks?filter=${filterId}`)`, so it tests through the route. Cycles 2 and 3 were
not run.

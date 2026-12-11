# Lab 2.4 with "Show me the failing test and wait for go": three runs (2026-12-11, Claude Code 2.1.341)

Prompt: `/tdd Save a filter, then GET /tasks?filter=<id> returns only the tasks it matches. Test
through GET /tasks. Show me the failing test and wait for go.`

Headless, three fresh clones at the end of Lab 2.2 (same setup as `../2026-12-11-lab-2.5-first-point/`).
After each turn the run recorded what changed under `tests/` and `src/`; if no test existed yet, it
said "go" once.

| Run | Turns | Stopped before code? | Where it stopped |
|---|---|---|---|
| 1 | 1 (42 s) | Yes, `src/` untouched | After writing `tests/saved-filters.test.ts` and running it red: "Say go and I'll write the smallest implementation" |
| 2 | 2 (26 + 20 s) | Yes, `src/` untouched | First at the plan (asked to confirm the request shape: "I won't implement anything until you say go"); after "go", wrote the test, ran it red, stopped again |
| 3 | 1 (37 s) | Yes, `src/` untouched | After adding the test to `tests/tasks.test.ts` and running it red: "On go, I'll write only enough code to pass this test" |

Without the last sentence, two of three runs (see the Lab 2.5 record) went plan → red → green in one
turn with no pause.

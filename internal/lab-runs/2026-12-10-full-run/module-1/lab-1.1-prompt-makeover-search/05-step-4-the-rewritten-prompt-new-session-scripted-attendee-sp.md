# Step 4: the rewritten prompt, new session (scripted attendee spec)

Step 010 of the run · Claude prompt · exit 0

## Prompt

```text
GOAL:    Let users find tasks by title, because project lists are getting long.
WHERE:   GET /tasks in src/routes/tasks.ts, tests in tests/tasks.test.ts
RULES:   A new q parameter. Search the title only, case-insensitive, substring match.
         q works together with projectId and status. Archived tasks are excluded.
         An empty or blank q returns 400 in the usual error shape. Results keep their current order.
         No new packages. Don't touch README.md or any other doc.
EXAMPLE: GET /tasks?q=report returns tasks with Report or report in the title.
VERIFICATION:
         npm run check passes, with a test per rule.

Show me your plan before you change anything.
```

## What Claude did and said

```text
I'll look at the code first so the plan is grounded.
[tool] Bash cd "<taskflow>" && git ls-files && cat pack
[tool] Bash cd "<taskflow>" && cat AGENTS.md && sed -n 
[tool] Bash cd "<taskflow>" && grep -n "TaskFilter" -A5
Here's my plan. Nothing has been changed yet. Running `npm run check` on the current code passes: typecheck, rules and 24 tests.

## What I found

- `GET /tasks` (`src/routes/tasks.ts:32`) reads `projectId` and `status`, then returns `store.listTasks(filter)`. That returns tasks in the order they were inserted, which is the "current order".
- **`GET /tasks` returns archived tasks today.** `listTasks` doesn't check `archivedAt`.
- 400s go through `badRequest(message)`, which returns `{ error: { code: 'bad_request', message } }`.
- `check:rules` requires comments to stay under 15% of lines (currently 10.2%) and allows no `as` casts in `src/routes`. I'll keep comments short.

## Code change (only `src/routes/tasks.ts`)

1. Read `q = context.query.get('q')`.
2. If `q` is present and `q.trim() === ''`, return `badRequest('q must not be empty')`. This check runs with the existing `status` check, before the store is called. A missing `q` behaves exactly as it does today.
3. Build the `projectId` and `status` filter as today and call `store.listTasks(filter)`.
4. If `q` is present, filter that list in the route: keep tasks where `archivedAt === null` and `task.title.toLowerCase().includes(q.toLowerCase())`. Filtering the list keeps its order, and the store stays untouched.

## Tests (added to `tests/tasks.test.ts`, existing tests unchanged)

| Rule | Test |
|---|---|
| Case-insensitive (the example) | `Report`, `report` and `REPORT` titles match `q=report`; an unrelated title doesn't |
| Substring | `q=port` matches "Monthly report" |
| Title only | `q=todo` matches nothing when tasks have status `todo` but no "todo" in the title |
| With projectId | `q` plus `projectId` returns only matches in that project |
| With status | `q` plus `status=doing` returns only matching tasks in `doing` |
| Archived excluded | An archived task with a matching title isn't returned |
| Empty q | `?q=` returns 400 with `error.code === 'bad_request'` and a string message |
| Blank q | `?q=%20%20` returns 400 with the same shape |
| Order kept | Three matching tasks come back in the order they were created |

Then I'll run `npm run check`.

## Decisions to confirm

1. **Archived scope.** I plan to exclude archived tasks only when `q` is given. `GET /tasks` without `q` would still return archived tasks, as it does today. Excluding them everywhere would change existing behaviour, which is beyond this task. Tell me if you meant everywhere.
2. **Spaces around q.** A non-blank `q` is matched as sent, so `q=" report"` needs the leading space in the title. I can trim it before matching instead if you prefer.
3. **Docs.** `AGENTS.md` asks for new endpoints to be documented in the README and `fixtures/sample-requests.http`. Your rule says not to touch docs, so I'll skip both, and I'm treating the `.http` file as a doc.
4. **Lint.** `AGENTS.md` also mentions `npm run lint`, but there's no such script in `package.json`. I'll verify with `npm run check` only.

Shall I go ahead with these defaults?

--- turn: 43 s, 4 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0
```

Full transcript (stream-json): `transcripts/010.jsonl.gz`

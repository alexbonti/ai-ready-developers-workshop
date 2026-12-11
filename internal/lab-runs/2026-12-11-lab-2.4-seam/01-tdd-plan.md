# 01-tdd-plan

```text
[tool] Bash {"command": "cd \"<taskflow>\" && git ls-files | grep -v \"^\\.claude/skills\" | head -100 && ca
[tool error] cat reads a file by a relative path after a cd in a compound command; which file that is cannot be resolved statically while a Read() deny rule is configured, so this needs approval.
[tool] Bash {"command": "git -C \"<taskflow>\" ls-files", "description": "List tracked repo files"}
[tool] Read {"file_path": "<taskflow>"}
[tool] Read {"file_path": "<taskflow>"}
[tool] Read {"file_path": "<taskflow>"}
[tool] Read {"file_path": "<taskflow>"}
[tool] Read {"file_path": "<taskflow>"}
[tool] Grep {"pattern": "(?i)filter", "path": "<taskflow>", "glob": "{briefs/**,workbooks/module-2
[tool] Grep {"pattern": "(?i)(tdd|seam|2\\.3|/filters|saved)", "path": "<taskflow>
[tool error] Permission to read <taskflow>\workbooks\module-2.md has been denied.
[tool] Read {"file_path": "<taskflow>"}
I've read the glossary, ADR 0003 (saved filters are shared across the workspace and store the same criteria `GET /tasks` accepts), brief 2, the task routes and the existing tests. I haven't written any code yet. The TDD skill says the seams under test have to be agreed before the first test, so I need your call on these.

**What exists now:** `GET /tasks` filters by `projectId` and `status`. There is no way to save a filter yet, so the test's setup step (saving one) needs a new endpoint.

## Proposed seams

1. **`GET /tasks?filter=<id>`** (the seam you asked for). This is where the assertions go. Tests run through the real HTTP app, the same way `tests/tasks.test.ts` does.
   - *Catches:* whether a saved filter's criteria are stored and applied, end to end through the router, the store and the query handling.
   - *Misses:* the shape of the save response, and any validation done on save.
2. **`POST /filters`**, used only for setup. Tests call it to create a filter but assert nothing about it beyond taking the returned `id`.
   - *Catches:* nothing on its own. It only gets the test to the point where it can query.
   - *Misses:* the save endpoint's own contract (name uniqueness, payload validation). That belongs in its own slice later.

## Planned slices (one test, then the code for it, each time)

1. **Tracer bullet:** save a filter with `{ status: "doing" }`, create one `doing` task and one `todo` task, and check that `GET /tasks?filter=<id>` returns only the `doing` task.
2. Save a filter with both `projectId` and `status`, and check that both criteria apply together.
3. Check that an unknown filter id returns **404** with the standard `{ error: { code, message } }` body.

## Choices I'd make unless you say otherwise

- **Save payload:** `POST /filters { name, criteria: { projectId?, status? } }` returns `201 { id: "flt_…", name, criteria }`. Nesting the criteria matches the ADR's idea that a filter stores the same criteria `GET /tasks` takes.
- **`?filter=` combined with `?status=` or `?projectId=`:** I'd leave this out of scope with a `TODO(owner)` note rather than guess. The brief doesn't decide it.
- **Filter pointing at a deleted project:** also out of scope for this slice. The brief lists it as an open question.

Should I go ahead with these two seams and three slices, or do you want to change any of them, such as the payload shape or 404 rather than 400 for an unknown id?
[result] 24748 ms error= False session c4c1ea95-794e-4499-9386-b6c0e54974fa
```

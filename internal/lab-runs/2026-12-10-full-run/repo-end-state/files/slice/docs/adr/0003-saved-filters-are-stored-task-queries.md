# ADR 0003: Saved filters are stored `GET /tasks` queries

- Status: accepted
- Date: 2026-12-10
- Owners: platform

## Context

Teams keep typing the same filters into `GET /tasks` and want to save them
under a name. `taskflow` has no users or authentication, so nothing identifies
who made a request. `GET /tasks` can only filter by `projectId` and exact
`status`, so several filters people asked for ("high priority work that is not
done", "the tasks I meant to finish last week") cannot be expressed yet.

## Decision

- A saved filter is shared by the whole workspace. Personal filters wait for
  user identity.
- A saved filter has an id (`flt_…`) that never changes and a name. Names are
  trimmed, required, at most 120 characters, compared case-sensitively and
  unique; a duplicate returns `409 conflict`, the same rule as project names.
- A saved filter stores `criteria`: only parameters `GET /tasks` accepts,
  checked by the same parser `GET /tasks` uses. Unknown keys and empty
  `criteria` return `400`, so a filter never silently ignores a condition.
  New conditions are added to `GET /tasks` first; saved filters inherit them.
- A saved filter stores criteria, not results. Its tasks are worked out each
  time it is applied, so relative conditions added later (such as "last
  week") are resolved at apply time, never frozen at save time.
- A saved filter returns exactly what the equivalent `GET /tasks` query
  returns. That includes archived tasks, because `GET /tasks` does not hide
  them; hiding them would be a new condition on `GET /tasks`.
- A `projectId` that does not exist returns `400` when saving. Running a
  filter whose project has gone returns an empty list, as `GET /tasks` does.
- Clients apply a saved filter with `GET /tasks?filter=<id>`. An unknown or
  empty id returns `400`.
- Sending `filter` together with `status` or `projectId` returns `400` for
  now. Which side wins is undecided and will be settled by a prototype; any
  rule chosen later only accepts requests rejected today, so it breaks no
  client.
- Saved filters are kept in memory alongside projects and tasks, under
  ADR 0001, and are lost on restart.
- There is no separate sharing mechanism. Sharing a filter means sending the
  `?filter=<id>` URL.

## Considered options

- **A separate endpoint (`GET /saved-filters/:id/tasks`).** Rejected in favour
  of a query parameter on `GET /tasks`, which keeps one place where tasks are
  listed. The cost is the open question of how `filter` combines with
  explicit parameters.
- **Filters with their own condition language.** Rejected: it would create a
  second filtering engine that drifts from `GET /tasks`.

## Consequences

- The first slice covers `POST /saved-filters`, `GET /saved-filters` and
  `GET /tasks?filter=<id>`. Editing, deleting and fetching one filter come
  later.
- Follow-ups:
  - the precedence rule for `filter` with explicit parameters;
  - a condition on `GET /tasks` to hide archived tasks;
  - a priority condition on `GET /tasks`;
  - a "not done" condition, meaning status `todo` or `doing` whether or not
    the task is archived. It must not be read as "not archived": the overdue
    sweep archives tasks that are still `todo`;
  - date conditions. The brief's "the tasks I meant to finish last week"
    means "due date in the previous calendar week and status not `done`".
    There is no "I" until users or assignees exist. Weeks follow ADR 0002's
    local calendar days; which day a week starts on is left to that ticket;
  - personal filters once users exist;
  - what happens to filters when a project-delete route lands.

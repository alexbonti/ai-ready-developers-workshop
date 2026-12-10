# Edits Claude made in this lab

In order. Each shows the text it replaced and the new text.

## `GLOSSARY.md` (step 045)

Before:

````text
while `archivedAt` marks a task that left the board. When a brief says
"archived", check which sense is meant.
````

After:

````text
while `archivedAt` marks a task that left the board. When a brief says
"archived", check which sense is meant.

## Saved filter

A named task-list query that is kept so it can be reused. A saved filter
belongs to the whole workspace, not to one person, and it can only hold
conditions the task list itself accepts; it is not a separate query language.
Its conditions are called its criteria. Avoid "view", "saved search" and
"smart list" for this idea.
````

## `GLOSSARY.md` (step 047)

Before:

````text
## Saved filter

A named task-list query that is kept so it can be reused. A saved filter
belongs to the whole workspace, not to one person, and it can only hold
conditions the task list itself accepts; it is not a separate query language.
Its conditions are called its criteria. Avoid "view", "saved search" and
"smart list" for this idea.
````

After:

````text
## Workspace

The shared space that every project, task and saved filter belongs to.
Project names and saved filter names are unique within a workspace.

## Criteria

The conditions that choose which tasks to list, such as a project or a
status. Criteria select tasks; they do not change them. Avoid "filter" and
"query params" for this idea: "filter" on its own means a saved filter.

## Saved filter

Criteria kept under a name so they can be reused. A saved filter belongs to
the whole workspace, not to one person, and can only hold criteria that
listing tasks already accepts; it is not a separate query language. It keeps
its criteria, not its results, and works out its tasks afresh each time it is
used, so archived tasks appear unless its criteria exclude them. Avoid
"view", "saved search" and "smart list" for this idea.
````

## `docs/adr/0003-saved-filters-are-stored-task-queries.md` (step 047)

Before:

````text
- A `projectId` that does not exist returns `400` when saving. Running a
  filter whose project has gone returns an empty list, as `GET /tasks` does.
````

After:

````text
- A saved filter stores criteria, not results. Its tasks are worked out each
  time it is applied, so relative conditions added later (such as "last
  week") are resolved at apply time, never frozen at save time.
- A saved filter returns exactly what the equivalent `GET /tasks` query
  returns. That includes archived tasks, because `GET /tasks` does not hide
  them; hiding them would be a new condition on `GET /tasks`.
- A `projectId` that does not exist returns `400` when saving. Running a
  filter whose project has gone returns an empty list, as `GET /tasks` does.
````

## `docs/adr/0003-saved-filters-are-stored-task-queries.md` (step 047)

Before:

````text
- Follow-ups: the precedence rule for `filter` with explicit parameters;
  priority, "not done" and date conditions on `GET /tasks`; personal filters
  once users exist; what happens to filters when a project-delete route
  lands.
````

After:

````text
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
````

## `GLOSSARY.md` (step 048)

Before:

````text
Moving a task out of the active board without deleting it. Archiving sets
`archivedAt` and keeps the record readable; it is not the same as deleting.

"Archive" is also used informally in planning conversations to mean "done".
The API keeps the two ideas apart: `status: "done"` marks work that finished,
while `archivedAt` marks a task that left the board.
````

After:

````text
Marking a task as no longer part of active work, without deleting it.
Archiving sets `archivedAt`; an archived task stays readable and still appears
when tasks are listed, unless criteria exclude it.

"Archive" is also used informally in planning conversations to mean "done".
The API keeps the two ideas apart: `status: "done"` marks work that finished,
while `archivedAt` marks a task that left active work.
````

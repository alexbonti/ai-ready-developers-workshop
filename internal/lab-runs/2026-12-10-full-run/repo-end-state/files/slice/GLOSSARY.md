# Glossary

Shared vocabulary for this repository. When a term appears in a brief, an ADR
or a code review, it means exactly what is written here.

## Project

A named container for tasks. A project has an id, a unique name and a creation
timestamp. Tasks always belong to exactly one project.

## Task

A single piece of work inside a project. A task has a title, a status
(`todo`, `doing`, `done`), a priority (`low`, `normal`, `high`) and an optional
due date. It also carries `createdAt`, `updatedAt` and `archivedAt` timestamps.

## Archive

Marking a task as no longer part of active work, without deleting it.
Archiving sets `archivedAt`; an archived task stays readable and still appears
when tasks are listed, unless criteria exclude it.

"Archive" is also used informally in planning conversations to mean "done".
The API keeps the two ideas apart: `status: "done"` marks work that finished,
while `archivedAt` marks a task that left active work. When a brief says
"archived", check which sense is meant.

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

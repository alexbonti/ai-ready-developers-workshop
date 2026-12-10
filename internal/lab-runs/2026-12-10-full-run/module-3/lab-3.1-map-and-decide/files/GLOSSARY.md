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

Moving a task out of the active board without deleting it. Archiving sets
`archivedAt` and keeps the record readable; it is not the same as deleting.

"Archive" is also used informally in planning conversations to mean "done".
The API keeps the two ideas apart: `status: "done"` marks work that finished,
while `archivedAt` marks a task that left the board. When a brief says
"archived", check which sense is meant.

## Import

Creating many tasks in one project from a CSV file in a single request. An
import is either a dry run or an apply.

## Dry run

An import that only checks the file and reports its plan and row errors. It
creates nothing.
_Avoid_: preview, validate-only

## Apply

An import that creates tasks. It is all or nothing: if any row has an error,
no task is created.
_Avoid_: commit, execute

## Rejected apply

An apply whose file has at least one row error. It creates nothing, reports
its plan and row errors, and leaves its idempotency key free. It is different
from a request that is malformed as a whole, which gets no row report.
_Avoid_: failed import, partial import

## Plan

The tasks an import would create: one entry per valid row, in file order, with
its line number and the values the task would be saved with. Invalid rows are
never part of the plan.

## Idempotency key

A name the client gives an apply so that sending the apply again cannot create
its tasks twice. A key stands for one apply across all projects. Only an apply
that created tasks uses up its key; dry runs and rejected applies leave it
free. A used key stays used until the store is reset.

## Replay

An apply sent again with a used idempotency key and the same project and file.
It creates nothing and returns the original result as it was, marked as a
replay. The same key with a different project or file is not a replay; it is
rejected.
_Avoid_: retry (a retry is what the client does; a replay is what the server
answers)

## Row error

A problem with one data row of an import file, identified by its line number
(the header is line 1) and, when the problem is in one column, by that column.
One row can have several row errors, one per problem. A row with errors is
left out of the plan.
_Avoid_: validation failure, bad line

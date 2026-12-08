# PR template

A fill-in template for a **PR body**: the description a reviewer reads before looking at the code. Use
it for any change an agent helped with. In Session 2, lab 2.4, you copy the block below into
`../notes/pr-body.md` and fill it in (you won't push anything during the labs, so the PR body lives in
your notes). If a section is hard to fill in, the change is not ready yet.

## The template

```
## What
One paragraph. What changes for the user, not which files changed.

## Why
The problem, the ticket/spec link.

## How verified
Exact commands and what they printed:
- npm test → <n> passed
- npm run check → green
- manual: <scenario> → <observed>

## Scope
Touches: <paths>. Deliberately not touched: <paths>.

## Risk and rollback
- One-way door? yes/no — data migration, external service, auth/permissions/secrets, public API?
- Rollback: revert this PR / flag <name> / restore <backup>.

## Review notes
Where should a reviewer look hardest, and why. Anything you are unsure about.
```

What the less obvious sections mean:

- **How verified** — the commands you ran and what they printed, so someone else can run them too.
- **Scope** — which files the change touches, and which ones you chose not to touch.
- **One-way door** — a change that is expensive or impossible to undo: a data migration, a call to an
  outside service, a change to who can access what (auth, permissions, secrets), or a public API.
  A **two-way door** is a change you can simply undo later.
- **Rollback** — how to undo the change if it breaks: revert the PR, turn off a feature flag, or
  restore a backup.

Filled example lines, for the CSV import in lab 2.4 (`briefs/brief-3.md`):

```
## Why
Users need to bring existing tasks in from a CSV file (briefs/brief-3.md).

## How verified
- npm run check → green
```

## The reviewer's first three questions

1. Does "How verified" list commands someone else can run?
2. If this PR is a one-way door, does it say how to roll back?
3. Does the diff match the stated scope, or did it grow?

## How big is too big?

| Lines changed | What it means |
|---|---|
| < 100 | Quick to review. Still read it. |
| 100–400 | Normal for one change with one purpose. |
| 400–1,000 | Split it, unless it is generated or repetitive code. |
| > 1,000 | Too big to review. Split it into stacked PRs with a merge order. |

**Stacked PRs** are a chain of small PRs, each built on the one before. Each PR can be reviewed on its
own. Each later PR says which earlier PR it depends on. Put the hard-to-undo change (the one-way door)
in the last PR. Or hide the new path behind a feature flag, so old and new both work until the last PR
is merged.

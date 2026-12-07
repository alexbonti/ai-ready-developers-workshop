# PR template

Paste this into the PR body for any agent-assisted change. If a section is hard to fill, the change
is not ready.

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
- One-way door? yes/no — data migration, external service, security window, public contract?
- Rollback: revert this PR / flag <name> / restore <backup>.

## Review notes
Where should a reviewer look hardest, and why. Anything you are unsure about.
```

## Reviewer's first three questions

1. Does the "How verified" section contain commands someone else can run?
2. Is there a rollback for the one-way door, if this PR opens one?
3. Does the diff match the stated scope, or did it grow?

## Size guide

| Diff | What it means |
|---|---|
| < 100 lines | fast review; still read it |
| 100–400 lines | normal for one logical change |
| 400–1,000 lines | split it, unless it is generated/repetitive |
| > 1,000 lines | unreviewable; split into stacked PRs with a merge order |

Stacked PRs: each PR is reviewable on its own, later PRs declare their dependency, and the stack ends
with the one-way door (or a feature flag that keeps both paths live until the last PR lands).

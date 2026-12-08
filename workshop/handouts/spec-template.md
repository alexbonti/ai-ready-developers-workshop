# Spec and ticket template

Two fill-in templates. A **spec** is a one-page description of a feature: what it is for and the
decisions behind it. A **ticket** is one small piece of that feature that an agent can build on its
own. In Session 2, lab 2.2, the scribe copies the spec headings into `../notes/spec.md`, fills them
in during the interview, then writes three tickets below it. Keep that file: Session 3 builds on it.

Write one spec per feature. Write one ticket per piece of work that an agent can finish in one
conversation, before its **context window** (everything it can see at once) fills up. Keep both short.

## The spec (one page)

```
# <Feature name>

## Problem
What hurts today, for whom, and the evidence (a request, a support ticket, a number).

## Outcome
What is true after this ships. One or two sentences, observable.

## Terms
The domain words this feature needs, with one-line definitions. Add new words to GLOSSARY.md.

## Decisions
The choices we made and why (append to an ADR if the decision will outlive the feature).
- Decision — reason — what we rejected.

## In scope
Bullets.

## Out of scope
Bullets. List generously; this list stops the work from quietly growing.

## Open questions
Owner + deadline. If an open question blocks a ticket, the ticket is blocked.

## Acceptance
The checks that prove it works: commands, scenarios, expected behavior.

## Prototype / references
Link to the prototype, screenshot, or the existing screen/file to imitate.
```

What the headings mean:

- **Outcome** — something you could see or test once the feature is live.
- **Terms** — the words the team must agree on. For saved filters (`briefs/brief-2.md`), write down
  what a "saved filter" is.
- **Decisions** — what you chose, why, and what you turned down. An **ADR** (architecture decision
  record, like the files in `docs/adr/`) is where a long-lived decision is written down.
- **In scope / Out of scope** — what this feature includes, and what it deliberately does not. List
  out-of-scope items generously.
- **Open questions** — things nobody has decided yet. Give each one an owner and a deadline.
- **Acceptance** (the **acceptance criteria**) — the checks that prove the feature works: commands to
  run, scenarios to try, and what should happen.

## The ticket (one per piece)

```
# <Ticket title>

Part of: <spec link>
Blocked by: <ticket ids, or "none">
Door: one-way / two-way

## Context
What the agent needs to know to start without re-reading everything: files, terms, patterns.

## Change
The smallest coherent change. If it needs more than ~5 files, it is probably two tickets.

## Acceptance
- [ ] Behavior: <scenario> → <expected>
- [ ] Tests: <named cases>
- [ ] Gates: npm run check is green
- [ ] Scope: no changes outside <paths>

## Out of scope
What a reviewer should reject in this PR.

## Done when
Merged, gates green, spec updated if a decision changed.
```

What the fields mean:

- **Blocked by** — the tickets that must be finished first, or "none".
- **Door** — **one-way** if the change is expensive to undo (for example a data shape or a public
  API), **two-way** if you can simply change it later. Lab 2.2 asks you to mark each ticket.
- **Acceptance** — 2–3 checks that a test or a `curl` command could prove.

## Why this works

- The spec settles product decisions before anyone writes code. The agent should *use* decisions
  you made, not make them for you.
- Each ticket fits in one agent conversation. A ticket is also the unit you run in parallel, review,
  and undo.
- "Blocked by" is written down, so agents working in parallel don't build against a shape that isn't
  agreed yet.
- "Out of scope" helps the reviewer. Instead of arguing about taste, they check the change against a
  list.

## Example: one feature, three tickets

Feature: saved filters on the task list. Terms: `filter`, `view`, `owner`.
Tickets: (1) filter model + validation, (2) storage + endpoints, (3) apply the filter when the list
loads + tests.
Ticket 2 is blocked by ticket 1, because it needs ticket 1's filter shape. Ticket 3 is blocked by
ticket 2, because it needs ticket 2's endpoint. That chain of "blocked by" links is also the order in
which parallel agents' work gets merged.

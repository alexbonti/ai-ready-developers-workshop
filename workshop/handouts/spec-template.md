# Spec and ticket template

A spec is the destination document. Tickets are the slices. Write the spec once per feature; write a
ticket per slice that fits one context window. Both are short on purpose.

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
Bullets. Be aggressive; this is where scope creep dies.

## Open questions
Owner + deadline. If an open question blocks a ticket, the ticket is blocked.

## Acceptance
The checks that prove it works: commands, scenarios, expected behavior.

## Prototype / references
Link to the prototype, screenshot, or the existing screen/file to imitate.
```

## The ticket (one per slice)

```
# <Ticket title>

Part of: <spec link>
Blocked by: <ticket ids, or "none">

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

## Why this works

- The spec removes product decisions from implementation time. The agent should be *plugging in*
  decisions, not making them.
- Each ticket is sized for one context window. That is the unit of parallel work, review and revert.
- "Blocked by" is explicit, so parallel agents do not race on the same contract.
- "Out of scope" is a review tool: it turns a taste argument into a checklist item.

## Example slice (a feature with three tickets)

Feature: saved filters on the task list. Terms: `filter`, `view`, `owner`.
Tickets: (1) filter model + validation, (2) persistence + endpoints, (3) apply-on-load + tests.
Ticket 2 is blocked by ticket 1's filter shape; ticket 3 is blocked by 2's endpoint. That blocking
graph is the merge order for parallel agents.

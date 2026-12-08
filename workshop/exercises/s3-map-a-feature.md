# S3 · Map a feature

**Timebox:** 8 min · **Grouping:** trios: owner (knows the feature), mapper (writes), skeptic (asks "decided, or fog?") · **Output artifact:** `map.md` *(new)* with one frontier ticket circled

## Goal

Plan work that is too big for one session as a map of decision tickets, so each session can pick one
ticket, resolve it, and stop, instead of one giant session that drifts out of its sharp zone.

## Inputs

- The feature you brought from Module 2 homework, with your spec and tickets from
  `exercises/s2-grill-to-tickets.md`.
- Fallback feature: `briefs/brief-3.md` (CSV bulk import). It has five separate concerns (parse and
  validate, dry run, apply, idempotency, error report), which is exactly the shape that overflows one
  session.
- `handouts/map-template.md`.

## Steps

1. **Destination** (1 min). One or two lines: what is true when this is done, from the user's side.
2. **Decisions so far** (2 min). One line each, each linked to the ticket that holds the reasoning
   (`→ #3`). If a line has no ticket, it is not decided yet: move it to Fog.
3. **Fog** (2 min). Every question nobody has answered. The skeptic's job is to push items here.
4. **Out of scope** (1 min). At least two lines. This is where you stop the build from wandering.
5. **Tickets and blockers** (1 min). One question per ticket. Mark which ticket blocks which.
6. **Find the frontier** (1 min). Circle every open ticket whose blockers are all closed. That is what
   a session may pick up next. Everything else waits.

## Output artifact

`map.md` with the four sections, a ticket list with blocking edges, and the frontier circled.

## Success signal

A teammate could open `map.md` cold, pick the circled ticket, and know what to decide without asking
you. Nothing in Decisions is missing a link.

## Hint

If you are writing code-shaped detail ("use a Map keyed by idempotencyKey"), you have left planning.
The map is done when nothing is left to decide, not when the design is complete.

## Stretch

Write the `HANDOFF.md` (see `handouts/handoff-template.md`) a fresh session would need to resolve the
circled ticket: links, not copies, and the skills it should load.

## Debrief questions

1. How many lines moved from Decisions to Fog once the skeptic pushed?
2. Which ticket blocks the most others, and could it be split?
3. How many sessions do you think this feature needs now? How many did you assume before?

## Facilitator notes

**Fallback map for `brief-3`** (one reasonable cut; do not hand it out before they try):

- Destination: teams import their open tasks from CSV, see every bad row with its line number, and can
  retry safely.
- Decisions: CSV columns are `title,priority,dueDate` (from the brief); validation lives in
  `src/domain/`, HTTP in `src/routes/` (from the brief).
- Fog: max file size? Is a row with an unknown priority an error or a default? How long is an
  idempotency key remembered, given the store is in memory (ADR 0001)? Does dry run consume the key?
- Out of scope: Excel files, async imports, updating existing tasks.
- Tickets: T1 row parser and validator (no blockers) · T2 dry-run plan and error report (blocked by T1)
  · T3 apply in one go (T2) · T4 idempotency and replay (T3 + the fog question on key lifetime).
- Frontier: T1, plus the key-lifetime question as its own decision ticket.

**What bad looks like.** A to-do list ("build parser, build endpoint, write tests") with no
decisions and no fog. It reads as a plan and hides every question the model will answer silently in
code.

**Link to the fixtures.** `fixtures/agent-dump.patch` is one big agent attempt at this brief: 417
lines in one go. It is a good "what happens without a map" example if the room wants one.

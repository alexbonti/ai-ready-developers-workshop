# S2 · Grill to tickets

**Timebox:** 8 min (6 min grill + 1.5 min tickets) · **Grouping:** trios — product owner / griller / scribe · **Output:** 1-page spec + 3 tickets on paper or a scratch doc

## Goal

Turn `briefs/brief-2.md` into a destination document and three units of work **before** any implementation starts, so the agent cannot make product decisions you never approved.

## Inputs

- `starter-repo/briefs/brief-2.md` — a product request, deliberately ambiguous.
- `handouts/spec-template.md` — the spec headings (Problem, Outcome, Terms, Decisions, In scope, Out of scope, Open questions, Acceptance) and the ticket shape (Context, Change, Acceptance, Blocked by, Out of scope).
- `handouts/concept-cards.md` — cards 2.2 (grill → spec → tickets) and 1.1 (a prompt is a spec).

## Steps

1. **(0:30)** Assign roles. Product owner answers; griller asks; scribe writes. Skim the brief — do not solve it yet. In pairs, the product owner also scribes.
2. **(6:00)** Grill. Rules for the griller: **one question per turn, no lists**, no "and also". Start with the decision that costs the most to get wrong. Rules for the product owner: answer from the brief; "not specified" is a valid answer; if you invent, say "I'm inventing" so the scribe records it as an assumption.
3. **(during the grill)** The scribe writes each settled answer under its heading as it lands (Problem, Outcome, Terms, Decisions, In scope, Out of scope, Open questions, Acceptance). An answer that lands in **Open questions** is still a result — it is where the agent would otherwise decide for you.
4. **(6:00–7:00)** Stop the grill mid-sentence. Split the spec into **3 tickets**, each startable alone and small enough to hand to an agent in one context window. Use the ticket fields from the handout: Context, Change, Acceptance, Blocked by, Out of scope.
5. **(7:00–8:00)** Give each ticket 2–3 acceptance criteria that a test or a `curl` could check, one blocker (or "none"), and a mark: one-way door (data, contract, public API — expensive to undo) or two-way door.
6. **(last 30 s)** Swap specs with another trio. Can they start ticket 2 without asking you a question? If not, mark the gap.

## Output artifact

A spec skeleton with at least one line per heading and at least two **Out of scope** items, one **Terms** line defining "saved filter", and 3 tickets in this shape:

| Ticket | Change (one line) | Acceptance | Blocked by | Door |
|---|---|---|---|---|
| 1. ____ | ____ | given/when/then ×2 | none | two-way |
| 2. ____ | ____ | given/when/then | ticket 1 | one-way |
| 3. ____ | ____ | given/when/then | ticket 2 | two-way |

## Success signal

Another trio can start ticket 2 from your spec without asking you anything. Every acceptance criterion is checkable by a test or a `curl`. Every ticket names a blocker or says "none". Each ticket would fit one agent session.

## Hint

"Not specified" is an answer, not a failure — the failure is a product owner improvising silently. Make inventions visible and they become assumptions you can review. And if the griller asks two questions in one turn, the second one gets a worse answer.

## Stretch

Take ticket 1 to Claude Code: *"Restate these acceptance criteria as a test list. Do not write code."* If it invents a criterion, your spec has a gap — write the missing line.

## Debrief questions

1. What question changed the design?
2. Which answer was "not specified", and did it become an open question or a non-goal?
3. Where would an agent have made a product decision for you if you had skipped the grill?

## Facilitator notes

**Answer sketch — the six ambiguities in `briefs/brief-2.md`:**

| Ambiguity | A defensible answer | What it forces |
|---|---|---|
| Per user or team? | Pick one for v1, say why in a line | Ownership, permissions, test data |
| Where stored? | In-memory store, so filters reset on restart (ADR 0001) | **Out of scope:** persistence is a non-goal, not a bug |
| Named and unique? | Yes; unique per scope; rename out of scope | Validation rules and error cases |
| Shareable? | Team-visible is enough; no links | A non-goal that kills a whole ticket |
| How applied? | `GET /tasks?savedFilterId=` style query parameter, not client-side | Tests that call the API, not the UI |
| Points at a deleted project? | Pick one: empty list or an error; write it in Acceptance | Error behavior and the test that pins it |

**The handout's example slice is this same feature** (saved filters, three tickets: filter model + validation, persistence + endpoints, apply-on-load + tests). Groups that copy the shape are fine — they have done the exercise if their decisions and blockers are their own. The blocking graph is the merge order, which is the Session 3 payoff.

**What bad looks like.** A ten-question dump answered in one breath; the product owner answering "whatever you think" three times; a spec that is a feature list; three tickets that all say "done when it works"; no Out of scope items; no blockers; tickets that each need the whole system in the window.

**Do not pre-empt C3.** If a group's filter touches due dates, the `isOverdue` fault may surface. Let the red-team exercise catch it; do not reveal it in the C2 debrief.

**Groups of 2.** The product owner also scribes; the griller reads the answers back at 6:00 to check the spec matches what was said.

# S2 · Grill to tickets

**Time:** 8 min (0:30 roles, 5:30 grill, 1:30 tickets, 0:30 swap) · **Who:** groups of three: product owner, griller, scribe · **You'll hand in:** a one-page spec and 3 tickets in `../notes/spec.md`

## Goal

`briefs/brief-2.md` is a vague feature request. Interview the product owner about it until the
important decisions are written down. Then cut the spec into three tickets. Do all of this **before**
anyone writes code. That way the agent cannot make product decisions you never approved.

"Grilling" means asking the product owner one sharp question at a time until each decision is clear.

## What you need

- `starter-repo/briefs/brief-2.md`: a product request (saved filters). It is vague on purpose.
- `handouts/spec-template.md`. It has the spec headings: Problem, Outcome, Terms, Decisions, In scope,
  Out of scope, Open questions, Acceptance. It also has the ticket fields: Context, Change,
  Acceptance, Blocked by, Out of scope.
- `handouts/concept-cards.md`: cards 2.2 (grill → spec → tickets) and 1.1 (a prompt is a spec).

## Steps

1. **0:00–0:30 · Set up.** Pick roles. The product owner answers. The griller asks. The scribe
   writes. Everyone skims the brief; do not solve it yet. The scribe copies the headings from
   `handouts/spec-template.md` into `../notes/spec.md`. In a pair, the product owner also writes.
2. **0:30–6:00 · Grill.**
   - *Griller:* ask **one question at a time**. No lists, no "and also". Start with the decision that
     would be most expensive to get wrong.
   - *Product owner:* answer only from the brief. "Not specified" is a fine answer. If you make
     something up, say "I'm inventing", so the scribe writes it down as an assumption.
   - *Scribe:* during the grill, write each answer under its heading as soon as it is settled. An
     answer that goes under **Open questions** is still a result. It marks a place where the agent
     would otherwise decide for you.
3. **6:00–7:00 · Cut three tickets.** Stop the grill, even mid-sentence. Split the spec into **3
   tickets**. Each one should be possible to start on its own. Each one should be small enough to give
   to an agent in one session, without filling its context window (everything the agent can see in
   one conversation). Use the ticket fields: Context, Change, Acceptance, Blocked by, Out of scope.
4. **7:00–7:30 · Make them checkable.** Give each ticket:
   - 2–3 acceptance criteria that a test or a `curl` command could check,
   - one blocker, or "none",
   - a mark: **one-way door** or **two-way door**. A one-way door is a decision that is expensive to
     undo, such as data shape, a contract, or a public API. A two-way door is one you can simply
     change later.
5. **7:30–8:00 · Swap.** Give your spec to another group. Could they start ticket 2 without asking
   you anything? If not, mark what was missing.

## What you'll have at the end

A spec in `../notes/spec.md` with:

- at least one line under every heading,
- at least two **Out of scope** items,
- one **Terms** line that defines "saved filter",
- 3 tickets in this shape:

| Ticket | Change (one line) | Acceptance | Blocked by | Door |
|---|---|---|---|---|
| 1. ____ | ____ | given/when/then ×2 | none | two-way |
| 2. ____ | ____ | given/when/then | ticket 1 | one-way |
| 3. ____ | ____ | given/when/then | ticket 2 | two-way |

Keep `../notes/spec.md`. Session 3 builds on these three tickets.

## How you know it worked

- Another group can start ticket 2 from your spec without asking you anything.
- Every acceptance criterion can be checked by a test or a `curl` command.
- Every ticket names a blocker or says "none".
- Each ticket fits in one agent session.

## If people get stuck

"Not specified" is an answer, not a failure. The failure is a product owner quietly making things up.
When inventions are said out loud, they become assumptions you can review. And if the griller asks
two questions in one turn, the second one gets a worse answer.

## If they finish early

Take ticket 1 to Claude Code and ask:
*"Restate these acceptance criteria as a test list. Do not write code."*
If the agent invents a criterion, your spec has a gap. Write the missing line.

## Questions for the debrief

1. Which question changed the design?
2. Which answer was "not specified"? Did it become an open question, or something out of scope?
3. Where would an agent have made a product decision for you if you had skipped the grill?

## Facilitator notes

**Answer sketch: the six unclear points in `briefs/brief-2.md`.**

| Unclear point | A good answer | What it decides |
|---|---|---|
| Per user or per team? | Pick one for v1, and say why in one line | Ownership, permissions, test data |
| Where is it stored? | In the in-memory store, so filters reset on restart (ADR 0001) | **Out of scope:** keeping filters after a restart is left out on purpose; it is not a bug |
| Named and unique? | Yes; unique within its owner (user or team); renaming is out of scope | Validation rules and error cases |
| Shareable? | Visible to the team is enough; no share links | Something out of scope that removes a whole ticket |
| How is it applied? | A query parameter like `GET /tasks?savedFilterId=`, not on the client | Tests that call the API, not the UI |
| Points at a deleted project? | Pick one: an empty list or an error; write it under Acceptance | Error behavior, and the test that pins it |

**The spec handout's example uses this same feature.** Its example is saved filters, split into three
tickets: filter model and validation; storage and endpoints; apply on load, plus tests. Groups that
copy that shape are fine. They have done the lab if the decisions and blockers are their own. The
"blocked by" links between tickets give the merge order. That is what Session 3 builds on.

**What bad looks like.**

- Ten questions asked at once and answered in one breath.
- The product owner answering "whatever you think" three times.
- A spec that is just a feature list.
- Three tickets that all say "done when it works".
- No Out of scope items.
- No blockers.
- Tickets that each need the whole system loaded into the agent's window.

**Do not give away concept 3 of this session.** If a group's filter touches due dates, the `isOverdue`
boundary may come up. The kill-a-mutant lab (concept 3) works right next to it. Do not reveal it in
the debrief for this lab (concept 2).

**Groups of two.** The product owner also writes. At 6:00, the griller reads the answers back to check
that the spec matches what was said.

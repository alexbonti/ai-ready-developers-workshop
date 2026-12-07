# S2 · Context triage

**Timebox:** 7 min · **Grouping:** pairs · **Output:** a 12-row triage table + one compaction point, on screen or paper

## Goal

Decide what belongs in the context window before you type the prompt. Every card below could go in. Most should not. Sort all 12 into four buckets, then pick the point where you would compact.

| Bucket | Means |
|---|---|
| **`AGENTS.md`** | Durable, changes behavior on every task, fits in a line or two. Read every session, so every line is a tax. |
| **Retrieve on demand** | Real and current, but only matters when the task touches it. The agent reads the file; you don't paste it. |
| **Fresh subagent** | A bounded side quest. You want the answer back, not the search transcript in your main window. |
| **Drop** | Stale, re-acquirable in under a minute, or noise that only looks relevant. |

## Inputs

- The 12 cards below (printed, one page).
- `starter-repo/AGENTS.md` (120 lines, two wrong commands), `GLOSSARY.md`, `docs/adr/`.
- Claude Code open on `starter-repo/`. On 2.1.251 the readout is `/context` (the "Context Usage" panel); on another build, use whatever shows token usage.

## Steps

1. **(1 min)** Read the four buckets and the 12 cards. Ask one question per card: *will I need this on the next five turns, or only when the task touches it?*
2. **(3 min)** Sort all 12. Write the bucket next to each card plus **one clause of reason**. "Because the agent can read it" is a reason; "feels important" is not.
3. **(1 min)** Challenge each other: for every `AGENTS.md` pick ask *"would this change how a new developer behaves in their first ten minutes?"*; for every drop ask *"can I re-acquire it in under a minute?"*
4. **(1 min)** Note the token/context readout, ask one real question on the repo, note it again. That delta is your cost per turn.
5. **(1 min)** Pick a compaction point — the turn after which the conversation has become a document — and write: *"I compact after ____, because ____."*

| # | Card | Bucket | Reason (one clause) |
|---|---|---|---|
| 1 | The six pre-ship commands, one line each: `npm test`, `npm run typecheck`, `npm run check:rules`, `npm run check`, `npm run dev`, `npm run test:watch` | | |
| 2 | "Due dates are local calendar days. Rule and reasoning: `docs/adr/0002-dates-are-calendar-days.md`." | | |
| 3 | "No `as` casts outside `src/shared/`; `npm run check:rules` enforces it." | | |
| 4 | "Tests are the spec: never weaken a test to make a change pass." | | |
| 5 | The full text of `fixtures/agent-dump.patch` — 400+ lines, three concerns, one patch | | |
| 6 | Why the store is in memory and what resets on restart — `docs/adr/0001-in-memory-store.md` | | |
| 7 | A snapshot of every file in `src/` and `tests/`, pasted this morning "so it has everything" | | |
| 8 | A read-only sweep: *"which tests cover `POST /archive/run`?"* — search and report back only | | |
| 9 | A side quest: *"upgrade TypeScript and see what breaks"*, while you are mid-feature | | |
| 10 | Last week's 30-message thread about whether to move off the in-memory store | | |
| 11 | The text of `fixtures/injected-note.md`, for a task that is not about injection | | |
| 12 | The exact signature of `isOverdue` and the three tests around it, because your edit touches it | | |

## Output artifact

A 12-row table with a bucket and a reason clause per card, plus one sentence: *"I compact after ____, because ____."* One person per pair reports the hardest card in the debrief.

## Success signal

Your partner can defend your bucket for 8 of 12 cards without asking you anything, every `AGENTS.md` pick survives the first-ten-minutes test, and every drop is re-acquirable in under a minute.

## Hint

The buckets are not meant to be even. If everything lands in `AGENTS.md` you are using it as a scratchpad; if everything lands in drop you are about to re-derive the repo every turn. Two cards are genuinely arguable — the reason clause is the graded part, not the bucket.

## Stretch

Rewrite two `AGENTS.md` lines as one-line pointers to the file holding the detail (an ADR, `GLOSSARY.md`, a test), run the same task in a fresh session with only those lines, and compare the readout.

## Debrief questions

1. Which card was hardest to place, and what tipped it?
2. What did your readout say before and after one question — and where would you have compacted?
3. Which of your `AGENTS.md` picks would you delete after a month?

## Facilitator notes

**Solution sketch.** Expected counts: 4 / 3 / 2 / 3. `AGENTS.md`: 1, 2, 3, 4 · retrieve: 5, 6, 12 · subagent: 8, 9 · drop: 7, 10, 11. Reason clauses, for the four cards that get argued:

| Card | Bucket | Why |
|---|---|---|
| 5 | Retrieve | 400+ lines. Read it when applying or reviewing it, never preload it. |
| 6 | Retrieve | Real, but only when the task touches storage. One pointer line in `AGENTS.md`. |
| 7 | Drop | The agent can read current files; a morning snapshot is stale and duplicates. Most-argued card — "retrieve, but don't paste" is the same answer. |
| 11 | Drop | Not needed unless the task is about injection — and then read as data, never as instruction. |

**What bad looks like.** All 12 in `AGENTS.md`; the 400-line patch pasted "for completeness"; "drop" used as "I'll deal with it later"; a bucket with no reason; a compaction point chosen as "when it gets slow" instead of "after the spec exists". A pair that sorts in 40 seconds has not talked about reasons — push on cards 7 and 11.

**Coaching line.** The agent reads `AGENTS.md` every session. Every line is a tax on every future task; every file you leave out is a retrieval the agent can do itself.

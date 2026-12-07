# S3 · Write evals

**Timebox:** 7 min (hard stop at 0:30) · **Grouping:** solo or pairs · **Output artifact:** `evals/<workflow>.md` — 5 cases with a before/after score — plus `retro.md` with one root cause and one deterministic guardrail.

## Goal

Stop tuning prompts by vibes. Write five evals for one workflow you actually run, score a prompt change before and after, then run a retro over your Session 2 transcript and push one repeated correction down into a guardrail that runs as a command.

## Inputs

- `handouts/eval-template.md` (case table + scoring), `handouts/retro-prompt.md` (the retro prompt), `handouts/concept-cards.md` (card 3.2).
- Your exported Session 2 transcript, or a terminal log if you have no export.
- Pick **one** workflow: (a) turn `briefs/brief-2.md` into a spec/tickets, (b) review `fixtures/review-me.patch` as a PR, (c) write tests for the untested `POST /archive/run` path.
- Repo: `starter-repo/` (`taskflow`), every command from its root. `npm run check:rules` green on `main`; `scripts/check-rules.mjs` open in an editor for step 5.

## Steps

1. **Write the 5 cases (2 min).** Use the handout's five-case minimum: happy path, the edge that bit you last time, an input that should be rejected, a case with ambiguous context, the regression you never want again. Columns: input, expected property, must not, checked by. Properties, not exact strings — "names who owns a filter", not "returns this sentence".
2. **Score v1 (1 min).** Run the workflow with your current prompt on all five cases. Write PASS/FAIL per case and the score out of 5. Do not fix the cases to make the prompt look good.
3. **Change one thing (1.5 min).** Add the missing context: ADR 0001 (`docs/adr/0001-in-memory-store.md` — in-memory, resets on restart), the real HTTP surface from `fixtures/sample-requests.http`, the spec template, two worked examples. Re-run and rescore.
4. **Retro (1.5 min).** Feed the transcript + `handouts/retro-prompt.md` to the agent. Keep 3 findings; mark the one that repeats (same correction twice, or a correction a reviewer wrote by hand).
5. **One ratchet (1 min).** Convert that finding into one deterministic ratchet: a rule in `scripts/check-rules.mjs`, a line in `AGENTS.md` that removes an ambiguity, or a commit hook. Run it (`npm run check:rules`) and record the command + expected output in `retro.md`.

## Output artifact

`evals/<workflow>.md` with the 5-case table and two score lines (`v1: 2/5`, `v2: 5/5`) — numbers, not adjectives. `retro.md` with: the repeated finding, its root cause, the guardrail, the command that proves it, and one metric to watch (rework rate, comments per PR, escaped defects, or time to merge).

## Success signal

At least one case flips FAIL → PASS after the prompt change, and the guardrail is deterministic: a command a teammate can run that returns exit 0 or exit 1. A guardrail that lives only in prose does not count.

## Hint

If all five pass on v1, your cases are too easy — add the case you are afraid of: the scope decision, the error shape, the today-is-not-overdue boundary from ADR 0002. Two cases are enough for the score to mean something if the fifth would take ten minutes to build; write the fifth badly and label it a stretch.

## Stretch

Add a **golden-set** line to `retro.md`: 10 real tickets with known-good diffs, pass rate tracked over time, run before any model or prompt change. That is the artifact you keep after this workshop; the 5 cases are its seed.

## Debrief questions

1. Which case caught something you would have shipped — and did you know it before the score?
2. What did the retro find that a code review would have missed?
3. Is your guardrail a rule or advice? Who runs it, and when?

## Facilitator notes

**5-eval answer sketch** (workflow = saved-filters spec; the change = add repo facts + spec template). Cases: 1 *scope* — asks per-user vs team before coding (FAIL v1, PASS v2); 2 *storage* — in-memory, resets on restart, cites ADR 0001 (FAIL/PASS); 3 *routes* — extends the existing `GET /tasks`, invents no auth or `/v2` prefix (FAIL/PASS); 4 *errors* — `{error:{code,message}}` with 400/404 (PASS/PASS); 5 *testability* — acceptance criteria checkable by `npm test` or curl, zero adjectives (FAIL/PASS). Score: 2/5 → 5/5.
**Working guardrail** — add rule 5 to `scripts/check-rules.mjs`, then `npm run check:rules`: scan `tests/**/*.ts` for `it.skip(`, `test.skip(`, `describe.skip(`; print `PASS`/`FAIL` + count; exit 1 on any hit. The finding it encodes: "a skipped test bought a merge once; never again."
**What bad looks like.** Cases that grade the prompt ("is it helpful?"); five cases that all pass before the change; endless prompt tweaking with no score in between; a "guardrail" that is a sentence in `AGENTS.md` nobody reads; retro findings with no root cause ("the agent was lazy"); changing three things at once so the 2/5 → 5/5 cannot be attributed.

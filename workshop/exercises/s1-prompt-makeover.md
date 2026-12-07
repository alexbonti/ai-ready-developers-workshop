# S1 · Prompt makeover

**Timebox:** 6 min · **Pairing:** pairs, driver and navigator, swap at 3:00 · **Output artifact:** `prompt-v2.md` plus one `git diff --stat` line

## Goal

Turn one bad prompt from the pre-work board into a specification the agent can act on, run it once against `taskflow`, and measure whether the first attempt matched the intent.

## Inputs

- The pre-work "failed prompts" board. If it is empty, use one of the examples in the facilitator notes.
- `handouts/prompt-template.md` — the five-part skeleton: goal, context, constraints, examples, definition of done.
- `briefs/brief-1.md` — worked example: add sorting to `GET /tasks`.
- A clean `main`: `git status --porcelain` empty, `npm test` green.
- Claude Code open in the repo.

## Steps

1. **Pick one prompt** (1 min). Choose a prompt where the agent built something you did not ask for. Paste it into `prompt-v2.md` unchanged.
2. **Diagnose the gap** (1 min). Mark which of the five parts is missing: goal, context, constraints, examples, definition of done.
3. **Rewrite** (2 min). Fill all five parts. Add the *why* — one sentence of business context. End with "Show me the plan before editing. One change per turn."
4. **Run it** (1 min). On clean `main`, send the prompt. Read the plan before any edit. If the plan ignores a constraint, correct it once, then let the agent proceed.
5. **Measure** (1 min). Record `git diff --stat`, then `npm test` and `npm run typecheck`. Mark first-try success: did the first plan match the intent?
6. **Reset.** `git restore .` and remove any new files shown by `git status`, so the next pair starts clean.

## Output artifact

`prompt-v2.md` containing the original prompt, the rewritten prompt, the `git diff --stat` line, and one closing line: "First try matched / did not match because …".

## Success signal

A reviewer can execute your v2 without asking you a question; the agent needs at most one clarification; the diff stays inside the requested area and the gates pass.

## Hint

If you cannot write the definition of done without running the code, you are still missing a constraint.

## Stretch

Run the original bad prompt and your v2 against the same starting commit, with `git restore .` between them. Write a two-line comparison: files touched, and which of the five parts explains the difference.

## Debrief questions

1. Which part did the most work — constraints, examples, or the definition of done?
2. When the agent's plan ignored a constraint, was it missing or just buried?
3. What would you move into `AGENTS.md` so this prompt could be shorter next time?

## Facilitator notes

**Solution sketch.** For `brief-1`, a workable v2 says: goal — add sorting to `GET /tasks`; context — Node ≥22, TypeScript strict, vitest, in-memory store, read `AGENTS.md`; constraints — support `?sort=priority|dueDate`, high priority first, keep the default order when the parameter is absent, unknown sort returns a 400 in the usual error shape, sorting composes with the `projectId` and `status` filters, no new dependencies, one change per turn; examples — `?sort=priority` returns high, normal, low, and `?sort=dueDate` returns earliest first with undated tasks last, equal values stable; definition of done — `npm test` green with tests for both sorts, the tie case and filter composition, `npm run typecheck` clean, `npm run check:rules` green. The plan should name `src/routes/tasks.ts` and `tests/tasks.test.ts` before any edit.

**What bad looks like.** A longer version of the same wish — "add sorting, make it clean and robust, add tests" — with no `?sort=` values, no ordering rule, no default behavior, no done criteria. It yields a confident diff that answers a different question, which is exactly the failure mode this concept targets.

**Watch for.** Pairs pasting a real client prompt or a prompt with secrets; ask them to replace identifiers. Pairs who skip the plan and go straight to edits: stop them at step 4; the measurement is the point.

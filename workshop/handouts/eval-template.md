# Eval template

An eval is a small set of cases with expected properties, run before and after you change a prompt,
model, skill or agent workflow. It is the difference between "this feels better" and "this is better".

## The case table

Copy this into a file next to the workflow (`evals/<workflow>.md` or a test file).

| # | Input | Expected property | Must not | Checked by |
|---|---|---|---|---|
| 1 | A task due today | not overdue | archive it | test / reviewer |
| 2 | A task due yesterday | overdue | — | test |
| 3 | A task with no due date | never overdue | crash | test |
| 4 | Due date in a non-UTC timezone | same answer as local calendar | off-by-one | test with `TZ=` |
| 5 | Empty input | 400 with the standard error shape | 500 / silent success | test |

Properties, not exact strings: "rejects unknown sort values", "does not touch files outside
`src/routes/`", "returns the same result across timezones". Exact-output evals are brittle; use them
only for parsers and serializers.

## What to eval

| Layer | Example | Run when |
|---|---|---|
| Unit | the parser the agent wrote | every change |
| Behavioral | "agent fixes this bug and adds a failing-first test" | prompt/model/skill change |
| Rubric | "review comment catches the scope creep" | workflow change |
| Golden set | 10 real tickets with known-good diffs | monthly, or before a rollout |

## Running them

1. Keep the cases in the repo, not in a chat. Version them with the code.
2. Record a baseline (pass/fail per case + model + date).
3. Change one thing.
4. Re-run; report the delta, not the score.
5. If a case fails, decide: fix the workflow, or the eval is wrong. Never silently loosen the eval.

## The five-case minimum

For any recurring agent task, write five cases before you tune the prompt:

1. the happy path,
2. the edge case that bit you last time,
3. the input that should be rejected,
4. the case with ambiguous context,
5. the regression you never want to see again.

Five cases beat a benchmark. They take twenty minutes and they are yours.

## Anti-patterns

- Evals with no baseline: you cannot tell whether the change helped.
- Evals that test the model instead of your workflow.
- A rubric so vague that the judge agrees with everything.
- Evals that live in someone's notebook and die with their laptop.

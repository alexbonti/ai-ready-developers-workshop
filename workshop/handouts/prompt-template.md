# Prompt template

Use this for anything bigger than a one-line edit. It fits on a sticky note; the discipline is in
filling every line honestly.

```
GOAL
  What should be true when this is done, and why it matters.

CONTEXT
  Repo/paths, current behavior, the user-visible problem, relevant terms.

CONSTRAINTS
  What must not change. Patterns to follow. Commands to run. Style.

EXAMPLES
  One input/output pair, or one existing file to imitate.

DONE
  Tests/typecheck/lint that must pass, expected diff size, how I will verify.

PLAN FIRST
  Give me a plan and the files you will touch. Do not write code yet.
```

After the plan: approve it, then ask for **one logical change per turn** ("implement step 1 only"),
and re-run the verification yourself.

## Bad → good

**Bad**

> add sorting to the tasks endpoint

**Good**

> In `src/routes/tasks.ts`, `GET /tasks` currently returns tasks in insertion order. Add an optional
> `sort` query parameter with two values: `priority` (high, then normal, then low) and `dueDate`
> (earliest first, tasks without a due date last).
>
> Constraints: keep the existing filters (`projectId`, `status`) working; no new dependencies; follow
> the error shape in `src/http/respond.ts`; reject unknown sort values with 400.
>
> Definition of done: existing tests pass, new tests cover both sort values and the unknown-value
> error, `npm run check` is green, diff under 120 lines.
>
> Plan first: list the files and the test cases. Do not write code yet.

## Prompt smells

- "make it better", "fix the bug", "refactor this" with no observable definition of done.
- No file paths, no current behavior — the agent has to guess the repo.
- Three unrelated changes in one prompt; you cannot review or revert them separately.
- Pasting 2,000 lines "for context" instead of pointing at the files.
- Asking for code before asking for a plan.
- Accepting the first answer because it compiled.

## The iteration protocol

1. **Plan** — ask for files and steps; reject the plan if it touches more than you expect.
2. **Slice** — implement one step; check the diff size.
3. **Verify** — run the command yourself; do not trust the summary.
4. **Record** — if a correction will recur, put it in `AGENTS.md` or a rule, not in your next prompt.

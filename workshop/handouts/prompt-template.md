# Prompt template

A fill-in template for writing a prompt that an agent can follow without guessing. Use it for any
task bigger than a one-line edit. In Session 1, lab 1.1, you use it to rewrite a vague prompt: copy
the block below, fill in every part, and paste the result into the agent.

## The template

A complete prompt has five parts: **goal, context, constraints, examples, definition of done**. The
last part, PLAN FIRST, asks the agent to show you its plan before it changes anything.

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

What each part means:

- **Goal** — the result you want, and why.
- **Context** — where in the repo to look and what the code does today.
- **Constraints** — the limits: what must stay the same, and how the work must be done.
- **Examples** — one sample input and output, or a file the agent should copy the style of.
- **Done** (the **definition of done**) — the checks that prove the task is finished. For example:
  which commands must pass, and roughly how many lines should change.

The template is short. The hard part is filling in every line honestly.

After the agent shows its plan, approve it. Then ask for **one change per turn** (for example
"implement step 1 only"). Run the checks yourself after each step.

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

## Signs a prompt will go wrong

- It says "make it better", "fix the bug" or "refactor this", but not how you will know it is done.
- It has no file paths and does not say what the code does now. The agent has to guess.
- It asks for three unrelated changes at once. You can't review or undo them one at a time.
- It pastes 2,000 lines "for context" instead of naming the files to read.
- It asks for code before asking for a plan.
- You accept the first answer just because it compiled.

## Step by step

1. **Plan** — ask for the files and the steps. Reject the plan if it touches more files than you
   expect.
2. **One step** — let the agent do one step. Check how big the change is (`git diff --stat`).
3. **Check** — run the commands yourself. Don't trust the agent's summary.
4. **Write it down** — if you will need to make the same correction again, put it in `AGENTS.md` or
   in a rule, not in your next prompt.

# Prompt template

Use this for any task bigger than a one-line edit. A good prompt answers five questions, so Claude
doesn't have to guess.

## Copy and fill in

```text
GOAL:    What do I want, and why?
WHERE:   Which files should it look at?
RULES:   What must or mustn't happen?
EXAMPLE: What does good output look like?
DONE:    How do I check it's finished?

Show me your plan before you change anything.
```

## Example

**Lazy:** `Add search to the tasks endpoint.`

**Good:**

```text
GOAL:    Let users find tasks by name, because task lists are getting long.
WHERE:   GET /tasks in src/routes/tasks.ts. Tests go in tests/tasks.test.ts.
RULES:   Add a q parameter. Search the title only. Skip archived tasks.
         An empty q returns 400 in the usual error shape. No new packages.
         Don't touch README.md.
EXAMPLE: GET /tasks?q=report returns tasks with "report" in the title, any case.
DONE:    npm run check passes, with one test per rule.

Show me your plan before you change anything.
```

## Signs a prompt will go wrong

- It says "make it better" or "fix it", but not how you'll know it's done.
- It names no files, so Claude has to guess where to look.
- It asks for three unrelated things at once.
- It asks for code before asking for a plan.

## After you send it

1. Read the plan. Say no if it touches more files than you expected.
2. Let Claude do one step at a time.
3. Run the checks yourself. Don't just trust Claude's summary.
4. If you'd have to give the same correction again, put it in `AGENTS.md` or a skill, not in your
   next prompt.

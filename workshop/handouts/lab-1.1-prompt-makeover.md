# Lab 1.1 · Prompt makeover

**8 min · pairs · swap who types at 4:00**

## What and why

When you give Claude a lazy prompt, it still writes code that works. But it quietly makes lots of
choices for you. In this lab you find those choices, then write a prompt that makes them yourself.

## Steps

1. **Run a lazy prompt.** Start `claude` and type:

   ```text
   Add search to the tasks endpoint.
   ```

   Let it finish. Copy the prompt into `../notes/prompt.md`.

2. **Ask what it chose for you.** In the same session, type:

   ```text
   List every decision you made that my request did not specify. One line each.
   ```

   You'll get 15 to 20 lines, like *"Only the task title is searched"* or *"Archived tasks show up in
   results"*. Copy them into your notes.

3. **Mark each line.**
   - ✓ = you agree
   - ✗ = you'd have done it differently
   - ? = you didn't know that was a choice

   Write the count, for example: `Lazy prompt: 17 choices, 4 ✗, 3 ?`

4. **Write a better prompt.** Use the five questions below. Turn every ✗ and ? into a sentence.

5. **Undo, then try the better prompt** in a **new** `claude` session:

   ```bash
   git restore . && git clean -fd
   ```

   Ask the same question from step 2, mark the new list, and write the new count.

6. **Undo again** so the next lab starts clean.

## The five questions a good prompt answers

| Question | Example for search |
|---|---|
| **Goal:** what do I want, and why? | Let users find tasks by name, because lists are getting long. |
| **Where:** which files should it look at? | `GET /tasks` in `src/routes/tasks.ts`, tests in `tests/tasks.test.ts`. |
| **Rules:** what must or mustn't happen? | Search title only. Skip archived tasks. Empty search returns 400. No new packages. |
| **Example:** what does good output look like? | `GET /tasks?q=report` returns tasks with "report" in the title. |
| **Done:** how do I check it's finished? | `npm run check` passes, with a test for each rule. |

End with: *"Show me your plan before you change anything."*

## Done when

- [ ] Your better prompt has no ✗ left. A few new ✓ are fine.
- [ ] Your notes have both prompts and both counts.
- [ ] You can say which choice surprised you most.

## Stuck?

- Too many ✗ to fix? Pick the three that matter most and write only those.
- Short list from Claude? Ask: *"What did you decide about empty search, archived tasks, and files
  you changed outside the route?"*
- Finished early? Undo, open a new session, try *"Add sorting to the tasks endpoint."* and ask the
  same question. Where did its answers come from?

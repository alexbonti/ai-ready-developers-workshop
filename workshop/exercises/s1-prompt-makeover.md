# S1 · Prompt makeover

**Time:** 6 min · **Who:** pairs, driver and navigator, swap at 3:00 · **You'll hand in:** `../notes/prompt-v2.md` with two decision counts in it

The driver types. The navigator reads, checks, and says what comes next. `../notes/` is a folder
next to the repo, not inside it, so the resets below never delete the notes.

## Goal

See what a vague prompt really costs with a strong agent. The code usually works. The cost is the
product decisions the agent makes for you without telling you. You run a vague prompt, ask the agent
to list those decisions, and rewrite the prompt until it makes none you'd reject.

## What you need

- A vague prompt. Default: **"Add search to the tasks endpoint."** Nothing in the repo describes
  search, so the agent has to decide everything itself. A prompt from the pre-work "failed prompts"
  board works too.
- `handouts/prompt-template.md`. It lists the five parts of a complete prompt: goal, context,
  constraints, examples, definition of done.
- A clean `main` branch: `git status --porcelain` prints nothing.
- Claude Code open in the repo.

## Steps

1. **Run the vague prompt as it is** (1:30). Paste it into `../notes/prompt-v2.md`, then into
   `claude`. Let the agent finish. It usually takes under a minute.
2. **Ask for its decisions** (1:00). In the same conversation, send:

   ```text
   List every decision you made in that change that my request did not specify. One line each.
   ```

   Copy the list into your notes. Expect 15 to 20 lines.
3. **Mark each decision** (1:00). Put one mark next to each line:
   - **✓** — you'd have chosen the same.
   - **✗** — you'd have chosen differently.
   - **?** — you didn't know it was a decision.

   Write the totals, for example `v1: 17 decisions, 4 ✗, 3 ?`.
4. **Rewrite the prompt** (1:30). Use the five parts. Turn every ✗ and ? into a sentence in the
   constraints or examples. Add one sentence on *why* the change matters. Then reset and run it:

   ```bash
   git restore . && git clean -fd
   ```

   Paste the new prompt into a **new** `claude` session, so the first run doesn't influence it.
5. **Ask again and count** (0:30). Send the same decision question. Mark the new list and write
   `v2: __ decisions, __ ✗, __ ?`.
6. **Reset**, so the next lab starts clean:

   ```bash
   git restore . && git clean -fd
   ```

## What you'll have at the end

`../notes/prompt-v2.md`, containing:

- the vague prompt and its marked decision list, with the v1 totals,
- the rewritten prompt and its marked list, with the v2 totals,
- one closing line: *"The decision that surprised us most was … "*.

## How you know it worked

- v2 has no ✗ left. A few new ✓ decisions are fine: the agent will always fill in small details.
- Someone else could run your v2 and get the same behavior without asking you anything.

## If people get stuck

- Pick the three ✗ decisions that matter most and write only those into v2. Three is enough to see the
  count move.
- If the agent's list is short, ask: *"What did you decide about empty input, archived tasks, and
  files outside the route?"*

## If they finish early

Run **"Add sorting to the tasks endpoint."** in a fresh session after a reset, then ask the same
decision question. Look at where the answers came from. Write one line on what that tells you about
the repo.

## Questions for the debrief

1. How many decisions did v1 make that your prompt never mentioned? How many did you disagree with?
2. Which ✗ would a reviewer have caught by reading the diff, and which would have shipped?
3. Where did the agent get its answers when your prompt was silent?
4. Which of your v2 sentences belong in the repo, so the next vague prompt gets them for free?

## Facilitator notes

**Why the lab is built this way.** We measured it on 2026-12-08 with Claude Code 2.1.337: eight vague
runs and two spec runs on `taskflow`.

- **The code worked every time.** Every run that wrote code kept all checks green and added tests.
  (The two "add filters" runs stopped at a design instead.) A lab that expects
  "the vague prompt builds the wrong thing" falls flat with a current model, so this lab measures
  decisions instead of bugs.
- **The vague runs made 15 to 20 unstated decisions each.** Two runs of "Add search to the tasks
  endpoint." made almost the same choices. The point is not that the agent is random. The point is
  that it decided for you.
- **The agent reads the repo for answers.** "Add sorting to the tasks endpoint." passed all eight
  hidden acceptance checks for `briefs/brief-1.md`. The agent found the brief on its own and said so.
  With the brief deleted, it recovered the file from git history. That is the bridge to Concept 2:
  the repo is the spec too.
- **Scope.** Five of the six vague runs that wrote code also edited `README.md`, which nobody asked for. The spec runs
  touched only the files the prompt implied.

**Decisions to expect for "Add search to the tasks endpoint."** These came up in both measured runs.
The first five are the ones pairs most often mark ✗ or ?:

- Archived tasks are included in the results.
- A blank `q` is ignored and returns the whole list, instead of a 400 or an empty list.
- Only `title` is searched, not project names or other fields.
- There is no pagination or result limit.
- A public type (`TaskFilter`) gained a field without the ADR that `AGENTS.md` asks for (one run
  pointed this out itself).
- The parameter is `q`, on `GET /tasks`, not a new endpoint.
- Matching is a case-insensitive substring match, with no accent handling.
- `q` combines with `projectId` and `status` using AND.
- Results keep the existing order, with no relevance ranking.

**A good v2** names the parameter, the fields searched, what happens with blank input, whether archived
tasks count, the error for bad input, the files to touch and not touch, and a definition of done
(`npm run check` passes, with tests for each rule). The v2 decision list then shows only small ✓ items.

**What bad looks like.**

- A longer version of the same wish ("add search, make it robust and well tested") that resolves none
  of the ✗ lines. The v2 count barely moves.
- Accepting the list without reading it, so every line gets a ✓.
- Running v2 in the same conversation as v1, so it copies its own first answer.

**Example vague prompts** for the board, and what each one shows:

- "Add search to the tasks endpoint." Nothing in the repo describes it, so every decision is the agent's.
- "Add sorting to the tasks endpoint." The agent finds `briefs/brief-1.md` and follows it.
- "add filters feature for me." The agent finds `briefs/brief-2.md`, often stops at a design instead of
  writing code, and makes a dozen product decisions in that design. Save it for Session 2's grill.

**What to watch for.**

- **The agent mentions problems it noticed in the repo:** the README claims SQLite, `AGENTS.md`
  names scripts that don't exist, and sometimes the `isOverdue` date logic. Say "good catch, write it
  down", and move on. Do not confirm or discuss the date logic: Session 2's kill-a-mutant lab works next to it.
- Pairs pasting a real client prompt, or a prompt with secrets in it. Ask them to replace the names
  and identifiers.
- Pairs who skip step 3. Marking the list is the lab.

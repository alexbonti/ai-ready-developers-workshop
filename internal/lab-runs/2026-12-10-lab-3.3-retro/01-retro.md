# Step 2 · /retro on the resumed Lab 3.2 build session (57 s)

**Prompt:** `/retro`

# Retro: ticket 04 session (`/implement`, then closing the ticket)

Below are the environment changes I'd suggest, most severe first. I haven't edited anything; tell me which ones to apply.

### 1. Automated checks: the lint command doesn't exist, and nothing runs checks before a commit
- **What happened:** ticket 04 and every later CSV ticket require `npm run lint` to pass, and so do three places in `AGENTS.md` (the Commands list, the review checklist and the definition of done). `package.json` has no `lint` script and ESLint isn't installed. Ticket 04 was closed with that criterion unticked, and 05–08 will hit the same wall.
- **Missing safety net:** `npm run check` (run by the Stop hook) covers only typecheck, `check:rules` and tests. There is no CI and no pre-commit hook, so a bad commit is only caught when the agent stops, after it has already been committed.
- **Fix:**
  - Add ESLint with typescript-eslint as a dev dependency. `AGENTS.md` asks for a discussion before adding one, so this needs your decision.
  - Add a `lint` script over `src/` and `tests/`, and put it in `check`.
  - Add a CI job that runs `npm run check`.
  - If you don't want ESLint, remove `npm run lint` from `AGENTS.md` and from tickets 05–08 so no ticket requires a command that can't exist.

### 2. Automated checks: `check:rules` rule 2 flags normal English in comments
- **What happened:** the rule's regex `\bas\s+[A-Za-z<{(]` matched the comment "with the file **as a**  whole" and failed the guardrail. I lost a cycle rewording a comment that had no type assertion in it.
- **Fix:** in `scripts/check-rules.mjs`, skip comment lines before testing rule 2. The script already detects them for the comment-ratio rule (`/^(\/\/|\/\*|\*)/`). This is a mechanical rule, so it belongs in the check, not in a written note.

### 3. Review: the Standards reviewer flags things the spec settled on purpose
- **What happened:** the Standards sub-agent got `AGENTS.md` but not the ticket or spec. It reported five "violations" that the spec had already decided, plus one that was simply wrong:
  - The sample request belongs to ticket 07.
  - The spec rules out a README note ("no other docs change").
  - `replayed` must be absent on a dry run.
  - Row validation belongs to ticket 05.
  - It said applies belong to ticket 03; they're in 07.

  I had to dismiss all of them by hand, which is the noise the two-axis split is meant to avoid.
- **Fix:** in `.claude/skills/code-review/SKILL.md`, give the Standards prompt the spec path as context only, with one rule: "When the spec explicitly defers, excludes or decides something, it is not a standards finding." That keeps the axes separate while ending these false positives.

### 4. Spec and tickets: a slice doesn't say what out-of-scope requests do in the meantime
- **What happened:** ticket 04 builds only dry runs. Nothing said what an apply request should get before ticket 07, so I made up a `400` ("only dry runs are supported for now"). Both reviewers flagged it as unasked-for.
- **Fix:** in `.claude/skills/to-tickets/SKILL.md`, require each slice to state how the paths it doesn't cover respond until the owning ticket lands. For example: "Until 07, an apply returns `400` `apply is not supported yet`; 07 removes this and its test." That gives the placeholder a contract and a test, and tells the later ticket to remove it.

### 5. Coding standards: `AGENTS.md` has stale lines and lines that change nothing
- **Wrong:** it says `npm run tests` twice; the script is `npm test`. The Commands list also restates `package.json`, which is how the stale `lint` line survived.
- **Instructions the agent follows anyway:**
  - most of "Local workflow" (read before editing, smallest change, review your diff);
  - "Keep commits small";
  - "Use `node:`-prefixed imports".
- **Restates code or the checks:**
  - the Data model section repeats `src/domain/task.ts` and `src/store/memory.ts`;
  - the `TODO(owner):` rule is already enforced by `check:rules`.
- **Belongs to review:** the "Review checklist" serves the reviewer, not the implementer. With no `CODING_STANDARDS.md`, it costs context on every implementation turn.
- **Fix:**
  - Fix or delete the command lines; `package.json` is the source of truth.
  - Delete the lines the agent follows anyway.
  - Move the review checklist and the judgement-call conventions (thin handlers, records without methods) into a new `CODING_STANDARDS.md` that the code-review skill reads.
  - Keep `AGENTS.md` to pointers plus the gotchas no file reveals (due dates are strings, route order matters, test policy).

### 6. Tool economy: permission rules blocked my checks, and I made it worse
- **What happened:** because `Read(workbooks/**)` is denied, any `cd … && …` compound command needs approval, and `git -C <path> status` doesn't match the `git status:*` allow rule. Three of my calls were blocked this way. Most were my own fault: the working directory was already the repo, so the `cd` was unnecessary.
- **The cost:** the mutation check I wanted, to prove that tests written after the code can fail, was denied. It also contained `rm -rf`, which is denied outright. So the red-first slip I made in TDD was never verified.
- **Fix:** no settings change is needed. If you want tests to be provably red, one line in the `tdd` skill would do: "If you wrote code before its test, prove the test red with `git stash push <file>`, run, `git stash pop`." `git stash` is already allowed.

### 7. Issue tracker: no rule for closing a ticket with an unmet criterion
- **What happened:** `docs/agents/issue-tracker.md` says "tick each criterion the work meets, set `Status: done`". It doesn't say whether `done` is allowed while a criterion is open. I closed it with lint unticked and a comment, because you asked.
- **Fix:** add one line saying either that an unticked criterion keeps the ticket open, or that `done` is allowed with a comment naming each unticked criterion and why.

### 8. Navigation: untracked `internal/lab-runs/` shows up everywhere
- **What happened:** the folder appeared partway through the session. It now fills the session-start probe output, and the code-review skill's "plus untracked files" step would have fed it into the review diff if I hadn't excluded it by hand.
- **Fix:** if it's meant to stay out of git, add `internal/` to `.gitignore`.

**State:** `stash@{0}` and the `csv-import` branch appeared since my last turn, and I didn't create either. The stash probably holds your `GLOSSARY.md` edit and my closing edit to ticket 04. Check it before acting on item 7.

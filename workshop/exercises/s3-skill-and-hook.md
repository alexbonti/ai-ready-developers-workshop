# S3 · Skill and hook

**Time:** 6 min (hard stop at 0:43) · **Who:** pairs. One writes the skill, one writes the hook, then
you swap and review each other's. · **You'll hand in:** a commit on the `skill-and-hook` branch with
`.claude/skills/<name>/SKILL.md`, a committed guardrail (`.githooks/pre-commit`, and optionally a
Claude Code hook), and two proof lines in `../notes/pr-body.md`: the skill fired, the hook blocked.

## Goal

Pick one thing your team does again and again, and stop explaining it every time.

- Save it as a **skill**: a prompt stored in the repo, with a trigger line that tells the agent when
  to use it. Because it is a file in git, it has versions like any code.
- Enforce the mechanical part with a **hook**: a script that runs at a fixed moment (here, before a
  commit) and blocks the action when a check fails. Neither you nor the agent can skip it.

Then prove both work, and review them with the review checklist like any other code.

## What you need

- The repo: `starter-repo/` (`taskflow`). Run every command from its root.
- `.claude/settings.json`: the example list of allowed commands already in the repo. Add a `hooks`
  key only if you take the Claude Code route in step 3.
- `scripts/check-rules.mjs`: the repo's existing guardrail (a check a machine runs every time, with
  the same result for the same code). Your hook calls it; don't rewrite it.
- `handouts/review-checklist.md` for the review, `handouts/concept-cards.md` (card 3.3),
  `handouts/skill-template.md`.
- A task you have prompted at least twice, or the skill attendees wrote in Lab 1.2 (`handouts/lab-1.2-first-skill.md`)
  (harden it). Options:
  - verify the repo,
  - write a saved-filters spec,
  - red-team a patch (`fixtures/review-me.patch`),
  - write the `AGENTS.md` change for a PR.

## Steps

1. **Name it in three words and write the trigger (30 s).** The `description:` line is the trigger.
   It says what the task is *and* when to use it. With no trigger, the agent never uses the skill.

2. **Write the skill (2 min).** Create `.claude/skills/<name>/SKILL.md`, 40 lines or fewer. It starts
   with **frontmatter**: a short block between `---` lines at the top of the file that holds `name`
   and `description`. After that come numbered steps, and the exact output the skill must end with.
   Standard frontmatter (`example — verify against your installed version`):

   ```md
   ---
   name: taskflow-verify
   description: Run the three repo gates before a commit or PR and report pass/fail. Use when asked to verify, before commit, or before opening a PR.
   ---
   ```

   Body, in order:
   1. `npm run typecheck`
   2. `npm run check:rules`
   3. `npm test`
   4. Stop at the first failure and report the file and line.
   5. Print `verify: PASS` or `verify: FAIL <gate>`.

   If your version ignores skill frontmatter, the same steps work pasted as a normal prompt. Keep the
   file in the commit either way.

3. **Write the hook (2 min).** Start with the portable version. It always works, with any tool.

   ```bash
   mkdir -p .githooks
   printf '#!/bin/sh\nnode scripts/check-rules.mjs || exit 1\n' > .githooks/pre-commit
   ```

   ```bash
   chmod +x .githooks/pre-commit
   ```

   ```bash
   git config core.hooksPath .githooks
   ```

   Commit `.githooks/pre-commit`. The same short pattern can block a dangerous command: check the
   command line and `exit 1` before it runs (for example `git push --force`).

   **Claude Code version (optional).** Add this to `.claude/settings.json` (verified on 2.1.251;
   check again on another build):

   ```json
   { "hooks": { "PreToolUse": [ { "matcher": "Bash",
     "hooks": [ { "type": "command", "command": "node .claude/hooks/guard-commit.mjs" } ] } ] } }
   ```

   `guard-commit.mjs` reads the tool call as JSON on stdin. It exits 2 to block when:
   - the command is a `git commit` and `node scripts/check-rules.mjs` fails, or
   - the command is a `git push --force`.

   Instead of exiting 2, a handler can also return
   `hookSpecificOutput.permissionDecision: "deny"`. If the format differs in your version, keep the
   git hook and say so in the PR body.

4. **Prove both work (1 min).**
   - *Skill:* ask the agent for the task and watch it follow the skill's steps.
   - *Hook:* try to commit a line that breaks a rule:

     ```bash
     echo "// TODO later" >> src/domain/task.ts
     git add -A
     git commit -m wip
     ```

     The commit is refused with a readable message:
     `FAIL rule-4 every TODO has an owner (1 compliant, 1 bare)`. Undo it:

     ```bash
     git reset && git restore src/domain/task.ts
     ```

5. **Commit and review (30 s).** Commit on a `skill-and-hook` branch. Write both proof lines in
   `../notes/pr-body.md`. Nobody pushes during the labs, so there is no real PR; the commit plus this file
   stand in for one. Then review it yourself with `handouts/review-checklist.md`. A skill is code:
   check the trigger, the steps, and the output it promises.

## What you'll have at the end

A commit containing:

- the skill file,
- the hook, plus either the `core.hooksPath` setup instructions or the `.claude/settings.json`
  change.

And a PR body in `../notes/pr-body.md` with three lines:

- `skill fired: <how you saw it>`
- `hook blocked: <exit code + message>`
- `restore: <command>`

## How you know it worked

- The skill is 40 lines or fewer, has a trigger sentence, and says exactly what it prints at the end.
- The hook refuses a real bad commit with exit 1 and a message a person can understand.
- A teammate can repeat both proofs from the PR body alone.

## If people get stuck

A skill says: "when X happens, do exactly these steps and produce exactly this." If the task needs
judgment, it is documentation. If it must never be skipped, it is a hook. Don't put the same
instruction in both. The skill can call the hook's command, but the enforcement lives in the hook.

## If they finish early

Add one **MCP server**, read-only. An MCP server is a small program that gives the agent access to a
tool or data source you already have. Standard shape (`example — verify against your installed
version`; where the file lives differs between versions, project or user scope):

```json
{ "mcpServers": { "docs": { "type": "stdio", "command": "node", "args": ["<path/to/your-server.mjs>"] } } }
```

Portable fallback: offer the same data as an npm script or a command-line tool, and let the agent run
it with Bash. Same result, and no risk of a wrong config format. Give read access first. Give write
access only after you have seen it fail safely once.

## Questions for the debrief

1. What did you choose to *enforce* rather than write down, and why that one?
2. Who reviews skills on your team, and when do they get deleted?
3. Did writing the skill reveal a step you always do by hand but never wrote down?

## Facilitator notes

**Solution sketch: skill.** `name: taskflow-verify`. The steps are the three npm gates in order, a
rule to stop at the first failure, and a one-line output. A healthy skill is about 20 lines.

**Solution sketch: hook.** Portable: the 3-line `.githooks/pre-commit` above. Claude Code version:
`PreToolUse` + a `Bash` matcher + a guard script that exits 2 on a blocked `git commit`. If it does
not fire, the git hook is the submission.

**What bad looks like.**

- A 200-line skill that repeats `AGENTS.md`.
- A skill with no `description` trigger, so it never fires.
- A hook that runs the full test suite on every keystroke.
- "We documented it in Notion."
- A new internal framework with its own config file and no owner.
- Permissions left wide open, so the hook never gets a chance to matter.

**Clean up** (to switch the hook off afterwards):

```bash
git config --unset core.hooksPath
```

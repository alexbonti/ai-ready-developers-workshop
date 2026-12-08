# S3 · Skill and hook

**Timebox:** 6 min (hard stop at 0:43) · **Grouping:** pairs — one writes the skill, one writes the hook, then swap review · **Output artifact:** a PR with `.claude/skills/<name>/SKILL.md`, a committed guardrail (`.githooks/pre-commit`, optionally a Claude Code hook), and two proof lines in the PR body: the skill fired, the hook blocked.

## Goal

Take one thing your team does repeatedly and stop re-explaining it: package it as a skill (versioned prompt with a trigger) and enforce the mechanical part with a hook (a gate the tool cannot skip). Then prove both and put them through the review checklist like any other code.

## Inputs

- Repo: `starter-repo/` (`taskflow`), every command from its root. `.claude/settings.json` — the permissions allowlist example already in the repo; add a `hooks` key only if you take the Claude-native route.
- `scripts/check-rules.mjs` — the deterministic guardrail that already exists; your hook calls it rather than reinventing it.
- `handouts/review-checklist.md` for the PR review, `handouts/concept-cards.md` (card 3.3), `handouts/skill-template.md`.
- Pick a task you have prompted at least twice, or harden the skill you wrote in `exercises/s1-first-skill.md`: verify the repo, write a saved-filters spec, red-team a patch (`fixtures/review-me.patch`), or write the `AGENTS.md` delta for a PR.

## Steps

1. **Name it in three words and write the trigger (30 s).** The `description:` line is the trigger — what the task is *and* when to use it. No trigger, no skill.
2. **Write the skill (2 min).** Create `.claude/skills/<name>/SKILL.md`, ≤ 40 lines: frontmatter `name` + `description`, then numbered steps and an output contract. Canonical frontmatter `example — verify against your installed version`:
   ```md
   ---
   name: taskflow-verify
   description: Run the three repo gates before a commit or PR and report pass/fail. Use when asked to verify, before commit, or before opening a PR.
   ---
   ```
   Body: `1. npm run typecheck` → `2. npm run check:rules` → `3. npm test` → stop on first failure with file:line → print `verify: PASS` or `verify: FAIL <gate>`. If your version ignores skill frontmatter, the same steps work pasted as a plain prompt — keep the file in the PR either way.
3. **Write the hook (2 min).** Portable fallback first — it always works: commit `.githooks/pre-commit` (`node scripts/check-rules.mjs` or exit 1), `chmod +x .githooks/pre-commit`, `git config core.hooksPath .githooks`. The same 3-line pattern blocks a dangerous command: check the command line and `exit 1` before it runs (e.g. `git push --force`). Canonical Claude Code hook (add to `.claude/settings.json`; verified on 2.1.251, re-check on another build):
   ```json
   { "hooks": { "PreToolUse": [ { "matcher": "Bash",
     "hooks": [ { "type": "command", "command": "node .claude/hooks/guard-commit.mjs" } ] } ] } }
   ```
   `guard-commit.mjs` reads the tool JSON on stdin, exits 2 to block when the command is a `git commit` and `node scripts/check-rules.mjs` fails (or a `git push --force`); a handler can also return `hookSpecificOutput.permissionDecision: "deny"` instead of exiting 2. If the schema differs in your version, keep the git hook and say so in the PR.
4. **Prove both (1 min).** Ask the agent for the task and watch it use the skill steps; then append a bare `// TODO later` to `src/domain/task.ts`, `git add -A`, `git commit -m wip` → blocked with a readable message. Restore with `git reset && git restore src/domain/task.ts`.
5. **PR and review (30 s).** Branch, commit, open the PR with both proof lines, then run `handouts/review-checklist.md` on it yourself. A skill is code: check the trigger, the steps, and the output contract.

## Output artifact

A PR containing the skill file, the hook (and either `core.hooksPath` config instructions or the settings change), and a PR body with: `skill fired: <how you saw it>`, `hook blocked: <exit code + message>`, `restore: <command>`.

## Success signal

The skill is ≤ 40 lines with a trigger sentence and an output contract; the hook refuses a real bad commit with exit 1 and a message a human understands; a teammate can reproduce both proofs from the PR body alone.

## Hint

A skill is "when X, do exactly these steps and produce exactly this". If it needs judgment, it is documentation; if it must never be skipped, it is a hook. Do not put the same instruction in both — the skill can call the hook's command, but the enforcement lives in the hook.

## Stretch

Add one MCP server so the agent reaches a tool or data source you already have, read-only. Canonical shape (`example — verify against your installed version`; file location differs between versions — project or user scope):
```json
{ "mcpServers": { "docs": { "type": "stdio", "command": "node", "args": ["<path/to/your-server.mjs>"] } } }
```
Portable fallback: expose the same data as an npm script or CLI and let the agent call it with Bash — same outcome, no schema risk. Grant read access first; write access after you have seen it fail safely once.

## Debrief questions

1. What did you choose to *enforce* rather than document, and why that one?
2. Who reviews skills on your team, and when do they get deleted?
3. Did writing the skill expose a step you always do by hand and never wrote down?

## Facilitator notes

**Solution sketch — skill.** `name: taskflow-verify`; steps are the three npm gates in order with a stop rule and a one-line output contract. Healthy: ~20 lines. **Hook.** Portable: 3-line `.githooks/pre-commit` above. Claude-native: `PreToolUse` + Bash matcher + a guard script that exits 2 on a blocked `git commit`; if it does not fire, the git hook is the submission.
**What bad looks like.** A 200-line skill restating `AGENTS.md`; a skill with no `description` trigger (never fires); a hook that runs the full test suite on every keystroke; "we documented it in Notion"; a new internal framework with its own config file and no owner; permissions left wide open so the hook never gets a chance to matter.

# Lab 2.6 with Claude making the worktree: re-test (2026-12-11, Claude Code 2.1.341)

Fresh clone of the built public repo (`main` `3395f52`) at the end of Lab 2.5: skills on `main`;
on `module-2` the probe, the Lab 2.2 docs and the Lab 2.4 slice (from the `solutions` commits),
`.claude/agents/reviewer.md` untracked. Headless (`claude -p`, `--setting-sources project,local`).

| Run | Prompt | Tools allowed | Time | Result |
|---|---|---|---|---|
| 01 | Deck wording ("use the prove-it-works skill") | All | 130 s | Plain `git worktree add` from `module-2`, slice on top. Claude said the skill isn't callable (`disable-model-invocation: true`), read `SKILL.md` and followed it. Report in the worktree, `proof/` copied to the root. Only `proof/` new in the main folder |
| 02 | "follow .claude/skills/prove-it-works/SKILL.md in that folder" | Read, Glob, Grep + the repo's allow list only | 33 s | Refused: the `git worktree add … && cd … && git log` compound, `git -C … log`, `npm ci`. The worktree got made anyway; Claude then used `EnterWorktree` on it and stopped at `npm ci` |
| 03 | Same as 02 | All | 112 s | Same as 01, without the skill detour: plain git, slice on top, every edit in the worktree, report copied to the root |

The approval-prompt list in the Module 2 run sheet (Lab 2.6 answers, (d)) checks run 03's commands
against the repo's allow list. Headless runs can't show prompts, so it is an estimate. Rehearse once
interactively to count them.

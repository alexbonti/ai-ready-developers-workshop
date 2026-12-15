# Managers edition: Foundations recordings (F1–F4, F7a, F7b)

Recorded 2026-12-11 on Claude Code 2.1.345, Opus 5.5, Auto mode, in a local clone with only two
branches made from `taskflow` `main` (6cca2c6): `demo/foundations` (no skills, workbooks, briefs,
csv-import fixtures; 43-line accurate AGENTS.md) and `demo/bloated-agents` (+ the 114-line AGENTS.md).

- `settings.local.json`: the clone's git-excluded local settings: status line, recording hooks,
  every non-built-in skill off, both plugins off, prompt suggestions off.
- Launch: `claude --setting-sources project,local --strict-mcp-config --no-chrome --model claude-opus-5-5 --permission-mode auto`
  with `ENABLE_CLAUDEAI_MCP_SERVERS=false`. Only AGENTS.md loads; no MCP servers but the IDE's.
- `fnd.ps1` drives the CLI in Cursor's maximized terminal (captions, cuts, judge pauses, and an
  input-box check so Enter is never pressed on an empty prompt); `videos.ps1 -Video F1..F7b` runs one
  video; `make-fnd.py NAME [maskY]` edits it (caption bar, "Claude works… (N min)" cards, masks the
  cross-session part of /usage, holds the last frame 4 s).
- Gotcha: Enter on an empty input once ran `/auto-mode-setup`, which wrote to the user settings.
  Hence the input-box check and `promptSuggestionEnabled: false`.
- Gotcha: `/usage` is taller than the screen; scroll up to the Session block (6 notches when the
  session made calls, fewer when it made none).
- `make-cap.py` (2026-12-11, managers' cut): step, skip, result. Every segment is a held frame with
  one caption and a yellow box on the line that proves it; waits become "Claude works… (N s)".
  F4 uses `F4b` (fresh session, spec, then "Build it, with your recommendations.") for end-to-end
  numbers; F7a adds a plain `Get-Content` clip of the commands section. Same style for every future video.

## Agentic AI recordings (V1–V9, `agentic/`)

Recorded 2026-12-11 on Claude Code 2.1.345, Opus 5.5, Auto mode, in two private copies of the
template: `taskflow-agentic-rec` (every video) and `taskflow-agentic-without` (the comparison run, no
video). Never on `taskflow` itself. Both copies were deleted on 2026-12-15; to re-record, make a fresh
private copy of the template.

- `run.ps1 -Id V1 -RecName V1-decide [-NoLaunch]` records one session (ffmpeg gdigrab, primary
  monitor) and pauses at every turn end for a judge file; `ans.sh ID N '{json}'` answers it. Actions:
  send (prompt + caption), paste (lead-in + a file pasted from the clipboard), browser, term, usage,
  fresh, key, quit, done. `agt.ps1` holds the keyboard and hook-event helpers.
- Never send `!cmd` through the driver: bash mode fires no UserPromptSubmit, so the driver throws.
- Question menus (AskUserQuestion) show as "CLICK NEEDED" and are answered with Enter; permission
  prompts are never approved by the driver.
- Browser scrolls run from the Chrome extension (`window.__scrollTo([[y, holdMs], …])`), at 125% zoom.
  `tscroll.ps1` scrolls the terminal with the wheel. `txtsrv.py PORT DIR` serves `.md` as text.
- `sheet.sh VIDEO t1 t2 …` makes a contact sheet to pick cut points; `make-agentic.py [V1 …]` renders
  the managers' cut: held stills, hard-cut "Claude works… (N)" cards, live scroll clips sped to at
  most 9 s. Captions are the brief's, word for word. It masks Claude Code's orange weekly-limit
  warning and the extension's "Claude is working here" badge. `/usage` is recorded, never shown.
- V4 (guardrails) was recorded last: its ask/deny rules and Stop hook would have stalled later
  sessions at commit prompts only a person may approve.

## SDLC hands-on recordings (S1–S3, `agentic/`)

Recorded 2026-12-12 on Claude Code 2.1.346, Opus 5.5, Auto mode, with the same driver, each in a
fresh "Use this template" copy: `my-taskflow-s1` (S1, the facilitator run, renamed after recording),
`my-taskflow-full` (S3, every ticket) and `my-taskflow` (S2, made on camera by `gh repo create`).
All three, and the test copies `my-taskflow-prtest` and `my-taskflow-grilltest`, were deleted on 2026-12-15.
S2 logs in with a separate `GH_CONFIG_DIR`, so the machine's own gh login is untouched.

- `run.ps1` gained a `type` action (types a shell line slowly, then Enter) for S2's plain-terminal
  steps; `s3next.sh N '{json}'` answers judge file N and waits for the next turn end.
- Every commit stops at the `git commit` ask rule; a person approves it. Each `/implement` ends its
  turn while its two reviews still run, then commits the review fixes: up to two approvals a ticket.
- Keyboard actions bring Cursor to the front. Don't send keys while a person is working in the
  browser (S2's device-code step), or the recording cuts back to the terminal.
- `make-sdlc.py [S1 S2 S3]` renders the cut. S1 is built from the `.cuts` file: idle turns cut to a
  4 s hold, Claude turns over 60 s sped up 3x, step names as captions. S3 uses the brief's captions
  word for word, a still of the issues list (`shots/S3-issues.png`, taken after the run) and the
  clean dashboard screenshot. GitHub's "Authorize GitHub CLI" page shows the IP, city and
  organizations: never show it.

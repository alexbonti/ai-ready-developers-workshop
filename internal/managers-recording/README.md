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

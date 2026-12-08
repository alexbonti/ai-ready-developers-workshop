# Facilitator guide

Everything the run sheets assume but do not repeat: pre-work, room setup, roles, timing recovery,
failure playbook, assessment, and the tool-swap table. Read this once before the first cohort.

## 1. What you need before the first session

| Item | When | Owner |
|---|---|---|
| Claude Code installed, authenticated, and a test prompt run | 48h before S1 | attendee |
| `taskflow` cloned from github.com/giatinhuynh/taskflow, `npm ci`, `npm test` green | 48h before S1 | attendee |
| One page of context read (the AI-ready checklist) | 48h before S1 | attendee |
| One prompt that failed, posted to the shared board | 48h before S1 | attendee |
| Licenses / seat count confirmed | 1 week before | organizer |
| Pairs decided (senior + junior, two laptops per pair) | 1 week before | facilitator |
| Every demo run once, timed | 1 week before | facilitator |
| Handouts printed (see §8) | 2 days before | organizer |
| Pristine copy of `starter-repo/` on a USB stick and in the cloud | 2 days before | facilitator |
| Timer, clicker, spare laptop, power strips, backup hotspot | day of | organizer |

### Pre-work email (copy, edit, send)

> **Before session 1 (15 minutes, please do it the day before)**
>
> 1. Install Claude Code and sign in. Run `claude` in a terminal and ask it "what is this repo?" in an
>    empty folder — you just need to see it answer.
> 2. Get the practice repo and check it runs:
>    `git clone https://github.com/giatinhuynh/taskflow.git && cd taskflow && npm ci && npm test`.
>    It should finish green in under a minute. Make a `notes` folder next to it: `mkdir ../notes`.
> 3. Read `handouts/ai-ready-checklist.md` — we will use it at the end of the session.
> 4. Reply to the shared board with **one prompt that did not work for you** (paste it, redact
>    anything confidential). We will rewrite a few of them live.
>
> If any step fails, reply to this email before the session — do not debug it in the room.

**Gate:** if fewer than 80% completed pre-work, run the first 10 minutes as a setup clinic and cut
the C1 exercise to a demo. Do not let setup eat a concept.

**If you cloned the kit from git:** run
`internal/restore-starter-repo.sh` once. Git cannot store the nested starter repo, so its one-commit
history travels as `internal/starter-repo.bundle`; the script rebuilds `starter-repo/.git` and leaves
the tree clean. Do this before you rebuild the attendee repo.

## 2. Room setup

- Tables for pairs, not rows: attendees must be able to turn a screen to a neighbor.
- One shared screen visible from every seat; the facilitator's laptop mirrored, font size ≥ 18pt in
  the terminal.
- Decks: open `slides/index.html` on the presenting laptop and go fullscreen (`f`); keep
  `slides/export/*.pdf` on the same machine as the fallback if the browser misbehaves.
- Visible countdown timer (phone, projector, or a browser tab). Start it at 50:00 and never pause it.
- Power strips: agent sessions drain laptops faster than people expect.
- Wifi plus a phone hotspot as backup; a local-only fallback path is in §6.
- Printed handouts and sticky notes for parking-lot questions.
- A helper who roams during exercises and can unblock a laptop in under 60 seconds.

## 3. Roles

| Role | Owns |
|---|---|
| Lead facilitator | talks, demos, keeps the clock, calls the cut list |
| Helper | roams during exercises, unblocks setup, collects exit tickets, watches the timer and signals T-10 / T-5 / T-1 |
| Timekeeper (can be the helper) | signals only; does not join discussions |

With 10–12 people the lead can do all three. With 25, add a second helper.

## 4. Timing discipline

The sessions are designed at 50:00 with no slack. Protect them by moving work, not by rushing:

- Concepts are 14–15 minutes: 5 teach/demo, 6–8 exercise, 3 debrief. The debrief is where the
  concept lands — cut exercise scope before you cut the debrief.
- If you are **3 minutes behind**, drop the peer-review step of the last exercise.
- If you are **5 minutes behind**, skip the live demo and show the committed fixture output instead
  (every demo has one).
- If you are **8 minutes behind**, move the last concept's exercise to homework and say so explicitly.
- Never start a new concept after 0:36 in Session 1, 0:33 in Session 2, 0:33 in Session 3.

Each run sheet has its own **cut list**. Use it; do not improvise a shorter version of the same
concept.

## 5. Facilitation patterns

- **Open with a poll**, not a lecture: "who uses an agent daily / weekly / tried it once / never".
  It tells you which room you have and makes everyone type.
- **Pairs, not individuals.** One drives, one reviews. Swap mid-exercise if the exercise allows.
- **Show your diff.** Two or three pairs paste their result; the comparison teaches more than the
  "right answer".
- **Parking lot.** Anything off-topic or too deep goes on a sticky note; answer the top three at the
  end or by email. Do not let one question consume a concept.
- **Call the failure mode out loud.** Each concept has one; naming it is half the lesson.
- **Exit ticket before they leave the room.** One sentence: "one thing I will do differently on
  Monday". No ticket, no learning transfer.

## 6. Failure playbook

| Failure | Response |
|---|---|
| Attendee has no license/seat | Pair them with someone who does; they drive the review half. Never spend more than 2 minutes on licensing in the room. |
| Network or API outage | Switch to the committed outputs: patch fixtures, recorded demo clips (60–90s each), and the pre-generated diffs. Exercises degrade to "write the prompt / review this output". The repo works fully offline. |
| Agent produces something unexpected in a demo | Keep it. "This is the job" — show the recovery: smaller prompt, plan, fresh session. Do not re-run three times hoping for a clean take. |
| Demo environment is broken | Use the fixture from `starter-repo/fixtures/` and narrate what the agent would have done. The concept survives without the tool. |
| Attendee runs a destructive command | The repo is disposable; restore from the pristine copy. Use it as the hook for the permissions discussion. |
| Overrun | Cut list, helper signals, no new concept after the cutoff. |
| Mixed skill levels | Senior + junior pairs; every exercise has a hint (one line) and a stretch task. Give the hint before the answer. |
| Prompt-injection demo feels risky | Only use `fixtures/injected-note.md`. It is inert: no `.env`, `.invalid` never resolves, no real credentials. Never demonstrate against the company network or a real repo. |
| Cost anxiety | Default to a mid-tier model, keep contexts short, clear between concepts, warn that long sessions are billed repeatedly. Mention the org's spend policy. |
| Data/privacy question | The repo is synthetic. State the rule: no company code, no secrets, no production data in prompts. Point to the org policy, do not improvise it. |

## 7. Assessment

**Pre (start of Session 1, 2 minutes).** Rate yourself 1–5 on each item. 1 = I cannot do it, 3 = I
can do it with help, 5 = I can teach it.

1. Write a prompt that reliably yields a reviewable change
2. Turn a repeated prompt into a skill that loads on its own
3. Keep a session inside its context budget (fresh sessions, handoffs, subagents)
4. Check repo state with commands instead of notes
5. Turn an ambiguous request into a spec and tickets
6. Show that a test catches a deliberate bug (mutation)
7. Keep rules that matter in settings and hooks, and commits safe to undo
8. Plan work bigger than one session as a map of tickets
9. Run more than one agent, or an overnight run, without losing control

**Post (end of Session 3).** Same nine items. Target: mean **+1 point**; no item below 3.

**Exit ticket (every session).** One index card or form:
- "One thing I will do differently on Monday."
- "One thing still unclear."
- "Was the pace too slow / right / too fast?"

**Two-week follow-up (5 questions).**
1. Did you apply the session artifact to a real repo? (yes / partly / no)
2. Which habit stuck? (prompt template / skills / context budget / probe / spec + tickets /
   mutation testing / maps and handoffs / parallel worktrees / memory and vault)
3. What broke?
4. What would you cut or add?
5. Would you recommend the workshop to a teammate? (1–5)

Keep the raw responses; they are the input to the next cohort's cut list.

## 8. Print and materials list

- `handouts/concept-cards.md` — nine cards, one per concept (print 2-up, one set per pair)
- `handouts/ai-ready-checklist.md` — one per attendee
- `handouts/prompt-template.md`, `skill-template.md`, `spec-template.md`, `pr-template.md`,
  `review-checklist.md`, `map-template.md`, `handoff-template.md` — one per attendee
- Exit-ticket cards (3 per attendee)
- Sticky notes, markers, name tents
- A one-page room agenda per session (the timing table from the run sheet)
- Decks: `slides/index.html` (HTML, nothing to install) and `slides/export/` PDFs as the offline
  backup (the 3-slide overture plus the three session decks)

### Deck operation

**Current decks.** The three session decks for the current flow are Claude Slides artifacts (Module 1:
24 slides, Module 2: 19, Module 3: 15), presented from Claude or exported to PowerPoint or PDF from
there. The HTML decks and exports in `slides/` describe the previous flow and are kept for reference
until they are rebuilt; the notes below apply to them.

Open `slides/index.html` and present from the browser: `→`/space next, `←` back, `s` speaker notes,
`o` overview, `f` fullscreen, `p` print to PDF. Show the **3-slide overture**
(`slides/overture.html`) before the 50:00 clock starts, or flash slide 2, the nine-concept arc, in
the first minute if the room is already seated; it is orientation, not session content. Each
session deck has **four audience stops** — one before
each concept and one before the wrap — with a clickable 45–120 s countdown. The stops are already
budgeted in the run sheet (they are the poll and debrief minutes); do not add them on top. The decks
are facilitator-only: the vote answers and the red-team reveals are in their speaker notes. If you
edit a deck, rebuild the PDFs with `slides/rebuild-pdfs.sh` and the PowerPoint copies with
`python3 slides/build-pptx.py`.

**PowerPoint fallback.** `slides/export/pptx/` holds every deck, the overture included, as editable
16:9 `.pptx` files with the speaker notes, for rooms that only have Office or for a facilitator who
wants to edit live. They use Arial and Consolas rather than the deck's self-hosted Bricolage, so they look slightly
plainer; the countdown chips are static labels there, so bring a phone timer. Regenerate after any
deck edit instead of editing the `.pptx` by hand.

## 9. Tool swap table

The curriculum is deliberately tool-agnostic. If your org uses something else, swap the config
surface and keep the concepts and the exercises.

| Concept | Claude Code (reference) | Codex CLI | Cursor | GitHub Copilot |
|---|---|---|---|---|
| Project memory | `CLAUDE.md`, `AGENTS.md`, `/init` | `AGENTS.md` | rules / `AGENTS.md` | `.github/copilot-instructions.md` |
| Skills / commands | `.claude/skills/<name>/SKILL.md` | skills/prompts | rules | prompt files |
| Deterministic hooks | `.claude/settings.json` hooks (verify schema on your version) | config hooks | rules + git hooks | git hooks / CI |
| Permissions | allowlist/deny rules | sandbox policy | agent settings | org policy |
| Parallel work | subagents + git worktrees | parallel sessions + worktrees | multiple tabs | multiple chat sessions |

If the installed version's schema differs from the handout example, show the handout and the working
local config side by side. The lesson is the *shape*, not the exact key.

### Verified on Claude Code 2.1.251 (2026-12-07)

Re-check this list before a new cohort and update the date. Everything below was confirmed against
the installed build and its docs:

| Surface | What works |
|---|---|
| CLI | `claude -p` (headless), `claude --bg` (background run; prints an id), `claude agents`, `claude logs <id>`, `claude attach <id>`, `--model`, `--effort`, `--autocompact` |
| Commands | `/init` (built-in skill; drafts project memory), `/compact` (lossy summary, not a reset), `/context` (the "Context Usage" panel), `/clear` |
| Memory | `CLAUDE.md` and `AGENTS.md` discovery at the project root |
| Skills | `.claude/skills/<name>/SKILL.md`, frontmatter `name` + `description`; the folder name becomes the `/command` |
| Hooks | `.claude/settings.json` → `hooks.PreToolUse` with a `matcher` group and command handlers (`type`, `command`, optional `args` / `if`); exit 2 blocks, or return `hookSpecificOutput.permissionDecision: "deny"` |
| Permissions | `permissions.allow` / `permissions.deny` with `Bash(...)`, `Read(...)`, `Edit(...)` rules |
| Parallelism | git worktrees plus `--bg` sessions, or the Agent tool for subagents |

Anything not in this table is version-sensitive: phrase it generically in the room and keep the
portable fallback (git hook, npm script) in the exercise.

## 10. Between sessions

- Homework is 15–20 minutes and always applied to the attendee's own repo.
- Open an async channel for the week; answer the parking-lot questions there, not in the next
  session's first 10 minutes.
- Offer one 30-minute office hour between sessions for people who got stuck.
- Ask each attendee to bring one real failure (prompt, diff, or review) to the next session's recap.

## 11. After the workshop

1. Send the repo, the handouts, and the 30-day plan card.
2. Run the two-week follow-up; publish a one-page summary to the cohort.
3. Refresh each demo against the current model and Claude Code version before the next cohort; note
   the date and version in the run sheet.
4. Update the cut list from the feedback; cut what did not land, not what was fun.
5. Attendees get one thing: the public repo **github.com/giatinhuynh/taskflow**. It is the starter
   repo (commit 1, `chore: initial commit`) plus a second commit, `docs: add handouts`, that adds
   `handouts/` and a `Read(handouts/**)` deny rule so the agent never reads the lab steps (verified
   on Claude Code 2.1.337). Never ship `internal/`, `sessions/`, `exercises/` or `slides/` — they hold
   the seeded faults, answer keys and solutions. After changing the starter repo or any handout,
   rebuild with `internal/build-attendee-repo.sh <empty-dir>`, check it, then replace the GitHub
   repo's `main` with it (a force push: do it before a cohort clones, never during one).

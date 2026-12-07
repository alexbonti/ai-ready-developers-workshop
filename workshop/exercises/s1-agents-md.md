# S1 · AGENTS.md

**Timebox:** 6 min · **Pairing:** pairs, driver and navigator, swap at 3:00 · **Output artifact:** pruned `AGENTS.md` (≤80 lines) with three gotchas

## Goal

Turn a bloated, partly false `AGENTS.md` into a short, true map of the project that the agent can trust, and add three gotchas it surfaced while you checked.

## Inputs

- `AGENTS.md` — the teaching artifact, about 120 lines.
- `package.json` — the real scripts.
- `scripts/check-rules.mjs` — the guardrail rules.
- `docs/adr/0001-in-memory-store.md` and `docs/adr/0002-dates-are-calendar-days.md` — two real gotchas.
- `.claude/settings.json` — permissions allowlist example.
- `handouts/concept-cards.md` — the AGENTS.md card.

## Steps

1. **Audit commands** (1 min). For every command in `AGENTS.md`: run it or check it against `package.json`. Mark wrong ones. `npm run lint` is the first failure.
2. **Audit claims** (1 min). Mark every sentence that is generic advice or false here. The testing policy opens with "Never edit tests"; here tests change with the feature, so the rule as written over-fires.
3. **Ask the agent** (2 min). Prompt: "Read `AGENTS.md`, `package.json`, `scripts/check-rules.mjs` and both ADRs. List the rules a new contributor would miss, as gotchas. Do not edit yet." Keep only gotchas that are true here and check them yourself.
4. **Rewrite** (2 min). Keep five sections only: commands, architecture map, conventions, gotchas, never-do. Put verified commands in a table. Cut everything else.
5. **Check the cap.** `wc -l AGENTS.md` must be ≤80. Delete the least useful line until it fits — not the commands.
6. **Verify.** Run every command that survived, then `npm run check`. The agent may draft the edit, but read the diff line by line.

## Output artifact

`AGENTS.md` at ≤80 lines with three gotchas, plus the `wc -l` number and the list of commands you removed.

## Success signal

Every command in the file runs; no sentence is true in every repo; a new contributor could start from this file alone.

## Hint

If a line would be true in any repo, cut it.

## Stretch

Propose three permission rules for `.claude/settings.json` — read-only commands, test runs, no network — and match the existing file's format. Current schema is `permissions.allow` / `permissions.deny` (verified on 2.1.251); if your build differs, write the intent and confirm with the facilitator.

## Debrief questions

1. Which false claim would have cost you the most time, and how would you find it without running it?
2. What is the difference between a convention and a never-do rule?
3. Where should a gotcha live: `AGENTS.md`, an ADR, or a test?

## Facilitator notes

**Solution sketch.** Roughly 60–75 lines: a commands table (`dev`, `start`, `test`, `test:watch`, `typecheck`, `check:rules`, `check`); a five-line architecture map (`src/server.ts` → `src/http` → `src/routes` → `src/domain` → `src/store`); conventions (strict TypeScript, no `as` casts outside `src/shared/`, no bare `TODO` — use `TODO(owner):`, comment ratio under 15%); gotchas (the store resets on restart per ADR 0001, due dates are local calendar days per ADR 0002, `npm run check` runs three gates); never-do (never commit `node_modules/`, never bypass `check:rules`). The three surfaced gotchas are normally the in-memory reset, calendar-day dates, and the cast and comment rules.

**What bad looks like.** A 95-line file that still claims `npm run lint`, adds generic advice ("write clean code", "add tests"), and lists agent-supplied gotchas nobody verified. A short file that is wrong is worse than a long one, because the next agent trusts it.

**Watch for.** Pairs deleting the commands section; pairs turning the file into a changelog. Ask one question: "What will the agent do differently after reading this line?"

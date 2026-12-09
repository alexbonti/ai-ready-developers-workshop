# PRODUCT — AI-Ready Developers workshop kit

Last updated 2026-12-07. Product context for the kit. Operational docs: `workshop/README.md` (program)
and `workshop/facilitator-guide.md` (delivery). Per module: `workshop/runbooks/` (facilitator) and
`workshop/workbooks/` (attendees).

## What it is

A three-session, in-person workshop (Modules 1 and 3: 50 minutes, max 3 concepts; Module 2: about 100 minutes, 8 short labs) that teaches software
developers to work with AI coding agents. The reference tool is Claude Code; the shared artifact is
`taskflow`, a small deliberately imperfect TypeScript repo. The kit ships everything the facilitator
needs: program, one runbook and one workbook per module, and a verified starter repo. The decks are
Claude Slides artifacts, kept outside this repo.

## Who it is for

- **Attendees:** software developers on product teams, 10–25 per cohort, own laptops, mixed agent
  experience from "tried it and stopped" to daily use. They can run `npm test`; they are not all
  Claude Code users.
- **The facilitator:** an independent trainer (the author) who runs the room, demos live, and needs
  the timing, the cut lists, and a fallback for every demo.

## The job

Attendees leave able to: spec a request instead of wishing, keep project memory in the repo, keep every
change revertable, engineer context, turn a brief into a spec and tickets, review for trust, and — in
the optional third session — run more than one agent, measure changes, and turn repeated corrections
into guardrails.

## What success looks like

- A real artifact per session (a pruned agent file and split patch; a spec plus tickets plus review
  notes; a skill, a hook, five evals and a 30-day card), applied to their own repo within a week.
- The room talks and types more than it listens: ≥18 minutes hands-on per session, four audience
  interactions per deck.
- The facilitator can run the session from the runbook alone, on time, with no dead air when a demo
  or a laptop fails.

## Surfaces

| Surface | Mode | Notes |
|---|---|---|
| Runbooks (facilitator), workbooks (attendees), Claude Slides decks | Read / Experience | used in a live room and printed; the deck is projected |
| `starter-repo` | Operate | synthetic, offline, green gates; teaching material, not a product |
| `internal/` | none (never shipped) | seeded faults, answers, build scripts |

## Constraints

- A hard stop per session (50:00, or 100:00 for Module 2); cut lists exist so the clock wins.
- Offline and dependency-free at runtime: the labs need no network once the repo is installed.
- No company code, secrets, or production data anywhere in the materials.
- English (US), direct tone, no hype, no vendor pitch.
- Claude Code 2.1.251 is the verified reference; every version-sensitive claim carries a portable
  fallback.

## Assumptions

No structured product interview was run for this kit. The product truth above is inferred from the
author's brief and the built materials; audience size, tool choice, language, and the "full facilitator
kit" scope were confirmed with the author during planning. Revisit before selling the workshop to a
different market.

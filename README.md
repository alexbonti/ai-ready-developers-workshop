# AI-Ready Developers workshop kit

A facilitator kit for a three-module, in-person workshop (Module 1: 50 minutes; Module 2: about 100; Module 3: about 70) that teaches software
developers to work with AI coding agents. Each module has one runbook for the facilitator and one
workbook for attendees, and every lab runs in the same small starter repo (`taskflow`).

## Start here

- `workshop/runbooks/module-{1,2,3}.md` — the facilitator's script: timings, what to say, demos,
  cut lists, and every lab's answers. Attendees never see these.
- `workshop/workbooks/module-{1,2,3}.md` — what attendees use: setup and the hands-on labs, with
  the templates they fill in. No answers.
- `workshop/README.md` — the program and the design rules.
- `workshop/facilitator-guide.md` — pre-work, room setup, timing recovery, risks.
- `workshop/starter-repo/` — the `taskflow` repo every lab uses (Node ≥22).

The slide decks are Claude Slides artifacts, one per module; they are not stored in this repo.

## What attendees get

Attendees clone the public repo **github.com/giatinhuynh/taskflow**: the starter repo plus
`workbooks/`. Rebuild it after changing the starter repo or a workbook:

```bash
workshop/internal/build-attendee-repo.sh <empty-dir>
```

## After cloning this kit

`workshop/starter-repo/` is its own git repo with one commit, which the git labs need. Git cannot
store a nested repository, so the history travels as a bundle. Run this once after cloning:

```bash
workshop/internal/restore-starter-repo.sh
```

Then `cd workshop/starter-repo && npm ci`.

## Facilitator-only material

`workshop/internal/` holds the seeded faults, answer keys, the repo contract, the attendee-repo
build script and the starter-repo bundle. `workshop/runbooks/` holds lab answers. Never ship either.

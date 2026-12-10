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
- `workshop/starter-repo/` — the `taskflow` repo every lab uses (Node ≥22).

The slide decks are Claude Slides artifacts, one per module; they are not stored in this repo.

## What attendees get

Attendees clone the public repo **github.com/giatinhuynh/taskflow**: the starter repo plus
`workbooks/`. Rebuild it after changing the starter repo or a workbook:

```bash
workshop/internal/build-public-repo.sh <empty-dir>
```

## After cloning this kit

`workshop/starter-repo/` is an ordinary folder in this repo; the build script above turns it into the
public repo's one commit. To run it locally: `cd workshop/starter-repo && npm ci && npm run check`.
To rehearse a lab, build the public repo into an empty folder and work there.

## Facilitator-only material

`workshop/internal/` holds the starter repo contract (seeded faults, answer keys), the public-repo
build script, and the brief sources with the script that packs them. `workshop/runbooks/` holds lab answers. Never ship either.

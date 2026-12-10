# AI-Ready Developers workshop kit

A facilitator kit for a three-module, in-person workshop (50, about 98 and about 63 minutes) that teaches
software developers to work with AI coding agents. Each module has a runbook for the facilitator, a
workbook attendees read on screen, and a one-page take-home sheet. Every lab runs in the same small
starter repo (`taskflow`).

## Start here

The kit has two folders, split by who may see them:

```
public/                    what attendees see: it becomes github.com/giatinhuynh/taskflow
  starter-repo/            the taskflow repo every lab runs in (the public repo's first commit)
  workbooks/               one per module: setup and the hands-on labs, no answers
  solutions/               Module 2 answers, one file per lab (the public repo's solutions branch)
internal/                  what attendees never see; never ship it
  README.md                the program, design rules, and how to run a cohort
  runbooks/                one per module: script, timings, demos, cut lists, every lab's answers
  starter-repo-contract.md the starter repo's planted faults, answer keys and acceptance checks
  handouts/                one take-home sheet per module, one A4 page: module-N.html, pdf/ to print, docx/ to edit
  workbooks/               the workbooks as pdf/ and docx/, for the facilitator (attendees read them on screen)
  lab-runs/                recorded runs of every lab: each step's prompt or command and its output
  make-print.sh            re-makes every pdf/ and docx/ after an edit
  build-public-repo.sh     builds the public repo from public/ (never pushes)
```

Facilitators start with `internal/README.md`, then the module's runbook. The slide decks are Claude
Slides artifacts, one per module, and the source of truth; they are not stored in this repo.

**Print:** each module's take-home sheet, `internal/handouts/pdf/module-N.pdf`, one per attendee.
Workbooks are read on screen, never printed.

## What attendees get

Attendees clone the public repo **github.com/giatinhuynh/taskflow**, built from `public/`. Rebuild it
after changing anything in `public/` (commit first; the build reads the last commit):

```bash
internal/build-public-repo.sh <empty-dir>
```

## After cloning this kit

`public/starter-repo/` is an ordinary folder in this repo; the build script above turns it into the
public repo's one commit. To run it locally: `cd public/starter-repo && npm ci && npm run check`.
To rehearse a lab, build the public repo into an empty folder and work there.


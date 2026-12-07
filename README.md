# AI-Ready Developers workshop kit

A facilitator kit for a three-session, 50-minute-each, in-person workshop that teaches software
developers to work with AI coding agents. The kit contains run sheets, exercise briefs, printable
handouts, four HTML decks (an overture plus three sessions) with PDF and PowerPoint exports, and a
runnable starter repo (`taskflow`) that every exercise uses.

## Start here

- `workshop/README.md` — the program, the design rules, the three session summaries.
- `workshop/facilitator-guide.md` — pre-work, room setup, timing recovery, risks, tool swaps.
- `workshop/sessions/` — minute-by-minute run sheets.
- `workshop/slides/index.html` — open in a browser to present; PDF and PPTX backups in `workshop/slides/export/`.
- `workshop/starter-repo/` — the `taskflow` repo attendees work in (Node ≥22).

## After cloning

`workshop/starter-repo/` is its own git repo with one commit, which the Session 1 git exercises need.
Git cannot store a nested repository, so the history travels as a bundle. Run this once after cloning:

```bash
workshop/internal/restore-starter-repo.sh
```

That rebuilds `workshop/starter-repo/.git` and leaves the tree clean. Then `cd workshop/starter-repo && npm ci`.

## Facilitator-only material

`workshop/internal/` holds the seeded faults, answer keys, repo contract and timing audit. It is in
this repo for facilitators; it is not part of the bundle you hand to attendees. Attendees get
`workshop/starter-repo/` and `workshop/handouts/` only.

## Slides

The HTML decks are the design authority and need no build step. After editing a deck, regenerate:

```bash
cd workshop/slides
./rebuild-pdfs.sh          # export/{overture,session-1,session-2,session-3}.pdf
python3 build-pptx.py      # export/pptx/{overture,session-1,session-2,session-3}.pptx (needs python-pptx, lxml, Pillow)
```

# Slide deck design system

Status: built 2026-12-07 against the overture and the three Session decks. Applies to
`workshop/slides/`.

## The world

A printed field guide, projected. Warm paper stock, ink-black type, hairline rules, crop marks, a
running head and a folio. Content pages read like a technical specimen sheet; **audience stops invert
to ink** so the room can see the mode change from across the room. One accent per session, no
illustration, no shadows, no gradients, no stock imagery.

## Stage and layout

| Item | Value |
|---|---|
| Slide size | 1600 × 900 px (16:9), scaled to the viewport by `deck.js` |
| Frame | 54 px top, 72 px sides, 44 px bottom |
| Chrome | running head (session · concept / audience stop, rail, folio) + footer (session context, handout cue) |
| Content | top-aligned at a fixed 188 px headline offset (stops and title stay centred), max width 1300 px |
| Print | `@page 1600px 900px`, one slide per page, notes and screen chrome excluded, `print-color-adjust: exact` |

## Colour

| Token | Value | Use |
|---|---|---|
| `--paper` | `#f2eee4` | slide ground |
| `--paper-2` | `#faf7ef` | code blocks, pull quotes |
| `--ink` | `#131417` | text, audience-stop ground |
| `--muted` | `#5b5c62` | secondary text (≥4.5:1 on paper) |
| `--line` / `--rule` | `#d5cdbc` / `#b9ae98` | chrome rules / structural row rules |
| `--line-strong` | `#a89f8d` | crop marks, section rules, table heads |
| Session 1 accent | `#1746c7` cobalt | prompts, repo memory, git |
| Session 2 accent | `#0b6a4f` green | context, specs, verification |
| Session 3 accent | `#96420f` rust | parallel, measurement, leverage |

On the inverted stops the accent softens to `--accent-soft` (`#9fb0ff`, `#8fe0c2`, `#ffc39a`) and all
text sits at ≥7:1. Never introduce a second accent inside a deck.

## Type

- **Display and body:** Bricolage Grotesque, variable 200–800, self-hosted in `assets/fonts/`
  (two woff2 subsets, no Google Fonts request). Fallback is the system sans stack.
- **Code and numbers:** system monospace — code, commands, paths, folios, step numbers, timers.
  Mono is never the display voice.
- h1 92 px / 0.98, h2 54 px / 1.05, lead 27 px, body 25 px, table 22 px, code 20 px, mono labels 14–17 px.
- Tracking: −0.035em on h1, −0.028em on h2, +0.1em on small caps labels.
- Body measure stops at ~65–70 characters; no paragraph line runs wider than 1080 px.

## Voice

- Slide-visible copy is plain language for a mixed audience: one idea per line, literal nouns and verbs,
  no metaphors or compressed slogans. If a sentence needs a second read, rewrite it.
- Keep the technical words developers need (commit, branch, pull request, CI); explain each once, on the
  slide where it first matters. Full detail lives in the speaker notes, run sheet and handouts.
- Headlines state the point, not the concept name. The formal concept name stays in the run sheet,
  outline and speaker notes.
- Speaker notes may stay technical: they are for the facilitator, not the projector.

## Slide patterns

| Pattern | Structure |
|---|---|
| Title | h1 + one-line lead + epigraph rule + three-part agenda + meta footer |
| Overture | h2 + lead + "what we do / why" table, or the arc, or the artifacts table; no stops, no timer |
| Arc | three stage columns on a shared rule: stage name, the question it answers, its three ideas, and what you can do at the end of it; one takeaway line under a full-width rule |
| Concept | h2 + lead + numbered steps / bullets / table / split with code |
| Audience stop | inverted ground (fills `#1d2027`, borders `#646a78`), h2 question, instruction line, A/B/C options or statement rows, filled countdown chip |
| Recap | checklist of 5, one line each |
| Close | homework steps or commitment checklist + exit-ticket line |

## Audience stops

Four per session, always: one before Concept 1, one before Concept 2, one before Concept 3, one
before the wrap. Each stop names its format (hands up / vote / thumbs / pairs / shout / red team),
gives the room one instruction, and carries a clickable countdown (`data-seconds`). The format changes
each time; the layout does not. Stop time is 45–120 s and comes out of the teach/debrief windows in
the run sheet — never add it to the 50-minute budget.

## Print path

The PDF is a screen backup: the four audience stops stay inverted and print as solid ink fields
(`print-color-adjust: exact` keeps them from turning blank when background graphics are off). For
paper, print the handouts, not the deck. `rebuild-pdfs.sh` regenerates the four PDFs (overture plus three sessions).

## Motion

One authored moment: the slide content settles 10 px upward with a 340 ms exponential ease-out when a
slide becomes active. No per-element entrances, no hover effects on content, no parallax. Disabled
for `prefers-reduced-motion` and in print.

## Rules

- No kicker/eyebrow above a heading; the running head carries that metadata.
- No one-sided accent bars, glass, gradient text, hard offset shadows, or icon/heading/text card grids.
- Tables for comparisons; numbered steps for sequences; rules instead of boxes where content allows.
- Every deck is self-contained apart from `assets/`; no CDN, no network request, no external image.
- Decks are facilitator-only: vote answers and red-team reveals live in speaker notes.
- Keep the deck order in `session-N.md` in sync; rebuild `export/*.pdf` after any edit.

## PowerPoint export

`export/pptx/{overture,session-1,session-2,session-3}.pptx` are generated, not hand-built.
`build-pptx.py` reads `overture.html` and `session-N.html` with lxml and re-lays the same copy and
speaker notes onto native 16:9 slides
(13.333 × 7.5 in), keeping the paper ground, hairlines, per-session accent, stop slides and notes.
Editing a deck means editing the HTML, then re-running the generator:

```bash
cd workshop/slides && python3 build-pptx.py          # writes export/pptx/*.pptx
python3 build-pptx.py --check                        # layout pass, no files written
```

The generator requires `python-pptx`, `lxml` and `Pillow` (dev-time only; the decks themselves still
need nothing). It prints an overflow warning and exits non-zero if a reflowed slide runs into the
footer, so a content edit that breaks the PPTX layout fails loudly.

What differs from the HTML on purpose:

- **Typeface:** Arial for text and Consolas for code. Bricolage Grotesque is self-hosted for the web
  deck but cannot be assumed on a facilitator's Office machine, and a silent substitution would break
  the fixed layout. The composition, scale contrast and rules carry the editorial feel instead.
- **No live chrome:** the countdown chips are static `START nS TIMER` labels, and `s` / `o` / `f` /
  `p` are web-only. Notes are in the PowerPoint notes pane; the facilitator starts a real timer.
- **Fixed text boxes:** every block is positioned from measured text, not auto-layout. Edit copy in
  PowerPoint if you must, but regenerate from the HTML when the change should reach the web deck too.

Keep the slides 16:9. The HTML stage is 1600 × 900 and the PDF/PPTX both preserve that ratio; a 4:3
export would rewrap every measured block.

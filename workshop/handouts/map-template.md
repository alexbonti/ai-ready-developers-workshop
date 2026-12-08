# Map template

One index file for work bigger than one session. Decisions live in tickets; the map only points at
them. The map is done when nothing is left to decide.

```markdown
# Map: <feature>

## Destination
<What is true for the user when this is done. One or two lines.>

## Decisions
- <decision, one line> → #<ticket>
- <decision, one line> → #<ticket>

## Fog
- <open question nobody has answered>
- <open question>

## Out of scope
- <thing we will not do>
- <thing we will not do>

## Tickets
| # | Question this ticket answers | Blocked by | Status |
|---|---|---|---|
| 1 | | — | open |
| 2 | | 1 | open |

## Frontier
<Open tickets whose blockers are all closed. A session picks one of these.>
```

## Rules

- One question per ticket.
- A line in Decisions without a link is not decided. Move it to Fog.
- A session picks one frontier ticket, resolves it, updates the map, and stops.
- If you start writing code-shaped detail, you have left planning.

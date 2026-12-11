# Issue tracker: GitHub Issues

Specs and tickets for this repo live as GitHub issues in this repo. Use the `gh` CLI for
everything; check it works with `gh auth status` first.

## Labels

- `spec`: the issue holds a spec (one per feature).
- `ready-for-agent`: a ticket that is ready to build.
- Create a missing label once with `gh label create <name>`.

## When a skill says "publish to the issue tracker"

- A spec: `gh issue create --title "Spec: <feature>" --label spec --body-file <file>`.
- Tickets: one issue per ticket, blockers first, each with `--label ready-for-agent`. The body
  starts with `Part of #<spec>` and lists its acceptance criteria as `- [ ]` checkboxes.
- Write bodies to a temporary file outside the repo and pass `--body-file`.

## When a skill says "fetch the relevant ticket"

`gh issue view <number> --comments`. The user will normally give the number.

## When a ticket's work is done

The pull request closes it: its body ends with `Closes #<ticket>` (the `/pr` skill does this).
Never close a ticket by hand and never merge a pull request: a person reviews and merges.

# Step 2: ask for the prototype

Step 052 of the run · Claude prompt · exit 0

## Prompt

```text
Use the prototype skill to help us decide this question. Keep it to one throwaway file in a prototype/ folder, not in src/. Question: GET /tasks?filter=<id>&status=done, and the saved filter says status=todo. Which wins?
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"c2b75295-7bca-49ff-b865-4ec778b80c8c","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid"
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"c2b75295-7bca-49ff-b865-4ec778b80c8c","hook_name":"SessionStart:startup","hook_event":"SessionStart","outp
[SKILL LOADED] prototype
[tool] Read {"file_path":"<scratch>
[tool] Bash cd "<taskflow>" && git ls-files && git show
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Write {"file_path":"<scratch>
Quick sanity check of the pure module with node:
[tool] Bash cd "<taskflow>" && node -e '
const html=req
I built the prototype: one HTML file you open by double-clicking, at `prototype/saved-filter-precedence.prototype.html`. Nothing in `src/` changed and nothing is committed. I ran the rule logic in Node and got the results below; I didn't click through the page in a browser.

The page shows your saved filter ("Website to do") and the link's extra criteria side by side. Under them, it shows what five candidate rules return against seven sample tasks, two of which are archived. There are buttons to change either side freely, and six guided walkthroughs.

**For your exact case** (the filter says `status=todo`, the link says `status=done`):

| Rule | Result |
|---|---|
| Refuse the mix (what the API does today) | `400` |
| Link wins | the finished Website tasks |
| Saved filter wins | the to-do Website tasks; the link's `done` is quietly ignored |
| Both must hold (AND) | `200` with an empty list |
| Narrow only, refuse clashes | `400` with "status=done clashes with the filter's status=todo" |

**Walkthroughs worth clicking:**
- **Narrowing a filter:** the filter sets no status and the link adds `status=done`. Every rule except today's agrees: the link narrows the filter. This is probably the case people actually want.
- **Pointing a filter at another project:** with "Link wins", "Website to do" silently becomes "Mobile to do", so the filter's name no longer matches what it returns.
- **Filter later gains a condition:** an old shared link breaks differently under each rule. It either silently overrides the edited filter, silently loses its own criteria, or starts returning `400`.
- **Filter on a deleted project:** with "Link wins", adding a project to the link brings back a filter that should be empty.

**My recommendation is "narrow only, refuse clashes".** Extra criteria can set a key the filter leaves open, or repeat the same value; a different value for a key the filter already sets returns `400`.

- It's the only rule that never silently ignores a condition, which ADR 0003 already requires of saved filters.
- It keeps a filter's name honest.
- It only accepts requests that today's rule rejects, so it's backward compatible as the ADR requires.
- If you later want "link wins", you'd only be turning some of today's `400`s into `200`s, which breaks no client.

"Link wins" is the usual web convention and the strongest alternative. Its cost is shown in the project and deleted-project walkthroughs.

Once you've picked a rule, the skill's next step is:
1. Move the chosen rule from the file's `Precedence` module into `src/routes/tasks.ts`.
2. Put the verdict in ADR 0003.
3. Commit the HTML to a throwaway branch, not `main`.

I haven't done any of that yet. Tell me which rule you want and I'll go ahead.

--- turn: 95 s, 11 turns
--- skills loaded: prototype · subagent tool calls: 0 · hook messages: 2
```

Full transcript (stream-json): `transcripts/052.jsonl.gz`

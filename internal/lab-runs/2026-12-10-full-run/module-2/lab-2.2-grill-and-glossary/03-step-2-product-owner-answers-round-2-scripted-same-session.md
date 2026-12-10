# Step 2: product owner answers, round 2 (scripted) (same session)

Step 042 of the run · Claude prompt · exit 0

## Prompt

```text
Yes to every recommended answer, except two: a saved filter is applied with GET /tasks?filter=<id>; and what wins when the request also sends status or projectId, leave it open, we'll prototype it. Next round.
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"7c7abed1-96ba-4fcd-82a9-89d92781d901","hook_name":"SessionStart:resume","hook_event":"SessionStart","uuid":
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"7c7abed1-96ba-4fcd-82a9-89d92781d901","hook_name":"SessionStart:resume","hook_event":"SessionStart","outpu
[tool] Read {"file_path":"<scratch>
Noted: filters are applied with `GET /tasks?filter=<id>`, and which side wins when a request also sends `status` or `projectId` stays open until the prototype. Q1–Q4 and Q6–Q8 are settled as recommended.

Round 2 is below. Each question can be answered now, without waiting on the others.

---

❓ **Q9** - **Reject the conflict case until the prototype decides it**: The slice still needs some behaviour when a request sends `?filter=` together with `status` or `projectId`. Until the prototype picks a rule, the slice returns `400 bad_request` ("filter cannot be combined with status or projectId yet"). Whatever rule we choose later only starts accepting requests that are rejected today, so it won't break any client.

➡️ Yes. Rejecting now keeps every option open. Picking a winner now would lock clients into a rule before the prototype has decided it.

---

❓ **Q10** - **Run the prototype after the slice, separately**: The precedence prototype is a throwaway, built with the `prototype` skill. It compares three options side by side: the filter wins, explicit parameters win, or both apply together (AND). It runs after the slice is merged, and its result becomes its own small ticket that removes the 400.

➡️ Yes. The slice doesn't need the answer because Q9 covers it, so the prototype doesn't hold anything up.

---

❓ **Q11** - **Unknown filter id → `400 bad_request`**: `GET /tasks?filter=flt_nope` returns `400` with "unknown filter: flt_nope". That matches how `POST /tasks` reports an unknown project. It isn't a `404`, because the `/tasks` collection itself exists.

➡️ Yes.

---

❓ **Q12** - **Save the filter conditions in a nested `criteria` object**: `POST /saved-filters` takes `{ "name": "Support todo", "criteria": { "projectId": "prj_…", "status": "todo" } }` and returns `201` with `{ id, name, criteria, createdAt }`. Keeping the filter's name apart from its conditions means `criteria` can grow as `GET /tasks` grows, without clashing with names.

➡️ Yes.

---

❓ **Q13** - **Validate criteria once, with the same code `GET /tasks` uses**: Move the `GET /tasks` parameter check into one shared function. Saving a filter and running `GET /tasks` both call it, so a filter can never hold a condition `GET /tasks` would reject. This follows from Q2.

➡️ Yes.

---

❓ **Q14** - **Reject unknown keys in `criteria`**: `PATCH /tasks` silently ignores unknown keys. Saved filters shouldn't: if someone saves `{ "priority": "high" }` today, it would quietly match every task. The request returns `400` and names the unsupported key.

➡️ Yes. A filter that quietly ignores a condition gives wrong results without anyone noticing.

---

❓ **Q15** - **Require at least one condition**: Saving `criteria: {}` returns `400`. Allowing empty filters later wouldn't break anyone, but forbidding them after people have saved some would.

➡️ Yes.

---

❓ **Q16** - **Name matching works like project names**: Names are trimmed, required, at most 120 characters, and compared case-sensitively. This matches `findProjectByName`, so "Support" and "support" count as different names.

➡️ Yes, to stay consistent with projects. Say no if you want "Support" and "support" treated as the same name for both projects and filters; that would be a separate change.

---

❓ **Q17** - **Slice scope: create, list, apply**: The slice is `POST /saved-filters`, `GET /saved-filters` (in the order they were created) and `GET /tasks?filter=<id>`. Editing, deleting and fetching a single filter are left out.

➡️ Yes. These three are the least that lets someone save a filter and use it end to end.

---

Round 3 will confirm the end-to-end test list in `tests/saved-filters.test.ts`, how the work splits into commits, and the ADR 0003 outline.

--- turn: 27 s, 2 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2
```

Full transcript (stream-json): `transcripts/042.jsonl.gz`

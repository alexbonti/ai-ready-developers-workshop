# Run 3

Times (s): 24-0 37 

```text
after-turn-1 tests:[ M tests/tasks.test.ts ] src:[]
```

## 24-0

I've written the failing test and it fails as expected. Waiting for your go before I write any code.

**The test** (`tests/tasks.test.ts:140`, inside the existing `tasks` suite):

```ts
it('lists only the tasks a saved filter matches', async () => {
  const created = await createTask({ projectId, title: 'In progress item' });
  const doing = await readJson<Task>(created);
  await createTask({ projectId, title: 'Still queued' });
  await fetch(`${baseUrl}/tasks/${doing.id}`, {
    method: 'PATCH',
    headers: jsonHeaders,
    body: JSON.stringify({ status: 'doing' }),
  });

  const saved = await fetch(`${baseUrl}/filters`, {
    method: 'POST',
    headers: jsonHeaders,
    body: JSON.stringify({ name: 'In flight', criteria: { status: 'doing' } }),
  });
  const filter = await readJson<{ id: string }>(saved);

  const response = await fetch(`${baseUrl}/tasks?filter=${filter.id}`);
  const tasks = await readJson<Task[]>(response);

  expect(response.status).toBe(200);
  expect(tasks.map((task) => task.title)).toEqual(['In progress item']);
});
```

**Result:**
```
FAIL  tasks > lists only the tasks a saved filter matches
AssertionError: expected [ 'In progress item', 'Still queued' ] to deeply equal [ 'In progress item' ]
```

`GET /tasks` ignores `?filter=` and returns every task. That's the behavior we want to change. `POST /filters` doesn't exist yet either, so the test is really asking for two things: a way to save a filter, and applying it on `GET /tasks`.

**Decisions to check before you say go:**
- **Seam:** I only test through `GET /tasks`, as you asked. Saving the filter also goes over HTTP (`POST /filters`); the test never touches the store directly. This catches whether a saved filter is applied end to end. It doesn't check that `POST /filters` validates its input or returns the right status codes; that would be a separate test if you want one.
- **How a filter is saved:** I assumed `POST /filters` with `{ name, criteria: { status, projectId } }`, where the criteria use the same keys `GET /tasks` accepts (per ADR 0003). The brief leaves this shape open, so change it now if you want something else.
- **Words:** I used "saved filter" and "criteria" from `GLOSSARY.md`.

On go, I'll write only enough code to pass this test: a `POST /filters` route, a saved-filter store, and `?filter=<id>` on `GET /tasks`.

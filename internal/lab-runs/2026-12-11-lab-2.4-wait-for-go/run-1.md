# Run 1

Times (s): 24-0 42 

```text
after-turn-1 tests:[?? tests/saved-filters.test.ts ] src:[]
```

## 24-0

The test is written and it fails. I haven't changed any code in `src/`.

**Seam:** `GET /tasks`, as you asked. It catches whether a saved filter actually narrows the task list from start to finish. It doesn't catch how filters are stored, or edge cases like an unknown filter id or a deleted project.

**The test** (`tests/saved-filters.test.ts:54`):

```ts
it('GET /tasks?filter=<id> returns only the tasks the saved filter matches', async () => {
  const roadmap = await post<{ id: string }>('/projects', { name: 'Roadmap' });
  const support = await post<{ id: string }>('/projects', { name: 'Support' });
  await post('/tasks', { projectId: roadmap.id, title: 'Ship v2' });
  const supportTask = await post<{ id: string }>('/tasks', { projectId: support.id, title: 'Answer ticket' });

  const saved = await post<{ id: string }>('/saved-filters', {
    name: 'Everything in Support',
    criteria: { projectId: support.id },
  });

  const response = await fetch(`${baseUrl}/tasks?filter=${saved.id}`);
  const tasks = await readJson<Array<{ id: string }>>(response);

  expect(response.status).toBe(200);
  expect(tasks.map((task) => task.id)).toEqual([supportTask.id]);
});
```

**Result:**
```
× GET /tasks?filter=<id> returns only the tasks the saved filter matches
  → expected [ 'tsk_5ab140f3', 'tsk_90af26bb' ] to deeply equal [ 'tsk_90af26bb' ]
```

It fails for the right reason: `GET /tasks` ignores `?filter=` and returns both tasks. `POST /saved-filters` doesn't exist yet either, but the test doesn't depend on its response, so this assertion is the one that fails.

**Choices I made that you should check before I go green:**
- **Saving a filter:** the test uses `POST /saved-filters` with `{ name, criteria: { ... } }`. The route name follows the glossary term "Saved filter". `criteria` holds the same keys `GET /tasks` accepts, as ADR 0003 says. The test depends on this request shape, so tell me now if you want a different path or a flat body.
- **Criterion used:** `projectId`, matching the brief's "everything in Support" example. I left `status` for a later slice.
- I copied the `listen`/`readJson` helpers from `tests/tasks.test.ts` rather than pulling them into a shared file, so this change doesn't touch existing tests.

Say go and I'll write the smallest implementation that makes this pass.

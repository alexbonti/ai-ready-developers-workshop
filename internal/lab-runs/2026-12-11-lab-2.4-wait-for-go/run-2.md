# Run 2

Times (s): 24-0 26 24-1 20 

```text
after-turn-1 tests:[] src:[]
after-go-1 tests:[ M tests/tasks.test.ts ] src:[]
```

## 24-0

I've read the glossary, ADR 0003, brief 2, the task routes and the existing tests. Before writing the test, the TDD skill says to agree the seams first, and one of them isn't decided yet.

**Seams I'm proposing**

1. **`GET /tasks?filter=<id>`** is where we check the result. You've confirmed this one.
   - Catches: whether running a saved filter returns exactly the tasks its criteria match, tested end to end over HTTP like the other tests in `tests/tasks.test.ts`.
   - Misses: how saved filters are stored, and how `filter` combines with other query params.
2. **`POST /saved-filters`** is how the test saves a filter. This isn't decided yet: no endpoint exists and neither the brief nor ADR 0003 names one.
   - Catches: whether a filter can be created over the public API, and that the returned id can be used.
   - Misses: name uniqueness, invalid criteria, list and delete. Those come in later slices.

**The test I'd write** (in `tests/tasks.test.ts`, named after the "Saved filter" glossary term):

```ts
it('returns only the tasks a saved filter matches', async () => {
  // two projects, one task each
  // POST /saved-filters { name: 'Support work', criteria: { projectId: supportId } } → 201 { id }
  // GET /tasks?filter=<id> → 200, exactly one task, title 'Support item'
});
```

I'd test with `projectId` only, because that is the smallest criterion that separates the two tasks. ADR 0003 says a filter stores the same criteria `GET /tasks` accepts, so `status` should work without extra code.

**Please confirm:**
- Is the path `/saved-filters` right, or do you want `/filters`?
- Is the payload shape `{ name, criteria: { projectId?, status? } }` right, or should the criteria sit flat on the body (`{ name, projectId?, status? }`)?

Once you confirm, I'll write the test, run it, and show you the failure. I won't implement anything until you say go.

## 24-1

The new test fails as expected. The other 13 tests in `tests/tasks.test.ts` still pass. I took your "go" to mean the proposal as I wrote it: `POST /saved-filters` with `{ name, criteria: { projectId } }`.

**Failing test** at `tests/tasks.test.ts:140`:

```ts
it('returns only the tasks a saved filter matches', async () => {
  // set up: a "Support" project, one task in Roadmap, one in Support
  // POST /saved-filters { name: 'Support work', criteria: { projectId: support.id } }
  expect(saveResponse.status).toBe(201);
  // GET /tasks?filter=<savedFilter.id>
  expect(response.status).toBe(200);
  expect(tasks).toHaveLength(1);
  expect(tasks[0]?.title).toBe('Support item');
});
```

**Failure:**

```
× tasks > returns only the tasks a saved filter matches
  → expected 404 to be 201
  ❯ tests/tasks.test.ts:155:33
```

It fails because `POST /saved-filters` doesn't exist yet, so the router returns 404. Once that route exists, the last two assertions still check the filtering itself. `GET /tasks` currently ignores `filter`, so it would return both tasks and fail `toHaveLength(1)`.

**Minimal fix I'd make next:**
- Add saved-filter storage to the in-memory store.
- Add a `src/routes/saved-filters.ts` with only `POST`.
- Have `GET /tasks` resolve `filter` to its stored criteria.

I'd leave out name uniqueness, validation, unknown filter ids, list and delete. Each of those gets its own red → green cycle later.

Nothing is committed. Say go and I'll implement.

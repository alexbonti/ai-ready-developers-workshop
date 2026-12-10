# Edits Claude made in this lab

In order. Each shows the text it replaced and the new text.

## `.scratch/csv-import/map.md` (step 120)

Before:

````text
The next step is `/to-spec`.
````

After:

````text
The next step is `/to-spec`.

Spec written: [spec.md](spec.md) (`ready-for-agent`).
````

## `src/server.ts` (step 124)

Before:

````text
import { archiveRoutes } from './routes/archive.js';

````

After:

````text
import { archiveRoutes } from './routes/archive.js';
import { importRoutes } from './routes/imports.js';

````

## `src/server.ts` (step 124)

Before:

````text
  ...archiveRoutes,
];
````

After:

````text
  ...archiveRoutes,
  ...importRoutes,
];
````

## `tests/imports.test.ts` (step 124)

Before:

````text
      errors: [],
    });
  });
});
````

After:

````text
      errors: [],
    });
  });

  it('plans the values each task would be saved with', async () => {
    const csv = ['title,priority,dueDate', '   Padded title  ,low,'].join('\n');

    const response = await postImport({ projectId, csv, dryRun: true });
    const body = await readJson<{ plan: unknown[] }>(response);

    expect(body.plan).toEqual([{ line: 2, title: 'Padded title', priority: 'low', dueDate: null }]);
  });

  it('writes nothing', async () => {
    await postImport({ projectId, csv: cleanCsv, dryRun: true });

    const response = await fetch(`${baseUrl}/tasks?projectId=${projectId}`);
    expect(await response.json()).toEqual([]);
  });

  it('reads cells by the header order', async () => {
    const csv = ['dueDate,title,priority', '2026-12-20,Write onboarding doc,high'].join('\n');

    const response = await postImport({ projectId, csv, dryRun: true });
    const body = await readJson<{ plan: unknown[] }>(response);

    expect(response.status).toBe(200);
    expect(body.plan).toEqual([
      { line: 2, title: 'Write onboarding doc', priority: 'high', dueDate: '2026-12-20' },
    ]);
  });

  it.each([
    ['missing', {}],
    ['malformed', { idempotencyKey: 42 }],
    ['present', { idempotencyKey: 'import-1' }],
  ])('ignores an idempotency key that is %s', async (_label, extra) => {
    const response = await postImport({ projectId, csv: cleanCsv, dryRun: true, ...extra });
    const body = await readJson<Record<string, unknown>>(response);

    expect(response.status).toBe(200);
    expect(body.summary).toEqual({ rows: 2, valid: 2, invalid: 0 });
    expect(body).not.toHaveProperty('replayed');
  });

  describe('request-level errors', () => {
    async function expectBadRequest(response: Response, message: string): Promise<void> {
      expect(response.status).toBe(400);
      expect(await response.json()).toEqual({ error: { code: 'bad_request', message } });
    }

    it('rejects a missing body', async () => {
      const response = await fetch(`${baseUrl}/imports`, { method: 'POST' });

      await expectBadRequest(response, 'request body must be a JSON object');
    });

    it.each([
      ['missing', undefined],
      ['not a string', 7],
    ])('rejects a projectId that is %s', async (_label, value) => {
      const response = await postImport({ projectId: value, csv: cleanCsv, dryRun: true });

      await expectBadRequest(response, 'projectId is required');
    });

    it.each([
      ['missing', undefined],
      ['not a string', ['title,priority,dueDate']],
    ])('rejects a csv that is %s', async (_label, value) => {
      const response = await postImport({ projectId, csv: value, dryRun: true });

      await expectBadRequest(response, 'csv is required');
    });

    it('rejects a dryRun that is not a boolean', async () => {
      const response = await postImport({ projectId, csv: cleanCsv, dryRun: 'true' });

      await expectBadRequest(response, 'dryRun must be a boolean');
    });

    it.each(['prj_missing', ''])('rejects the unknown project "%s"', async (unknownId) => {
      const response = await postImport({ projectId: unknownId, csv: cleanCsv, dryRun: true });

      await expectBadRequest(response, `unknown project: ${unknownId}`);
    });

    it.each([
      ['an empty csv', ''],
      ['a missing column', 'title,priority\nWrite doc,high'],
      ['an extra column', 'title,priority,dueDate,owner\nWrite doc,high,,ana'],
      ['a repeated column', 'title,title,priority\nWrite doc,Again,high'],
      ['a misspelt column', 'title,priority,due_date\nWrite doc,high,'],
    ])('rejects a wrong header: %s', async (_label, csv) => {
      const response = await postImport({ projectId, csv, dryRun: true });

      await expectBadRequest(response, 'header must be exactly title, priority, dueDate');
    });

    it.each([
      ['header only', 'title,priority,dueDate'],
      ['header plus blank lines', 'title,priority,dueDate\n\n   \n'],
    ])('rejects a file with no data rows: %s', async (_label, csv) => {
      const response = await postImport({ projectId, csv, dryRun: true });

      await expectBadRequest(response, 'csv has no data rows');
    });
  });
});
````

## `src/domain/import.ts` (step 124)

Before:

````text
// Reads an import file into its plan. Pure: no store, no HTTP. A failure is a
// request-level problem with the file as a whole.
````

After:

````text
// Reads an import file into its plan. Pure: no store, no HTTP. A failure is a
// request-level problem with the whole file.
````

## `src/routes/imports.ts` (step 124)

Before:

````text
      // TODO(csv-import): applies arrive in ticket 07; until then only dry runs are served.
````

After:

````text
      // Applies arrive with ticket 07 of the CSV import; until then only dry runs are served.
````

## `.scratch/csv-import/issues/04-dry-run-on-a-clean-file.md` (step 125)

Before:

````text
Status: ready-for-agent
````

After:

````text
Status: done
````

## `.scratch/csv-import/issues/04-dry-run-on-a-clean-file.md` (step 125)

Before:

````text
- [ ] A dry run on a clean file
````

After:

````text
- [x] A dry run on a clean file
````

## `.scratch/csv-import/issues/04-dry-run-on-a-clean-file.md` (step 125)

Before:

````text
- [ ] Each plan entry
````

After:

````text
- [x] Each plan entry
````

## `.scratch/csv-import/issues/04-dry-run-on-a-clean-file.md` (step 125)

Before:

````text
- [ ] The dry run writes nothing
````

After:

````text
- [x] The dry run writes nothing
````

## `.scratch/csv-import/issues/04-dry-run-on-a-clean-file.md` (step 125)

Before:

````text
- [ ] The header is accepted
````

After:

````text
- [x] The header is accepted
````

## `.scratch/csv-import/issues/04-dry-run-on-a-clean-file.md` (step 125)

Before:

````text
- [ ] Each of these is a `400`
````

After:

````text
- [x] Each of these is a `400`
````

## `.scratch/csv-import/issues/04-dry-run-on-a-clean-file.md` (step 125)

Before:

````text
- [ ] A dry run ignores
````

After:

````text
- [x] A dry run ignores
````

## `.scratch/csv-import/issues/04-dry-run-on-a-clean-file.md` (step 125)

Before:

````text
- [ ] Every behaviour above
````

After:

````text
- [x] Every behaviour above
````

## `.scratch/csv-import/issues/04-dry-run-on-a-clean-file.md` (step 125)

Before:

````text
## Comments

````

After:

````text
## Comments

Done in commit 5c0bc62 (`add POST /imports dry run on a clean file`); the last criterion stays unticked because `package.json` has no `lint` script, so `npm run lint` can't pass (test, typecheck and check:rules do).

````

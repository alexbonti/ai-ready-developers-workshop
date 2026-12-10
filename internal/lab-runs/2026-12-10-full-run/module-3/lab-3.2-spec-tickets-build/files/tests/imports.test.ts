import type { Server } from 'node:http';
import { afterAll, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { createApp } from '../src/server.js';
import { store } from '../src/store/memory.js';

function listen(server: Server): Promise<string> {
  return new Promise((resolve, reject) => {
    server.once('error', reject);
    server.listen(0, '127.0.0.1', () => {
      const address = server.address();
      if (address === null || typeof address === 'string') {
        reject(new Error('expected the app to bind to a TCP port'));
        return;
      }
      resolve(`http://127.0.0.1:${address.port}`);
    });
  });
}

function readJson<T>(response: Response): Promise<T> {
  return response.json() as Promise<T>;
}

const jsonHeaders = { 'content-type': 'application/json' };

const cleanCsv = ['title,priority,dueDate', 'Write onboarding doc,high,2026-12-20', 'Book kickoff room,,'].join('\n');

describe('imports: dry run', () => {
  let server: Server;
  let baseUrl = '';
  let projectId = '';

  beforeAll(async () => {
    server = createApp();
    baseUrl = await listen(server);
  });

  afterAll(async () => {
    await new Promise<void>((resolve, reject) => {
      server.close((error) => (error === undefined ? resolve() : reject(error)));
    });
  });

  beforeEach(async () => {
    store.reset();
    const response = await fetch(`${baseUrl}/projects`, {
      method: 'POST',
      headers: jsonHeaders,
      body: JSON.stringify({ name: 'Roadmap' }),
    });
    const project = await readJson<{ id: string }>(response);
    projectId = project.id;
  });

  async function postImport(payload: unknown): Promise<Response> {
    return fetch(`${baseUrl}/imports`, {
      method: 'POST',
      headers: jsonHeaders,
      body: JSON.stringify(payload),
    });
  }

  it('returns the plan for a clean file', async () => {
    const response = await postImport({ projectId, csv: cleanCsv, dryRun: true });

    expect(response.status).toBe(200);
    expect(await response.json()).toEqual({
      dryRun: true,
      summary: { rows: 2, valid: 2, invalid: 0 },
      plan: [
        { line: 2, title: 'Write onboarding doc', priority: 'high', dueDate: '2026-12-20' },
        { line: 3, title: 'Book kickoff room', priority: 'normal', dueDate: null },
      ],
      created: [],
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

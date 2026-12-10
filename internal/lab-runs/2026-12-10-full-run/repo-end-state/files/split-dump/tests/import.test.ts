import type { Server } from 'node:http';
import { afterAll, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { createApp } from '../src/server.js';
import { resetImports } from '../src/routes/import.js';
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

type ImportResponse = {
  dryRun: boolean;
  created: number;
  replayed: boolean;
  plan?: { rows: unknown[]; errors: { line: number; message: string }[]; ok: boolean };
  tasks?: { id: string; title: string; priority: string; dueDate: string | null }[];
  errors?: { line: number; message: string }[];
  error?: { code: string; message: string };
};

const jsonHeaders = { 'content-type': 'application/json' };
const cleanCsv = 'title,priority,dueDate\nWrite release notes,high,2026-06-30\nTriage inbox,,\n';

describe('imports', () => {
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
    resetImports();
    const response = await fetch(`${baseUrl}/projects`, {
      method: 'POST',
      headers: jsonHeaders,
      body: JSON.stringify({ name: 'Migration' }),
    });
    const project = await readJson<{ id: string }>(response);
    projectId = project.id;
  });

  async function postImport(payload: Record<string, unknown>): Promise<Response> {
    return fetch(`${baseUrl}/imports`, {
      method: 'POST',
      headers: jsonHeaders,
      body: JSON.stringify({ projectId, ...payload }),
    });
  }

  it('reports a plan in a dry run without writing tasks', async () => {
    const response = await postImport({ csv: cleanCsv, dryRun: true });
    const body = await readJson<ImportResponse>(response);

    expect(response.status).toBe(200);
    expect(body.dryRun).toBe(true);
    expect(body.created).toBe(0);
    expect(body.plan?.ok).toBe(true);
    expect(body.plan?.rows).toHaveLength(2);
    expect(store.listTasks()).toHaveLength(0);
  });

  it('creates tasks when the plan is applied', async () => {
    const response = await postImport({ csv: cleanCsv, dryRun: false });
    const body = await readJson<ImportResponse>(response);

    expect(response.status).toBe(201);
    expect(body.created).toBe(2);
    expect(body.replayed).toBe(false);
    expect(store.listTasks()).toHaveLength(2);
    expect(body.tasks?.[0]?.title).toBe('Write release notes');
    expect(body.tasks?.[0]?.priority).toBe('high');
    expect(body.tasks?.[1]?.priority).toBe('normal');
    expect(body.tasks?.[1]?.dueDate).toBeNull();
  });

  it('reports every invalid row with its line number', async () => {
    const csv = 'title,priority,dueDate\n,high,2026-06-30\nGood row,normal,2026-07-01\nBad date,high,31-12-2025\n';
    const response = await postImport({ csv, dryRun: false });
    const body = await readJson<ImportResponse>(response);

    expect(response.status).toBe(400);
    expect(body.error?.code).toBe('invalid_import');
    expect(body.errors?.map((entry) => entry.line)).toEqual([2, 4]);
    expect(store.listTasks()).toHaveLength(0);
  });

  it('does not create duplicates when an idempotency key is replayed', async () => {
    const first = await postImport({ csv: cleanCsv, dryRun: false, idempotencyKey: 'migration-1' });
    expect(first.status).toBe(201);

    const second = await postImport({ csv: cleanCsv, dryRun: false, idempotencyKey: 'migration-1' });
    const body = await readJson<ImportResponse>(second);

    expect(second.status).toBe(200);
    expect(body.replayed).toBe(true);
    expect(body.created).toBe(0);
    expect(store.listTasks()).toHaveLength(2);
  });

  it('rejects an unknown project', async () => {
    const response = await fetch(`${baseUrl}/imports`, {
      method: 'POST',
      headers: jsonHeaders,
      body: JSON.stringify({ projectId: 'prj_missing', csv: cleanCsv }),
    });

    expect(response.status).toBe(400);
  });

  it('rejects a request without a projectId', async () => {
    const response = await fetch(`${baseUrl}/imports`, {
      method: 'POST',
      headers: jsonHeaders,
      body: JSON.stringify({ csv: cleanCsv }),
    });

    expect(response.status).toBe(400);
  });

  it('reports an empty csv as a plan error', async () => {
    const response = await postImport({ csv: '', dryRun: true });
    const body = await readJson<ImportResponse>(response);

    expect(response.status).toBe(200);
    expect(body.plan?.ok).toBe(false);
    expect(body.plan?.errors[0]?.line).toBe(1);
  });

  it('keeps commas inside quoted titles', async () => {
    const csv = 'title,priority,dueDate\n"Ship release, then celebrate",high,2026-06-30\n';
    const response = await postImport({ csv, dryRun: true });
    const body = await readJson<ImportResponse>(response);

    expect(response.status).toBe(200);
    expect(body.plan?.ok).toBe(true);
    expect(body.plan?.rows).toHaveLength(1);
  });

  it('does not let a dry run consume an idempotency key', async () => {
    const dryRun = await postImport({ csv: cleanCsv, dryRun: true, idempotencyKey: 'migration-2' });
    expect(dryRun.status).toBe(200);

    const applied = await postImport({ csv: cleanCsv, dryRun: false, idempotencyKey: 'migration-2' });
    const body = await readJson<ImportResponse>(applied);

    expect(applied.status).toBe(201);
    expect(body.replayed).toBe(false);
    expect(body.created).toBe(2);
  });
});

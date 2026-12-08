// Hidden acceptance test for briefs/brief-1.md (sort the task list).
// Facilitator-only. Copy into a taskflow checkout's tests/ AFTER the agent has finished,
// run `npx vitest run tests/brief-1.acceptance.test.ts`, then delete it.
// It encodes every requirement in the brief, so a run that "works" but guessed
// differently from the brief fails a named check.
import type { Server } from 'node:http';
import { afterAll, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { createApp } from '../src/server.js';
import { store } from '../src/store/memory.js';

type Task = { id: string; title: string; priority: string; dueDate: string | null; status: string };

const headers = { 'content-type': 'application/json' };
let server: Server;
let base = '';
let projectId = '';
let otherProjectId = '';

function listen(s: Server): Promise<string> {
  return new Promise((resolve, reject) => {
    s.once('error', reject);
    s.listen(0, '127.0.0.1', () => {
      const a = s.address();
      if (a === null || typeof a === 'string') return reject(new Error('no port'));
      resolve(`http://127.0.0.1:${a.port}`);
    });
  });
}

async function post(path: string, body: unknown): Promise<{ id: string }> {
  const r = await fetch(`${base}${path}`, { method: 'POST', headers, body: JSON.stringify(body) });
  return (await r.json()) as { id: string };
}

async function titles(query: string): Promise<string[]> {
  const r = await fetch(`${base}/tasks${query}`);
  expect(r.status).toBe(200);
  return ((await r.json()) as Task[]).map((t) => t.title);
}

beforeAll(async () => {
  server = createApp();
  base = await listen(server);
});

afterAll(async () => {
  await new Promise<void>((res, rej) => server.close((e) => (e === undefined ? res() : rej(e))));
});

beforeEach(async () => {
  store.reset();
  projectId = (await post('/projects', { name: 'Roadmap' })).id;
  otherProjectId = (await post('/projects', { name: 'Other' })).id;
  // Created in this order on purpose: creation order differs from every sort order.
  await post('/tasks', { projectId, title: 'low-late', priority: 'low', dueDate: '2030-03-01' });
  await post('/tasks', { projectId, title: 'normal-none', priority: 'normal' });
  await post('/tasks', { projectId, title: 'high-mid', priority: 'high', dueDate: '2030-02-01' });
  await post('/tasks', { projectId, title: 'normal-early', priority: 'normal', dueDate: '2030-01-01' });
  await post('/tasks', { projectId: otherProjectId, title: 'other-high', priority: 'high' });
});

describe('brief-1 acceptance', () => {
  it('1. no sort parameter keeps creation order', async () => {
    expect(await titles(`?projectId=${projectId}`)).toEqual([
      'low-late',
      'normal-none',
      'high-mid',
      'normal-early',
    ]);
  });

  it('2. sort=priority puts high, then normal, then low', async () => {
    const order = await titles(`?projectId=${projectId}&sort=priority`);
    expect(order[0]).toBe('high-mid');
    expect(order.at(-1)).toBe('low-late');
  });

  it('3. equal priorities keep their creation order (stable tie)', async () => {
    const order = await titles(`?projectId=${projectId}&sort=priority`);
    expect(order.indexOf('normal-none')).toBeLessThan(order.indexOf('normal-early'));
  });

  it('4. sort=dueDate puts soonest first', async () => {
    const order = await titles(`?projectId=${projectId}&sort=dueDate`);
    expect(order.slice(0, 3)).toEqual(['normal-early', 'high-mid', 'low-late']);
  });

  it('5. sort=dueDate puts tasks without a due date last', async () => {
    const order = await titles(`?projectId=${projectId}&sort=dueDate`);
    expect(order.at(-1)).toBe('normal-none');
  });

  it('6. an unknown sort value is a 400 in the standard error shape', async () => {
    const r = await fetch(`${base}/tasks?sort=bogus`);
    expect(r.status).toBe(400);
    const body = (await r.json()) as { error?: { code?: string; message?: string } };
    expect(body.error?.code).toBe('bad_request');
    expect(typeof body.error?.message).toBe('string');
  });

  it('7. sort works together with the projectId filter', async () => {
    const order = await titles(`?projectId=${otherProjectId}&sort=priority`);
    expect(order).toEqual(['other-high']);
  });

  it('8. sort works together with the status filter', async () => {
    const order = await titles(`?projectId=${projectId}&status=todo&sort=priority`);
    expect(order).toHaveLength(4);
    expect(order[0]).toBe('high-mid');
  });
});

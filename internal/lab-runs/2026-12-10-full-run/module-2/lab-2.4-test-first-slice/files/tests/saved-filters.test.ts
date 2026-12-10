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

type Task = { id: string; title: string };
type SavedFilter = { id: string; name: string; criteria: Record<string, string> };

const jsonHeaders = { 'content-type': 'application/json' };

describe('saved filters', () => {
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
    const project = await readJson<{ id: string }>(await post('/projects', { name: 'Roadmap' }));
    projectId = project.id;
  });

  function post(path: string, payload: unknown): Promise<Response> {
    return fetch(`${baseUrl}${path}`, { method: 'POST', headers: jsonHeaders, body: JSON.stringify(payload) });
  }

  async function createTask(title: string): Promise<Task> {
    return readJson<Task>(await post('/tasks', { projectId, title }));
  }

  async function setStatus(taskId: string, status: string): Promise<void> {
    await fetch(`${baseUrl}/tasks/${taskId}`, {
      method: 'PATCH',
      headers: jsonHeaders,
      body: JSON.stringify({ status }),
    });
  }

  async function saveFilter(name: string, criteria: unknown): Promise<Response> {
    return post('/saved-filters', { name, criteria });
  }

  async function titlesFor(filterId: string): Promise<string[]> {
    const response = await fetch(`${baseUrl}/tasks?filter=${encodeURIComponent(filterId)}`);
    expect(response.status).toBe(200);
    const tasks = await readJson<Task[]>(response);
    return tasks.map((task) => task.title).sort();
  }

  it('applies a saved filter to list only the tasks it matches', async () => {
    const inProgress = await createTask('Ship onboarding');
    await setStatus(inProgress.id, 'doing');
    await createTask('Still queued');

    const saved = await saveFilter('In progress', { status: 'doing' });
    expect(saved.status).toBe(201);
    const filter = await readJson<SavedFilter>(saved);
    expect(filter.id).toMatch(/^flt_/);

    expect(await titlesFor(filter.id)).toEqual(['Ship onboarding']);
  });

  it.each([
    ['an unknown filter id', 'filter=flt_missing'],
    ['an empty filter id', 'filter='],
  ])('rejects %s instead of listing every task', async (_label, query) => {
    await createTask('Any task');

    const response = await fetch(`${baseUrl}/tasks?${query}`);

    expect(response.status).toBe(400);
  });

  it.each([['status=todo'], ['projectId=PROJECT']])(
    'rejects a saved filter combined with %s until precedence is decided',
    async (extra) => {
      const filter = await readJson<SavedFilter>(await saveFilter('In progress', { status: 'doing' }));

      const response = await fetch(`${baseUrl}/tasks?filter=${filter.id}&${extra.replace('PROJECT', projectId)}`);

      expect(response.status).toBe(400);
    },
  );

  it.each([
    ['empty criteria', {}],
    ['an unknown criteria key', { status: 'doing', priority: 'high' }],
    ['a status GET /tasks rejects', { status: 'blocked' }],
    ['a project that does not exist', { projectId: 'prj_missing' }],
    ['criteria that are not an object', 'status=doing'],
  ])('rejects saving %s', async (_label, criteria) => {
    const response = await saveFilter('Broken', criteria);

    expect(response.status).toBe(400);
  });

  it('works out its tasks when applied, not when saved, and keeps archived tasks', async () => {
    const filter = await readJson<SavedFilter>(await saveFilter('Queued', { status: 'todo' }));

    const later = await createTask('Added after saving');
    await createTask('Archived but still todo').then((task) =>
      fetch(`${baseUrl}/tasks/${task.id}/archive`, { method: 'POST' }),
    );
    const finished = await createTask('Finished');
    await setStatus(finished.id, 'done');

    expect(await titlesFor(filter.id)).toEqual(['Added after saving', 'Archived but still todo']);

    await setStatus(later.id, 'done');
    expect(await titlesFor(filter.id)).toEqual(['Archived but still todo']);
  });

  it('lists every saved filter in the workspace', async () => {
    await saveFilter('In progress', { status: 'doing' });
    await saveFilter('Roadmap', { projectId });

    const response = await fetch(`${baseUrl}/saved-filters`);
    const filters = await readJson<SavedFilter[]>(response);

    expect(response.status).toBe(200);
    expect(filters.map((filter) => [filter.name, filter.criteria])).toEqual([
      ['In progress', { status: 'doing' }],
      ['Roadmap', { projectId }],
    ]);
  });

  it('rejects a second saved filter with the same name', async () => {
    await saveFilter('In progress', { status: 'doing' });

    const response = await saveFilter('  In progress ', { status: 'todo' });

    expect(response.status).toBe(409);
  });

  it.each([
    ['a blank name', '   '],
    ['a name over 120 characters', 'x'.repeat(121)],
  ])('rejects %s', async (_label, name) => {
    const response = await saveFilter(name, { status: 'doing' });

    expect(response.status).toBe(400);
  });
});

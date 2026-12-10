import type { Server } from 'node:http';
import { afterAll, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { applyTaskPatch, buildTask } from '../src/domain/task.js';
import { createApp } from '../src/server.js';
import { store } from '../src/store/memory.js';

function seedTask(projectId: string, title: string, status: 'todo' | 'doing' | 'done') {
  const task = buildTask({ projectId, title, priority: 'normal', dueDate: null });
  return store.saveTask(status === 'todo' ? task : applyTaskPatch(task, { status }));
}

describe('saved filters', () => {
  beforeEach(() => {
    store.reset();
  });

  it('running a saved filter returns only the tasks its criteria match', () => {
    const roadmap = store.createProject('Roadmap');
    const support = store.createProject('Support');

    const match = seedTask(roadmap.id, 'Draft Q1 plan', 'todo');
    seedTask(roadmap.id, 'Ship onboarding', 'done');
    seedTask(support.id, 'Answer ticket backlog', 'todo');

    const saved = store.createSavedFilter({
      name: 'Roadmap todo',
      criteria: { projectId: roadmap.id, status: 'todo' },
    });

    expect(store.runSavedFilter(saved.id)).toEqual([match]);
  });
});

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

const jsonHeaders = { 'content-type': 'application/json' };

describe('saved filters over HTTP', () => {
  let server: Server;
  let baseUrl = '';

  beforeAll(async () => {
    server = createApp();
    baseUrl = await listen(server);
  });

  afterAll(async () => {
    await new Promise<void>((resolve, reject) => {
      server.close((error) => (error === undefined ? resolve() : reject(error)));
    });
  });

  beforeEach(() => {
    store.reset();
  });

  async function post<T>(path: string, payload: Record<string, unknown>): Promise<T> {
    const response = await fetch(`${baseUrl}${path}`, {
      method: 'POST',
      headers: jsonHeaders,
      body: JSON.stringify(payload),
    });
    return (await response.json()) as T;
  }

  async function createTask(projectId: string, title: string, status: 'todo' | 'done'): Promise<string> {
    const task = await post<{ id: string }>('/tasks', { projectId, title });
    if (status !== 'todo') {
      await fetch(`${baseUrl}/tasks/${task.id}`, {
        method: 'PATCH',
        headers: jsonHeaders,
        body: JSON.stringify({ status }),
      });
    }
    return task.id;
  }

  it('GET /tasks?filter=<id> returns only the tasks the saved filter matches', async () => {
    const roadmap = await post<{ id: string }>('/projects', { name: 'Roadmap' });
    const support = await post<{ id: string }>('/projects', { name: 'Support' });

    const matchId = await createTask(roadmap.id, 'Draft Q1 plan', 'todo');
    await createTask(roadmap.id, 'Ship onboarding', 'done');
    await createTask(support.id, 'Answer ticket backlog', 'todo');

    const saved = await post<{ id: string }>('/saved-filters', {
      name: 'Roadmap todo',
      criteria: { projectId: roadmap.id, status: 'todo' },
    });

    const response = await fetch(`${baseUrl}/tasks?filter=${encodeURIComponent(saved.id)}`);
    const tasks = (await response.json()) as { id: string }[];

    expect(response.status).toBe(200);
    expect(tasks.map((task) => task.id)).toEqual([matchId]);
  });
});

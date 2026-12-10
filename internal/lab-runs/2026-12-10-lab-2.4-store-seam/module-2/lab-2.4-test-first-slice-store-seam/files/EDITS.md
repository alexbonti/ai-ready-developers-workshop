# Edits Claude made in this lab

In order. Each shows the text it replaced and the new text.

## `scratch` (step 010)

Before:

````text
  status?: TaskStatus;
};

````

After:

````text
  status?: TaskStatus;
};

export type SavedFilter = {
  id: string;
  name: string;
  criteria: TaskFilter;
};

````

## `scratch` (step 010)

Before:

````text
  private tasks = new Map<string, Task>();

  reset(): void {
    this.projects.clear();
    this.tasks.clear();
  }
````

After:

````text
  private tasks = new Map<string, Task>();
  private savedFilters = new Map<string, SavedFilter>();

  reset(): void {
    this.projects.clear();
    this.tasks.clear();
    this.savedFilters.clear();
  }
````

## `scratch` (step 010)

Before:

````text
  deleteTask(id: string): boolean {
    return this.tasks.delete(id);
  }
````

After:

````text
  deleteTask(id: string): boolean {
    return this.tasks.delete(id);
  }

  createSavedFilter(input: { name: string; criteria: TaskFilter }): SavedFilter {
    const savedFilter: SavedFilter = {
      id: newId('flt'),
      name: input.name,
      criteria: { ...input.criteria },
    };
    this.savedFilters.set(savedFilter.id, savedFilter);
    return savedFilter;
  }

  // A saved filter stores criteria, not tasks (ADR 0003), so running it
  // re-applies the same matching `GET /tasks` uses.
  runSavedFilter(id: string): Task[] | undefined {
    const savedFilter = this.savedFilters.get(id);
    if (savedFilter === undefined) return undefined;
    return this.listTasks(savedFilter.criteria);
  }
````

## `scratch` (step 011)

Before:

````text
import { beforeEach, describe, expect, it } from 'vitest';
import { applyTaskPatch, buildTask } from '../src/domain/task.js';
import { store } from '../src/store/memory.js';
````

After:

````text
import type { Server } from 'node:http';
import { afterAll, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { applyTaskPatch, buildTask } from '../src/domain/task.js';
import { createApp } from '../src/server.js';
import { store } from '../src/store/memory.js';
````

## `scratch` (step 011)

Before:

````text
    expect(store.runSavedFilter(saved.id)).toEqual([match]);
  });
});

````

After:

````text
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

````

## `scratch` (step 012)

Before:

````text
import { projectRoutes } from './routes/projects.js';
import { taskRoutes } from './routes/tasks.js';
````

After:

````text
import { projectRoutes } from './routes/projects.js';
import { savedFilterRoutes } from './routes/saved-filters.js';
import { taskRoutes } from './routes/tasks.js';
````

## `scratch` (step 012)

Before:

````text
  ...archiveRoutes,
];
````

After:

````text
  ...archiveRoutes,
  ...savedFilterRoutes,
];
````

## `scratch` (step 012)

Before:

````text
    handler: (context) => {
      const projectId = context.query.get('projectId');
````

After:

````text
    handler: (context) => {
      // `filter` runs a saved filter by id instead of ad-hoc criteria.
      const savedFilterId = context.query.get('filter');
      if (savedFilterId !== null) {
        const tasks = store.runSavedFilter(savedFilterId);
        if (tasks === undefined) return notFound('saved filter not found');
        return json(200, tasks);
      }

      const projectId = context.query.get('projectId');
````

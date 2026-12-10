import { buildTasksFromPlan, planImport, type ImportPlan } from '../domain/import.js';
import type { Task } from '../domain/task.js';
import type { Route } from '../http/router.js';
import { badRequest, json } from '../http/respond.js';
import { isRecord, readString } from '../shared/result.js';
import { store } from '../store/memory.js';

type CompletedImport = {
  tasks: Task[];
};

// Replays are recorded per idempotency key for the lifetime of the process.
// The store is reset explicitly by the test suite, so the map is reset too.
const completedImports = new Map<string, CompletedImport>();

export function resetImports(): void {
  completedImports.clear();
}

function invalidPlan(plan: ImportPlan) {
  return json(400, {
    error: {
      code: 'invalid_import',
      message: `import has ${plan.errors.length} invalid row(s)`,
    },
    errors: plan.errors,
  });
}

export const importRoutes: Route[] = [
  {
    method: 'POST',
    path: '/imports',
    handler: (context) => {
      if (!isRecord(context.body)) return badRequest('request body must be a JSON object');

      const projectId = readString(context.body, 'projectId');
      if (projectId === null) return badRequest('projectId is required');
      if (store.findProject(projectId) === undefined) {
        return badRequest(`unknown project: ${projectId}`);
      }

      const csv = readString(context.body, 'csv');
      if (csv === null) return badRequest('csv is required');

      const dryRunValue = context.body.dryRun;
      if (dryRunValue !== undefined && typeof dryRunValue !== 'boolean') {
        return badRequest('dryRun must be a boolean');
      }
      const dryRun = dryRunValue === true;
      const idempotencyKey = readString(context.body, 'idempotencyKey');

      const plan = planImport(csv);
      if (dryRun) {
        return json(200, { dryRun: true, created: 0, replayed: false, plan });
      }
      if (!plan.ok) return invalidPlan(plan);

      if (idempotencyKey !== null) {
        const previous = completedImports.get(idempotencyKey);
        if (previous !== undefined) {
          return json(200, { dryRun: false, created: 0, replayed: true, tasks: previous.tasks });
        }
      }

      const tasks = buildTasksFromPlan(plan, projectId).map((task) => store.saveTask(task));
      if (idempotencyKey !== null) {
        completedImports.set(idempotencyKey, { tasks });
      }

      return json(201, { dryRun: false, created: tasks.length, replayed: false, tasks });
    },
  },
];

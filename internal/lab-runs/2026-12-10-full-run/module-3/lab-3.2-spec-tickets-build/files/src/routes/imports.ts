import { readImport } from '../domain/import.js';
import type { Route } from '../http/router.js';
import { badRequest, json } from '../http/respond.js';
import { isRecord, readString } from '../shared/result.js';
import { store } from '../store/memory.js';

export const importRoutes: Route[] = [
  {
    method: 'POST',
    path: '/imports',
    handler: (context) => {
      if (!isRecord(context.body)) return badRequest('request body must be a JSON object');

      const projectId = readString(context.body, 'projectId');
      if (projectId === null) return badRequest('projectId is required');
      const csv = readString(context.body, 'csv');
      if (csv === null) return badRequest('csv is required');
      const dryRun = context.body.dryRun ?? false;
      if (typeof dryRun !== 'boolean') return badRequest('dryRun must be a boolean');

      // Applies arrive with ticket 07 of the CSV import; until then only dry runs are served.
      if (!dryRun) return badRequest('only dry runs are supported for now');

      if (store.findProject(projectId) === undefined) {
        return badRequest(`unknown project: ${projectId}`);
      }

      const result = readImport(csv);
      if (!result.ok) return badRequest(result.error);

      const { rows, plan } = result.value;
      return json(200, {
        dryRun,
        summary: { rows, valid: plan.length, invalid: 0 },
        plan,
        created: [],
        errors: [],
      });
    },
  },
];

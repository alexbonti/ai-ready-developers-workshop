import { err, ok, readString, type Result } from '../shared/result.js';
import { isTaskStatus, type TaskStatus } from './task.js';

// Criteria choose which tasks `GET /tasks` lists. Saved filters store the
// same shape and go through this parser too (ADR 0003).

export type TaskCriteria = {
  projectId?: string;
  status?: TaskStatus;
};

export const CRITERIA_KEYS: readonly string[] = ['projectId', 'status'];

export function parseTaskCriteria(source: Record<string, unknown>): Result<TaskCriteria> {
  const criteria: TaskCriteria = {};

  if (source.projectId !== undefined) {
    const projectId = readString(source, 'projectId');
    if (projectId === null) return err('projectId must be a string');
    criteria.projectId = projectId;
  }

  if (source.status !== undefined) {
    const status = readString(source, 'status');
    if (status === null || !isTaskStatus(status)) return err('status must be one of todo, doing, done');
    criteria.status = status;
  }

  return ok(criteria);
}

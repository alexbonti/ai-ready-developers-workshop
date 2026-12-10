import { isIsoDate } from './date.js';
import {
  MAX_TITLE_LENGTH,
  TASK_PRIORITIES,
  buildTask,
  isTaskPriority,
  type Task,
  type TaskPriority,
} from './task.js';

export type ImportRow = {
  line: number;
  title: string;
  priority: TaskPriority;
  dueDate: string | null;
};

export type ImportError = {
  line: number;
  message: string;
};

export type ImportPlan = {
  rows: ImportRow[];
  errors: ImportError[];
  ok: boolean;
};

const EXPECTED_HEADER = ['title', 'priority', 'dueDate'];

function cell(row: string[], index: number): string {
  return (row[index] ?? '').trim();
}

// Parser for the subset of CSV the imports use: commas separate fields,
// double quotes protect commas and newlines inside a field, and a doubled
// quote inside a quoted field is a literal quote.
export function parseCsv(text: string): string[][] {
  const rows: string[][] = [];
  let row: string[] = [];
  let field = '';
  let quoted = false;
  let index = 0;

  while (index < text.length) {
    const character = text[index] ?? '';
    if (quoted) {
      if (character === '"') {
        if (text[index + 1] === '"') {
          field += '"';
          index += 2;
          continue;
        }
        quoted = false;
        index += 1;
        continue;
      }
      field += character;
      index += 1;
      continue;
    }
    if (character === '"') {
      quoted = true;
      index += 1;
      continue;
    }
    if (character === ',') {
      row.push(field);
      field = '';
      index += 1;
      continue;
    }
    if (character === '\r') {
      index += 1;
      continue;
    }
    if (character === '\n') {
      row.push(field);
      rows.push(row);
      row = [];
      field = '';
      index += 1;
      continue;
    }
    field += character;
    index += 1;
  }

  if (field.length > 0 || row.length > 0) {
    row.push(field);
    rows.push(row);
  }

  return rows.filter((entry) => entry.length > 1 || (entry[0] ?? '').trim() !== '');
}

// Every row is validated before anything is written. Validation collects each
// problem with the source line number, so a single response can explain the
// whole file instead of stopping at the first mistake.
export function planImport(csv: string): ImportPlan {
  const errors: ImportError[] = [];
  const rows: ImportRow[] = [];
  const parsed = parseCsv(csv);

  if (parsed.length === 0) {
    errors.push({ line: 1, message: 'csv is empty' });
    return { rows, errors, ok: false };
  }

  const header = parsed[0] ?? [];
  const normalizedHeader = header.map((value) => value.trim().toLowerCase());
  const expectedHeader = EXPECTED_HEADER.map((name) => name.toLowerCase());
  const headerMatches =
    normalizedHeader.length === expectedHeader.length &&
    expectedHeader.every((name, index) => normalizedHeader[index] === name);

  if (!headerMatches) {
    errors.push({ line: 1, message: `header must be ${EXPECTED_HEADER.join(',')}` });
    return { rows, errors, ok: false };
  }

  for (let index = 1; index < parsed.length; index += 1) {
    const row = parsed[index] ?? [];
    const line = index + 1;
    const title = cell(row, 0);
    const rawPriority = cell(row, 1).toLowerCase();
    const rawDueDate = cell(row, 2);
    const rowErrors: string[] = [];

    if (title.length === 0) rowErrors.push('title is required');
    if (title.length > MAX_TITLE_LENGTH) {
      rowErrors.push(`title must be at most ${MAX_TITLE_LENGTH} characters`);
    }

    const priority: TaskPriority | null =
      rawPriority.length === 0 ? 'normal' : isTaskPriority(rawPriority) ? rawPriority : null;
    if (priority === null) {
      rowErrors.push(`priority must be one of ${TASK_PRIORITIES.join(', ')}`);
    }

    if (rawDueDate.length > 0 && !isIsoDate(rawDueDate)) {
      rowErrors.push('dueDate must be a YYYY-MM-DD date');
    }

    if (rowErrors.length > 0) {
      for (const message of rowErrors) errors.push({ line, message });
      continue;
    }

    if (priority !== null) {
      rows.push({ line, title, priority, dueDate: rawDueDate.length === 0 ? null : rawDueDate });
    }
  }

  return { rows, errors, ok: errors.length === 0 };
}

export function buildTasksFromPlan(plan: ImportPlan, projectId: string): Task[] {
  return plan.rows.map((row) =>
    buildTask({
      projectId,
      title: row.title,
      priority: row.priority,
      dueDate: row.dueDate,
    }),
  );
}

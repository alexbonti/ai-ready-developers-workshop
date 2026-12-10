import { isTaskPriority, type TaskPriority } from './task.js';
import { err, ok, type Result } from '../shared/result.js';

// Reads an import file into its plan. Pure: no store, no HTTP. A failure is a
// request-level problem with the whole file.

export type PlanEntry = {
  line: number;
  title: string;
  priority: TaskPriority;
  dueDate: string | null;
};

export type ImportResult = {
  rows: number;
  plan: PlanEntry[];
};

const COLUMNS = ['title', 'priority', 'dueDate'] as const;
type Column = (typeof COLUMNS)[number];

function isColumn(value: string): value is Column {
  return COLUMNS.some((column) => column === value);
}

function readHeader(line: string): Column[] | null {
  const names = line.split(',');
  const columns = names.filter(isColumn);
  if (names.length !== COLUMNS.length || columns.length !== names.length) return null;
  if (new Set(columns).size !== COLUMNS.length) return null;
  return columns;
}

function planRow(line: number, cells: string[], columns: Column[]): PlanEntry {
  const cell = (column: Column): string => cells[columns.indexOf(column)] ?? '';
  const priority = cell('priority');
  const dueDate = cell('dueDate');
  return {
    line,
    title: cell('title').trim(),
    priority: isTaskPriority(priority) ? priority : 'normal',
    dueDate: dueDate === '' ? null : dueDate,
  };
}

export function readImport(csv: string): Result<ImportResult> {
  const [headerLine = '', ...dataLines] = csv.split('\n');
  const columns = readHeader(headerLine);
  if (columns === null) return err('header must be exactly title, priority, dueDate');

  const plan: PlanEntry[] = [];
  dataLines.forEach((text, index) => {
    if (text.trim().length === 0) return;
    plan.push(planRow(index + 2, text.split(','), columns));
  });
  if (plan.length === 0) return err('csv has no data rows');

  return ok({ rows: plan.length, plan });
}

import { DatabaseSync } from "node:sqlite";

type Row = Record<string, unknown>;

function makeStatement(db: DatabaseSync, sql: string, args: unknown[] = []) {
  return {
    bind(...newArgs: unknown[]) {
      return makeStatement(db, sql, newArgs);
    },
    first<T extends Row = Row>(): Promise<T | null> {
      // eslint-disable-next-line @typescript-eslint/no-explicit-any
      const row = (db.prepare(sql) as any).get(...args) as T | undefined;
      return Promise.resolve(row ?? null);
    },
    all<T extends Row = Row>(): Promise<{ results: T[] }> {
      // eslint-disable-next-line @typescript-eslint/no-explicit-any
      const rows = (db.prepare(sql) as any).all(...args) as T[];
      return Promise.resolve({ results: rows });
    },
    run(): Promise<{ meta: { changes: number } }> {
      // eslint-disable-next-line @typescript-eslint/no-explicit-any
      const info = (db.prepare(sql) as any).run(...args) as { changes: number };
      return Promise.resolve({ meta: { changes: info.changes } });
    },
  };
}

// Returns an object that matches D1Database's interface at runtime
// eslint-disable-next-line @typescript-eslint/no-explicit-any
export function createD1Adapter(db: DatabaseSync): any {
  return {
    prepare(sql: string) {
      return makeStatement(db, sql);
    },
    dump: () => Promise.resolve(new ArrayBuffer(0)),
    batch: () => Promise.resolve([]),
    exec: () => Promise.resolve({ count: 0, duration: 0 }),
  };
}

import { DatabaseSync } from "node:sqlite";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { mkdirSync } from "node:fs";
import { serve } from "@hono/node-server";
import { Hono } from "hono";
import { createD1Adapter } from "./d1-node.js";
import { runMigrations } from "./migrate.js";
import gyms from "./routes/gyms.js";
import routes from "./routes/routes.js";
import climbs from "./routes/climbs.js";

const __dirname = dirname(fileURLToPath(import.meta.url));
const dbPath = process.env.DB_PATH ?? join(__dirname, "../../data/saka.db");
const migrationsDir = join(__dirname, "../migrations");

mkdirSync(dirname(dbPath), { recursive: true });

const sqlite = new DatabaseSync(dbPath);
sqlite.exec("PRAGMA journal_mode = WAL");
sqlite.exec("PRAGMA foreign_keys = ON");

runMigrations(sqlite, migrationsDir);

const db = createD1Adapter(sqlite);

// eslint-disable-next-line @typescript-eslint/no-explicit-any
const app = new Hono<{ Bindings: any }>();

app.use("*", async (c, next) => {
  c.env.DB = db;
  await next();
});

app.route("/api/gyms", gyms);
app.route("/api/routes", routes);
app.route("/api/climbs", climbs);

const port = Number(process.env.PORT ?? 8000);
console.log(`Server running on http://0.0.0.0:${port}`);

serve({ fetch: app.fetch, port, hostname: "0.0.0.0" });

import { Hono } from "hono";
import type { Env } from "../index";

const app = new Hono<{ Bindings: Env }>();

app.get("/", async (c) => {
  const routeId = c.req.query("route_id");
  const status = c.req.query("status");
  const limit = Number(c.req.query("limit") ?? 100);
  const offset = Number(c.req.query("offset") ?? 0);

  let query = "SELECT * FROM climbs WHERE 1=1";
  const bindings: (string | number)[] = [];

  if (routeId) {
    query += " AND route_id = ?";
    bindings.push(Number(routeId));
  }
  if (status) {
    query += " AND status = ?";
    bindings.push(status);
  }
  query += " ORDER BY climbed_at DESC LIMIT ? OFFSET ?";
  bindings.push(limit, offset);

  const { results } = await c.env.DB.prepare(query)
    .bind(...bindings)
    .all();

  return c.json(results);
});

app.post("/", async (c) => {
  const body = await c.req.json<{
    route_id: number;
    status: "topped" | "flashed";
    notes?: string | null;
    climbed_at?: string | null;
  }>();

  if (!body.route_id || !body.status) {
    return c.json({ error: "route_id and status are required" }, 400);
  }

  const climb = await c.env.DB.prepare(
    `INSERT INTO climbs (route_id, status, notes, climbed_at)
     VALUES (?, ?, ?, ?)
     RETURNING *`
  )
    .bind(
      body.route_id,
      body.status,
      body.notes ?? null,
      body.climbed_at ?? new Date().toISOString()
    )
    .first();

  return c.json(climb, 201);
});

// /recent must be registered before /:id so "recent" isn't treated as an id
app.get("/recent", async (c) => {
  const limit = Number(c.req.query("limit") ?? 10);

  const { results } = await c.env.DB.prepare(
    `SELECT
       c.id, c.route_id, c.status, c.notes, c.climbed_at, c.created_at,
       r.name as route_name,
       r.difficulty as route_difficulty,
       g.name as gym_name
     FROM climbs c
     JOIN routes r ON c.route_id = r.id
     JOIN gyms g ON r.gym_id = g.id
     ORDER BY c.climbed_at DESC
     LIMIT ?`
  )
    .bind(limit)
    .all();

  return c.json(results);
});

app.get("/:id", async (c) => {
  const id = Number(c.req.param("id"));
  const climb = await c.env.DB.prepare("SELECT * FROM climbs WHERE id = ?")
    .bind(id)
    .first();

  if (!climb) return c.json({ error: "Climb not found" }, 404);
  return c.json(climb);
});

app.patch("/:id", async (c) => {
  const id = Number(c.req.param("id"));
  const body = await c.req.json<{
    status?: "topped" | "flashed";
    notes?: string | null;
    climbed_at?: string | null;
  }>();

  const existing = await c.env.DB.prepare("SELECT * FROM climbs WHERE id = ?")
    .bind(id)
    .first<Record<string, unknown>>();

  if (!existing) return c.json({ error: "Climb not found" }, 404);

  const updated = await c.env.DB.prepare(
    `UPDATE climbs
     SET status = ?, notes = ?, climbed_at = ?
     WHERE id = ?
     RETURNING *`
  )
    .bind(
      body.status ?? existing.status,
      "notes" in body ? body.notes : existing.notes,
      body.climbed_at ?? existing.climbed_at,
      id
    )
    .first();

  return c.json(updated);
});

app.delete("/:id", async (c) => {
  const id = Number(c.req.param("id"));
  const { meta } = await c.env.DB.prepare("DELETE FROM climbs WHERE id = ?")
    .bind(id)
    .run();

  if (meta.changes === 0) return c.json({ error: "Climb not found" }, 404);

  return new Response(null, { status: 204 });
});

export default app;

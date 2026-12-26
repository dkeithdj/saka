import { Hono } from "hono";
import type { Env } from "../index";

const app = new Hono<{ Bindings: Env }>();

app.get("/", async (c) => {
  const gymId = c.req.query("gym_id");

  const { results } = gymId
    ? await c.env.DB.prepare(
        "SELECT * FROM routes WHERE gym_id = ? ORDER BY created_at DESC"
      )
        .bind(Number(gymId))
        .all()
    : await c.env.DB.prepare(
        "SELECT * FROM routes ORDER BY created_at DESC"
      ).all();

  return c.json(results);
});

app.post("/", async (c) => {
  const body = await c.req.json<{
    gym_id: number;
    name: string;
    difficulty: string;
    photo_url?: string | null;
    notes?: string | null;
  }>();

  if (!body.gym_id || !body.name || !body.difficulty) {
    return c.json({ error: "gym_id, name, and difficulty are required" }, 400);
  }

  const route = await c.env.DB.prepare(
    "INSERT INTO routes (gym_id, name, difficulty, photo_url, notes) VALUES (?, ?, ?, ?, ?) RETURNING *"
  )
    .bind(
      body.gym_id,
      body.name,
      body.difficulty,
      body.photo_url ?? null,
      body.notes ?? null
    )
    .first();

  return c.json(route, 201);
});

app.get("/:id", async (c) => {
  const id = Number(c.req.param("id"));
  const route = await c.env.DB.prepare("SELECT * FROM routes WHERE id = ?")
    .bind(id)
    .first();

  if (!route) return c.json({ error: "Route not found" }, 404);

  const stats = await c.env.DB.prepare(
    `SELECT
       COUNT(*) as climb_count,
       MAX(CASE WHEN status = 'flashed' THEN 1 ELSE 0 END) as is_flashed,
       MAX(CASE WHEN status IN ('topped', 'flashed') THEN 1 ELSE 0 END) as is_topped
     FROM climbs WHERE route_id = ?`
  )
    .bind(id)
    .first<{ climb_count: number; is_flashed: number; is_topped: number }>();

  return c.json({
    ...route,
    climb_count: stats?.climb_count ?? 0,
    is_flashed: (stats?.is_flashed ?? 0) === 1,
    is_topped: (stats?.is_topped ?? 0) === 1,
  });
});

app.patch("/:id", async (c) => {
  const id = Number(c.req.param("id"));
  const body = await c.req.json<{
    name?: string;
    difficulty?: string;
    photo_url?: string | null;
    notes?: string | null;
  }>();

  const existing = await c.env.DB.prepare("SELECT * FROM routes WHERE id = ?")
    .bind(id)
    .first<Record<string, unknown>>();

  if (!existing) return c.json({ error: "Route not found" }, 404);

  const updated = await c.env.DB.prepare(
    `UPDATE routes
     SET name = ?, difficulty = ?, photo_url = ?, notes = ?
     WHERE id = ?
     RETURNING *`
  )
    .bind(
      body.name ?? existing.name,
      body.difficulty ?? existing.difficulty,
      "photo_url" in body ? body.photo_url : existing.photo_url,
      "notes" in body ? body.notes : existing.notes,
      id
    )
    .first();

  return c.json(updated);
});

app.delete("/:id", async (c) => {
  const id = Number(c.req.param("id"));
  const { meta } = await c.env.DB.prepare("DELETE FROM routes WHERE id = ?")
    .bind(id)
    .run();

  if (meta.changes === 0) return c.json({ error: "Route not found" }, 404);

  return new Response(null, { status: 204 });
});

export default app;

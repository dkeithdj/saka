import { Hono } from "hono";
import type { Env } from "../index";

const app = new Hono<{ Bindings: Env }>();

app.get("/", async (c) => {
  const { results } = await c.env.DB.prepare(
    "SELECT * FROM gyms ORDER BY name"
  ).all();
  return c.json(results);
});

app.post("/", async (c) => {
  const body = await c.req.json<{
    name: string;
    location?: string | null;
    grading_system?: string;
    grades?: string | null;
  }>();

  if (!body.name) return c.json({ error: "name is required" }, 400);

  const gym = await c.env.DB.prepare(
    "INSERT INTO gyms (name, location, grading_system, grades) VALUES (?, ?, ?, ?) RETURNING *"
  )
    .bind(
      body.name,
      body.location ?? null,
      body.grading_system ?? "v-scale",
      body.grades ?? null
    )
    .first();

  return c.json(gym, 201);
});

app.get("/:id", async (c) => {
  const id = Number(c.req.param("id"));
  const gym = await c.env.DB.prepare("SELECT * FROM gyms WHERE id = ?")
    .bind(id)
    .first();

  if (!gym) return c.json({ error: "Gym not found" }, 404);

  const countRow = await c.env.DB.prepare(
    "SELECT COUNT(*) as route_count FROM routes WHERE gym_id = ?"
  )
    .bind(id)
    .first<{ route_count: number }>();

  return c.json({ ...gym, route_count: countRow?.route_count ?? 0 });
});

app.patch("/:id", async (c) => {
  const id = Number(c.req.param("id"));
  const body = await c.req.json<{
    name?: string;
    location?: string | null;
    grading_system?: string;
    grades?: string | null;
  }>();

  const existing = await c.env.DB.prepare("SELECT * FROM gyms WHERE id = ?")
    .bind(id)
    .first<Record<string, unknown>>();

  if (!existing) return c.json({ error: "Gym not found" }, 404);

  const updated = await c.env.DB.prepare(
    `UPDATE gyms
     SET name = ?, location = ?, grading_system = ?, grades = ?
     WHERE id = ?
     RETURNING *`
  )
    .bind(
      body.name ?? existing.name,
      "location" in body ? body.location : existing.location,
      body.grading_system ?? existing.grading_system,
      "grades" in body ? body.grades : existing.grades,
      id
    )
    .first();

  return c.json(updated);
});

app.delete("/:id", async (c) => {
  const id = Number(c.req.param("id"));
  const { meta } = await c.env.DB.prepare("DELETE FROM gyms WHERE id = ?")
    .bind(id)
    .run();

  if (meta.changes === 0) return c.json({ error: "Gym not found" }, 404);

  return new Response(null, { status: 204 });
});

export default app;

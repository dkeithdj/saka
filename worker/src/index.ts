import { Hono } from "hono";
import { cors } from "hono/cors";
import gyms from "./routes/gyms";
import routes from "./routes/routes";
import climbs from "./routes/climbs";

export type Env = {
  DB: D1Database;
};

const app = new Hono<{ Bindings: Env }>();

app.use("*", cors());

app.route("/api/gyms", gyms);
app.route("/api/routes", routes);
app.route("/api/climbs", climbs);

export default app;

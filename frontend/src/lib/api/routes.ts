import { get, post, patch, del } from "./client";
import type { Route, RouteCreate, RouteUpdate, RouteWithStats } from "../types";

/**
 * Get all routes, optionally filtered by gym.
 */
export async function getRoutes(gymId?: number): Promise<Route[]> {
  const params = gymId ? `?gym_id=${gymId}` : "";
  return get<Route[]>(`/routes${params}`);
}

/**
 * Get a single route with climb statistics.
 */
export async function getRoute(routeId: number): Promise<RouteWithStats> {
  return get<RouteWithStats>(`/routes/${routeId}`);
}

/**
 * Create a new route.
 */
export async function createRoute(data: RouteCreate): Promise<Route> {
  return post<Route>("/routes", data);
}

/**
 * Update an existing route.
 */
export async function updateRoute(
  routeId: number,
  data: RouteUpdate
): Promise<Route> {
  return patch<Route>(`/routes/${routeId}`, data);
}

/**
 * Delete a route.
 */
export async function deleteRoute(routeId: number): Promise<void> {
  return del(`/routes/${routeId}`);
}

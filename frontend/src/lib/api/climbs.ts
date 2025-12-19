/**
 * API functions for climb operations.
 */

import { del, get, patch, post } from "./client";
import type { Climb, ClimbCreate, ClimbUpdate, ClimbWithRoute } from "../types";

/**
 * Get all climbs with optional filtering.
 */
export async function getClimbs(params?: {
  route_id?: number;
  status?: string;
  limit?: number;
  offset?: number;
}): Promise<Climb[]> {
  const searchParams = new URLSearchParams();
  if (params?.route_id) searchParams.set("route_id", String(params.route_id));
  if (params?.status) searchParams.set("status", params.status);
  if (params?.limit) searchParams.set("limit", String(params.limit));
  if (params?.offset) searchParams.set("offset", String(params.offset));

  const query = searchParams.toString();
  return get<Climb[]>(`/climbs${query ? `?${query}` : ""}`);
}

/**
 * Get recent climbs with route details.
 */
export async function getRecentClimbs(limit = 10): Promise<ClimbWithRoute[]> {
  return get<ClimbWithRoute[]>(`/climbs/recent?limit=${limit}`);
}

/**
 * Get a specific climb by ID.
 */
export async function getClimb(climbId: number): Promise<Climb> {
  return get<Climb>(`/climbs/${climbId}`);
}

/**
 * Log a new climb.
 */
export async function createClimb(data: ClimbCreate): Promise<Climb> {
  return post<Climb>("/climbs", data);
}

/**
 * Update an existing climb.
 */
export async function updateClimb(
  climbId: number,
  data: ClimbUpdate
): Promise<Climb> {
  return patch<Climb>(`/climbs/${climbId}`, data);
}

/**
 * Delete a climb.
 */
export async function deleteClimb(climbId: number): Promise<void> {
  return del(`/climbs/${climbId}`);
}

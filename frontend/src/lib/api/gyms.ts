/**
 * API module for gym operations.
 */

import { get, post, patch, del } from "./client";
import type { Gym, GymCreate, GymUpdate, GymWithRoutes } from "../types";

/**
 * Get all gyms.
 */
export async function getGyms(): Promise<Gym[]> {
  return get<Gym[]>("/gyms");
}

/**
 * Get a gym by ID with route count.
 */
export async function getGym(id: number): Promise<GymWithRoutes> {
  return get<GymWithRoutes>(`/gyms/${id}`);
}

/**
 * Create a new gym.
 */
export async function createGym(data: GymCreate): Promise<Gym> {
  return post<Gym>("/gyms", data);
}

/**
 * Update an existing gym.
 */
export async function updateGym(id: number, data: GymUpdate): Promise<Gym> {
  return patch<Gym>(`/gyms/${id}`, data);
}

/**
 * Delete a gym.
 */
export async function deleteGym(id: number): Promise<void> {
  return del(`/gyms/${id}`);
}

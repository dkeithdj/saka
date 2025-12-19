/**
 * TypeScript types matching backend Pydantic schemas.
 */

// Climb status enum matching backend
export type ClimbStatus = "topped" | "flashed";

// Gym types
export interface Gym {
  id: number;
  name: string;
  location: string | null;
  grading_system: string;
  grades: string | null;
  created_at: string;
}

export interface GymCreate {
  name: string;
  location?: string | null;
  grading_system?: string;
  grades?: string | null;
}

export interface GymUpdate {
  name?: string | null;
  location?: string | null;
  grading_system?: string | null;
  grades?: string | null;
}

export interface GymWithRoutes extends Gym {
  route_count: number;
}

// Route types
export interface Route {
  id: number;
  gym_id: number;
  name: string;
  difficulty: string;
  photo_url: string | null;
  notes: string | null;
  created_at: string;
}

export interface RouteCreate {
  gym_id: number;
  name: string;
  difficulty: string;
  photo_url?: string | null;
  notes?: string | null;
}

export interface RouteUpdate {
  name?: string | null;
  difficulty?: string | null;
  photo_url?: string | null;
  notes?: string | null;
}

export interface RouteWithStats extends Route {
  climb_count: number;
  is_flashed: boolean;
  is_topped: boolean;
}

// Climb types
export interface Climb {
  id: number;
  route_id: number;
  status: ClimbStatus;
  notes: string | null;
  climbed_at: string;
  created_at: string;
}

export interface ClimbCreate {
  route_id: number;
  status: ClimbStatus;
  notes?: string | null;
  climbed_at?: string | null;
}

export interface ClimbUpdate {
  status?: ClimbStatus | null;
  notes?: string | null;
  climbed_at?: string | null;
}

export interface ClimbWithRoute extends Climb {
  route_name: string;
  route_difficulty: string;
  gym_name: string;
}

// API response types
export interface HealthResponse {
  status: string;
}

export interface ApiError {
  detail: string;
}

<script lang="ts">
  import type { Gym, GymWithRoutes } from "../types";

  type Props = {
    gym: Gym | GymWithRoutes;
    onclick?: () => void;
  };

  let { gym, onclick }: Props = $props();

  function hasRouteCount(g: Gym | GymWithRoutes): g is GymWithRoutes {
    return "route_count" in g;
  }
</script>

<button class="gym-card" onclick={onclick} type="button">
  <div class="gym-header">
    <h3 class="gym-name">{gym.name}</h3>
    {#if gym.location}
      <span class="gym-location">{gym.location}</span>
    {/if}
  </div>

  <div class="gym-info">
    <span class="grading-system">{gym.grading_system}</span>
    {#if hasRouteCount(gym)}
      <span class="route-count">
        {gym.route_count} {gym.route_count === 1 ? "route" : "routes"}
      </span>
    {/if}
  </div>
</button>

<style>
  .gym-card {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    padding: 1rem;
    background: var(--card-bg, #1a1a2e);
    border: 1px solid var(--card-border, #2a2a4a);
    border-radius: 8px;
    cursor: pointer;
    transition: all 0.2s ease;
    text-align: left;
    width: 100%;
    font-family: inherit;
    color: inherit;
  }

  .gym-card:hover {
    border-color: var(--primary, #646cff);
    transform: translateY(-2px);
  }

  .gym-header {
    display: flex;
    flex-direction: column;
    gap: 0.25rem;
  }

  .gym-name {
    margin: 0;
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--text-primary, #fff);
  }

  .gym-location {
    font-size: 0.85rem;
    color: var(--text-secondary, #888);
  }

  .gym-info {
    display: flex;
    align-items: center;
    gap: 1rem;
    font-size: 0.85rem;
  }

  .grading-system {
    padding: 0.25rem 0.5rem;
    background: var(--badge-bg, #2a2a4a);
    border-radius: 4px;
    color: var(--text-secondary, #aaa);
  }

  .route-count {
    color: var(--text-secondary, #888);
  }
</style>

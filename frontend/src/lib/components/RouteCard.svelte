<script lang="ts">
  import type { Route, RouteWithStats } from "../types";

  interface Props {
    route: Route | RouteWithStats;
    onclick?: () => void;
  }

  let { route, onclick }: Props = $props();

  // Type guard to check if route has stats
  function hasStats(r: Route | RouteWithStats): r is RouteWithStats {
    return "climb_count" in r;
  }
</script>

<button class="route-card" onclick={onclick} type="button">
  <div class="route-header">
    <span class="route-name">{route.name}</span>
    <span class="route-difficulty">{route.difficulty}</span>
  </div>

  {#if hasStats(route)}
    <div class="route-stats">
      {#if route.is_flashed}
        <span class="badge flashed">⚡ Flashed</span>
      {:else if route.is_topped}
        <span class="badge topped">✓ Topped</span>
      {/if}
      {#if route.climb_count > 0}
        <span class="climb-count">{route.climb_count} attempt{route.climb_count !== 1 ? "s" : ""}</span>
      {/if}
    </div>
  {/if}

  {#if route.notes}
    <p class="route-notes">{route.notes}</p>
  {/if}

  {#if route.photo_url}
    <div class="route-photo">
      <img src={route.photo_url} alt={route.name} />
    </div>
  {/if}
</button>

<style>
  .route-card {
    background: #2a2a2a;
    border: 1px solid #3a3a3a;
    border-radius: 8px;
    padding: 1rem;
    text-align: left;
    cursor: pointer;
    transition: border-color 0.2s, background-color 0.2s;
    width: 100%;
    font-family: inherit;
    color: inherit;
  }

  .route-card:hover {
    border-color: #646cff;
    background: #333;
  }

  .route-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.5rem;
  }

  .route-name {
    font-weight: 600;
    font-size: 1.1rem;
  }

  .route-difficulty {
    background: #646cff;
    color: white;
    padding: 0.25rem 0.5rem;
    border-radius: 4px;
    font-size: 0.85rem;
    font-weight: 600;
  }

  .route-stats {
    display: flex;
    gap: 0.5rem;
    align-items: center;
    margin-bottom: 0.5rem;
  }

  .badge {
    padding: 0.2rem 0.5rem;
    border-radius: 4px;
    font-size: 0.75rem;
    font-weight: 600;
  }

  .badge.flashed {
    background: #ffd700;
    color: #000;
  }

  .badge.topped {
    background: #51cf66;
    color: #000;
  }

  .climb-count {
    color: #888;
    font-size: 0.85rem;
  }

  .route-notes {
    color: #aaa;
    font-size: 0.9rem;
    margin: 0.5rem 0;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }

  .route-photo {
    margin-top: 0.5rem;
    border-radius: 4px;
    overflow: hidden;
  }

  .route-photo img {
    width: 100%;
    height: 120px;
    object-fit: cover;
  }
</style>

<script lang="ts">
  import type { ClimbWithRoute } from "../types";

  interface Props {
    climb: ClimbWithRoute;
    onEdit?: (climb: ClimbWithRoute) => void;
    onDelete?: (id: number) => void;
  }

  let { climb, onEdit, onDelete }: Props = $props();

  function formatDate(dateStr: string): string {
    return new Date(dateStr).toLocaleDateString(undefined, {
      year: "numeric",
      month: "short",
      day: "numeric",
    });
  }
</script>

<div class="climb-card">
  <div class="climb-header">
    <span class="status" class:flashed={climb.status === "flashed"}>
      {climb.status === "flashed" ? "⚡ Flashed" : "✓ Topped"}
    </span>
    <span class="date">{formatDate(climb.climbed_at)}</span>
  </div>

  <div class="climb-details">
    <h3 class="route-name">{climb.route_name}</h3>
    <div class="meta">
      <span class="difficulty">{climb.route_difficulty}</span>
      <span class="gym">{climb.gym_name}</span>
    </div>
  </div>

  {#if climb.notes}
    <p class="notes">{climb.notes}</p>
  {/if}

  <div class="actions">
    {#if onEdit}
      <button class="edit-btn" onclick={() => onEdit(climb)}> Edit </button>
    {/if}
    {#if onDelete}
      <button class="delete-btn" onclick={() => onDelete(climb.id)}>
        Delete
      </button>
    {/if}
  </div>
</div>

<style>
  .climb-card {
    background: var(--card-bg, #1a1a2e);
    border-radius: 8px;
    padding: 1rem;
    margin-bottom: 0.75rem;
    border: 1px solid var(--border-color, #333);
  }

  .climb-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.5rem;
  }

  .status {
    font-size: 0.85rem;
    font-weight: 600;
    padding: 0.25rem 0.5rem;
    border-radius: 4px;
    background: var(--topped-bg, #2d5a3d);
    color: var(--topped-color, #6bcf8a);
  }

  .status.flashed {
    background: var(--flashed-bg, #5a4a2d);
    color: var(--flashed-color, #ffd700);
  }

  .date {
    font-size: 0.8rem;
    color: var(--text-muted, #888);
  }

  .climb-details {
    margin-bottom: 0.5rem;
  }

  .route-name {
    margin: 0 0 0.25rem 0;
    font-size: 1.1rem;
    color: var(--text-primary, #fff);
  }

  .meta {
    display: flex;
    gap: 0.75rem;
    font-size: 0.85rem;
  }

  .difficulty {
    font-weight: 600;
    color: var(--accent-color, #646cff);
  }

  .gym {
    color: var(--text-muted, #888);
  }

  .notes {
    font-size: 0.85rem;
    color: var(--text-secondary, #aaa);
    margin: 0.5rem 0 0 0;
    font-style: italic;
  }

  .actions {
    display: flex;
    gap: 0.5rem;
    margin-top: 0.75rem;
  }

  .edit-btn,
  .delete-btn {
    padding: 0.25rem 0.5rem;
    font-size: 0.75rem;
    background: transparent;
    border: 1px solid;
    border-radius: 4px;
    cursor: pointer;
    transition: all 0.2s;
  }

  .edit-btn {
    border-color: var(--accent-color, #646cff);
    color: var(--accent-color, #646cff);
  }

  .edit-btn:hover {
    background: var(--accent-color, #646cff);
    color: #fff;
  }

  .delete-btn {
    border-color: var(--danger-color, #ff6b6b);
    color: var(--danger-color, #ff6b6b);
  }

  .delete-btn:hover {
    background: var(--danger-color, #ff6b6b);
    color: #fff;
  }
</style>

<script lang="ts">
  import { createClimb } from "../api/climbs";
  import type { ClimbStatus, RouteWithStats } from "../types";

  interface Props {
    route: RouteWithStats;
    onClose: () => void;
    onSuccess: () => void;
  }

  let { route, onClose, onSuccess }: Props = $props();

  let status: ClimbStatus = $state("topped");
  let notes: string = $state("");
  let loading: boolean = $state(false);
  let error: string = $state("");

  async function handleSubmit(e: Event) {
    e.preventDefault();
    loading = true;
    error = "";

    try {
      await createClimb({
        route_id: route.id,
        status,
        notes: notes.trim() || null,
      });
      onSuccess();
    } catch (err) {
      error = err instanceof Error ? err.message : "Failed to log climb";
    } finally {
      loading = false;
    }
  }

  function handleBackdropClick(e: MouseEvent) {
    if (e.target === e.currentTarget) {
      onClose();
    }
  }
</script>

<!-- svelte-ignore a11y_no_noninteractive_element_interactions -->
<div
  class="modal-backdrop"
  onclick={handleBackdropClick}
  onkeydown={(e) => e.key === "Escape" && onClose()}
  role="dialog"
  aria-modal="true"
  aria-labelledby="modal-title"
  tabindex="-1"
>
  <div class="modal">
    <header class="modal-header">
      <h2 id="modal-title">Log Climb</h2>
      <button class="close-btn" onclick={onClose} aria-label="Close">×</button>
    </header>

    <div class="route-info">
      <span class="route-name">{route.name}</span>
      <span class="route-difficulty">{route.difficulty}</span>
    </div>

    <form onsubmit={handleSubmit}>
      <fieldset class="form-group">
        <legend>How did it go?</legend>
        <div class="status-buttons">
          <button
            type="button"
            class="status-btn"
            class:selected={status === "topped"}
            onclick={() => (status = "topped")}
          >
            <span class="status-icon">✓</span>
            <span class="status-label">Topped</span>
            <span class="status-desc">Completed the route</span>
          </button>
          <button
            type="button"
            class="status-btn"
            class:selected={status === "flashed"}
            onclick={() => (status = "flashed")}
          >
            <span class="status-icon">⚡</span>
            <span class="status-label">Flashed</span>
            <span class="status-desc">First try success!</span>
          </button>
        </div>
      </fieldset>

      <div class="form-group">
        <label for="notes">Notes (optional)</label>
        <textarea
          id="notes"
          bind:value={notes}
          placeholder="How did it feel? Any beta to remember?"
          rows="3"
        ></textarea>
      </div>

      {#if error}
        <p class="error">{error}</p>
      {/if}

      <div class="modal-actions">
        <button type="button" class="btn btn-secondary" onclick={onClose}>
          Cancel
        </button>
        <button type="submit" class="btn btn-primary" disabled={loading}>
          {loading ? "Logging..." : "Log Climb"}
        </button>
      </div>
    </form>
  </div>
</div>

<style>
  .modal-backdrop {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0, 0, 0, 0.6);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 1000;
  }

  .modal {
    background: #1a1a1a;
    border-radius: 12px;
    padding: 1.5rem;
    width: 90%;
    max-width: 400px;
    max-height: 90vh;
    overflow-y: auto;
  }

  .modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1rem;
  }

  .modal-header h2 {
    margin: 0;
    font-size: 1.25rem;
  }

  .close-btn {
    background: none;
    border: none;
    font-size: 1.5rem;
    cursor: pointer;
    color: #888;
    padding: 0;
    line-height: 1;
  }

  .close-btn:hover {
    color: #fff;
  }

  .route-info {
    display: flex;
    gap: 0.75rem;
    align-items: center;
    margin-bottom: 1.5rem;
    padding: 0.75rem;
    background: #242424;
    border-radius: 8px;
  }

  .route-name {
    font-weight: 600;
  }

  .route-difficulty {
    background: #646cff;
    color: white;
    padding: 0.25rem 0.5rem;
    border-radius: 4px;
    font-size: 0.875rem;
    font-weight: 600;
  }

  .form-group,
  fieldset.form-group {
    margin-bottom: 1.25rem;
    border: none;
    padding: 0;
  }

  .form-group label,
  fieldset.form-group legend {
    display: block;
    margin-bottom: 0.5rem;
    font-weight: 500;
    color: #ccc;
  }

  .status-buttons {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0.75rem;
  }

  .status-btn {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.25rem;
    padding: 1rem;
    background: #242424;
    border: 2px solid #333;
    border-radius: 8px;
    cursor: pointer;
    transition: all 0.2s;
  }

  .status-btn:hover {
    border-color: #444;
  }

  .status-btn.selected {
    border-color: #646cff;
    background: rgba(100, 108, 255, 0.1);
  }

  .status-icon {
    font-size: 1.5rem;
  }

  .status-label {
    font-weight: 600;
    color: #fff;
  }

  .status-desc {
    font-size: 0.75rem;
    color: #888;
  }

  textarea {
    width: 100%;
    padding: 0.75rem;
    background: #242424;
    border: 1px solid #333;
    border-radius: 8px;
    color: #fff;
    font-family: inherit;
    font-size: 0.95rem;
    resize: vertical;
  }

  textarea:focus {
    outline: none;
    border-color: #646cff;
  }

  .error {
    color: #ff6b6b;
    margin-bottom: 1rem;
    font-size: 0.9rem;
  }

  .modal-actions {
    display: flex;
    gap: 0.75rem;
    justify-content: flex-end;
  }

  .btn {
    padding: 0.625rem 1.25rem;
    border-radius: 6px;
    font-size: 0.95rem;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.2s;
  }

  .btn-secondary {
    background: #333;
    border: 1px solid #444;
    color: #fff;
  }

  .btn-secondary:hover {
    background: #444;
  }

  .btn-primary {
    background: #646cff;
    border: none;
    color: white;
  }

  .btn-primary:hover:not(:disabled) {
    background: #535bf2;
  }

  .btn-primary:disabled {
    opacity: 0.6;
    cursor: not-allowed;
  }
</style>

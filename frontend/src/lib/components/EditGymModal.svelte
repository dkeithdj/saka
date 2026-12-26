<script lang="ts">
  import { updateGym } from "../api/gyms";
  import type { Gym, GymUpdate } from "../types";

  interface Props {
    gym: Gym;
    onClose: () => void;
    onSuccess: () => void;
  }

  let { gym, onClose, onSuccess }: Props = $props();

  let name: string = $state(gym.name);
  let location: string = $state(gym.location || "");
  let gradingSystem: string = $state(gym.grading_system);
  let loading: boolean = $state(false);
  let error: string = $state("");

  async function handleSubmit(e: Event) {
    e.preventDefault();
    if (!name.trim()) return;

    loading = true;
    error = "";

    try {
      const update: GymUpdate = {};

      if (name.trim() !== gym.name) {
        update.name = name.trim();
      }
      if ((location.trim() || null) !== gym.location) {
        update.location = location.trim() || null;
      }
      if (gradingSystem !== gym.grading_system) {
        update.grading_system = gradingSystem;
      }

      if (Object.keys(update).length > 0) {
        await updateGym(gym.id, update);
      }
      onSuccess();
    } catch (err) {
      error = err instanceof Error ? err.message : "Failed to update gym";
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
      <h2 id="modal-title">Edit Gym</h2>
      <button class="close-btn" onclick={onClose} aria-label="Close">×</button>
    </header>

    <form onsubmit={handleSubmit}>
      <div class="form-group">
        <label for="gym-name">Name</label>
        <input
          id="gym-name"
          type="text"
          bind:value={name}
          placeholder="Gym name"
          required
        />
      </div>

      <div class="form-group">
        <label for="gym-location">Location</label>
        <input
          id="gym-location"
          type="text"
          bind:value={location}
          placeholder="Location (optional)"
        />
      </div>

      <div class="form-group">
        <label for="gym-grading">Grading System</label>
        <select id="gym-grading" bind:value={gradingSystem}>
          <option value="v-scale">V-Scale (V0-V17)</option>
          <option value="font">Font Scale (4-9A)</option>
          <option value="gym-color">Gym Colors</option>
          <option value="custom">Custom</option>
        </select>
      </div>

      {#if error}
        <p class="error">{error}</p>
      {/if}

      <div class="modal-actions">
        <button type="button" class="btn btn-secondary" onclick={onClose}>
          Cancel
        </button>
        <button type="submit" class="btn btn-primary" disabled={loading || !name.trim()}>
          {loading ? "Saving..." : "Save Changes"}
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
    margin-bottom: 1.5rem;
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

  .form-group {
    margin-bottom: 1.25rem;
  }

  .form-group label {
    display: block;
    margin-bottom: 0.5rem;
    font-weight: 500;
    color: #ccc;
  }

  .form-group input,
  .form-group select {
    width: 100%;
    padding: 0.75rem;
    background: #242424;
    border: 1px solid #333;
    border-radius: 8px;
    color: #fff;
    font-size: 0.95rem;
  }

  .form-group input:focus,
  .form-group select:focus {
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

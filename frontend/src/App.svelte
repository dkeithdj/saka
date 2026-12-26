<script lang="ts">
  import {
    getGyms,
    createGym,
    getGym,
    updateGym,
    deleteGym,
  } from "./lib/api/gyms";
  import {
    getRoutes,
    createRoute,
    getRoute,
    deleteRoute,
  } from "./lib/api/routes";
  import { getRecentClimbs, deleteClimb } from "./lib/api/climbs";
  import GymCard from "./lib/components/GymCard.svelte";
  import RouteCard from "./lib/components/RouteCard.svelte";
  import ClimbCard from "./lib/components/ClimbCard.svelte";
  import LogClimbModal from "./lib/components/LogClimbModal.svelte";
  import EditGymModal from "./lib/components/EditGymModal.svelte";
  import EditRouteModal from "./lib/components/EditRouteModal.svelte";
  import EditClimbModal from "./lib/components/EditClimbModal.svelte";
  import type {
    Gym,
    GymWithRoutes,
    Route,
    RouteWithStats,
    ClimbWithRoute,
  } from "./lib/types";

  // View state
  type View = "gyms" | "gym-detail" | "route-detail" | "climbs";
  let currentView: View = $state("gyms");

  // Data state
  let gyms: Gym[] = $state([]);
  let selectedGym: GymWithRoutes | null = $state(null);
  let gymRoutes: Route[] = $state([]);
  let selectedRoute: RouteWithStats | null = $state(null);
  let recentClimbs: ClimbWithRoute[] = $state([]);

  // UI state
  let loading: boolean = $state(false);
  let error: string = $state("");
  let showLogClimbModal: boolean = $state(false);
  let showAddGymForm: boolean = $state(false);
  let showAddRouteForm: boolean = $state(false);

  // Edit modal state
  let showEditGymModal: boolean = $state(false);
  let showEditRouteModal: boolean = $state(false);
  let showEditClimbModal: boolean = $state(false);
  let climbToEdit: ClimbWithRoute | null = $state(null);

  // Form state
  let newGymName: string = $state("");
  let newGymLocation: string = $state("");
  let newGymGradingSystem: string = $state("v-scale");
  let newRouteName: string = $state("");
  let newRouteDifficulty: string = $state("");
  let newRouteNotes: string = $state("");

  // Load gyms on mount
  $effect(() => {
    loadGyms();
  });

  async function loadGyms() {
    loading = true;
    error = "";
    try {
      gyms = await getGyms();
    } catch (e) {
      error = e instanceof Error ? e.message : "Failed to load gyms";
    } finally {
      loading = false;
    }
  }

  async function selectGym(gym: Gym) {
    loading = true;
    error = "";
    try {
      const [gymDetail, routes] = await Promise.all([
        getGym(gym.id),
        getRoutes(gym.id),
      ]);
      selectedGym = gymDetail;
      gymRoutes = routes;
      currentView = "gym-detail";
    } catch (e) {
      error = e instanceof Error ? e.message : "Failed to load gym";
    } finally {
      loading = false;
    }
  }

  async function selectRoute(route: Route) {
    loading = true;
    error = "";
    try {
      selectedRoute = await getRoute(route.id);
      currentView = "route-detail";
    } catch (e) {
      error = e instanceof Error ? e.message : "Failed to load route";
    } finally {
      loading = false;
    }
  }

  async function loadClimbs() {
    loading = true;
    error = "";
    try {
      recentClimbs = await getRecentClimbs(20);
      currentView = "climbs";
    } catch (e) {
      error = e instanceof Error ? e.message : "Failed to load climbs";
    } finally {
      loading = false;
    }
  }

  function goBack() {
    if (currentView === "route-detail") {
      currentView = "gym-detail";
      selectedRoute = null;
    } else if (currentView === "gym-detail") {
      currentView = "gyms";
      selectedGym = null;
      gymRoutes = [];
    } else if (currentView === "climbs") {
      currentView = "gyms";
    }
  }

  async function handleAddGym(e: Event) {
    e.preventDefault();
    if (!newGymName.trim()) return;

    loading = true;
    try {
      await createGym({
        name: newGymName.trim(),
        location: newGymLocation.trim() || null,
        grading_system: newGymGradingSystem,
      });
      newGymName = "";
      newGymLocation = "";
      newGymGradingSystem = "v-scale";
      showAddGymForm = false;
      await loadGyms();
    } catch (e) {
      error = e instanceof Error ? e.message : "Failed to create gym";
    } finally {
      loading = false;
    }
  }

  async function handleAddRoute(e: Event) {
    e.preventDefault();
    if (!selectedGym || !newRouteName.trim() || !newRouteDifficulty.trim())
      return;

    loading = true;
    try {
      await createRoute({
        gym_id: selectedGym.id,
        name: newRouteName.trim(),
        difficulty: newRouteDifficulty.trim(),
        notes: newRouteNotes.trim() || null,
      });
      newRouteName = "";
      newRouteDifficulty = "";
      newRouteNotes = "";
      showAddRouteForm = false;
      gymRoutes = await getRoutes(selectedGym.id);
    } catch (e) {
      error = e instanceof Error ? e.message : "Failed to create route";
    } finally {
      loading = false;
    }
  }

  async function handleClimbLogged() {
    showLogClimbModal = false;
    if (selectedRoute) {
      selectedRoute = await getRoute(selectedRoute.id);
    }
  }

  async function handleDeleteClimb(climbId: number) {
    if (!confirm("Delete this climb?")) return;
    try {
      await deleteClimb(climbId);
      await loadClimbs();
    } catch (e) {
      error = e instanceof Error ? e.message : "Failed to delete climb";
    }
  }

  // Edit handlers
  async function handleEditGymSuccess() {
    showEditGymModal = false;
    if (selectedGym) {
      selectedGym = await getGym(selectedGym.id);
    }
    await loadGyms();
  }

  async function handleEditRouteSuccess() {
    showEditRouteModal = false;
    if (selectedRoute) {
      selectedRoute = await getRoute(selectedRoute.id);
    }
    if (selectedGym) {
      gymRoutes = await getRoutes(selectedGym.id);
    }
  }

  function handleEditClimb(climb: ClimbWithRoute) {
    climbToEdit = climb;
    showEditClimbModal = true;
  }

  async function handleEditClimbSuccess() {
    showEditClimbModal = false;
    climbToEdit = null;
    await loadClimbs();
  }

  // Delete handlers
  async function handleDeleteGym() {
    if (!selectedGym) return;
    if (!confirm(`Delete "${selectedGym.name}" and all its routes?`)) return;

    try {
      await deleteGym(selectedGym.id);
      selectedGym = null;
      currentView = "gyms";
      await loadGyms();
    } catch (e) {
      error = e instanceof Error ? e.message : "Failed to delete gym";
    }
  }

  async function handleDeleteRoute() {
    if (!selectedRoute || !selectedGym) return;
    if (!confirm(`Delete "${selectedRoute.name}"?`)) return;

    try {
      await deleteRoute(selectedRoute.id);
      selectedRoute = null;
      currentView = "gym-detail";
      gymRoutes = await getRoutes(selectedGym.id);
      selectedGym = await getGym(selectedGym.id);
    } catch (e) {
      error = e instanceof Error ? e.message : "Failed to delete route";
    }
  }
</script>

<main>
  <header class="app-header">
    <button
      type="button"
      class="logo-btn"
      onclick={() => {
        currentView = "gyms";
        loadGyms();
      }}
    >
      <h1 class="logo">🧗 Saka</h1>
    </button>
    <nav>
      <button
        class="nav-btn"
        class:active={currentView === "gyms" ||
          currentView === "gym-detail" ||
          currentView === "route-detail"}
        onclick={() => {
          currentView = "gyms";
          loadGyms();
        }}
      >
        Gyms
      </button>
      <button
        class="nav-btn"
        class:active={currentView === "climbs"}
        onclick={loadClimbs}
      >
        My Climbs
      </button>
    </nav>
  </header>

  {#if error}
    <div class="error-banner">
      <p>{error}</p>
      <button onclick={() => (error = "")}>Dismiss</button>
    </div>
  {/if}

  <div class="content">
    {#if loading}
      <div class="loading">Loading...</div>
    {:else if currentView === "gyms"}
      <!-- Gyms List View -->
      <section class="view">
        <div class="view-header">
          <h2>Gyms</h2>
          <button
            class="btn-primary"
            onclick={() => (showAddGymForm = !showAddGymForm)}
          >
            {showAddGymForm ? "Cancel" : "+ Add Gym"}
          </button>
        </div>

        {#if showAddGymForm}
          <form class="add-form" onsubmit={handleAddGym}>
            <input
              type="text"
              placeholder="Gym name"
              bind:value={newGymName}
              required
            />
            <input
              type="text"
              placeholder="Location (optional)"
              bind:value={newGymLocation}
            />
            <select bind:value={newGymGradingSystem}>
              <option value="v-scale">V-Scale (V0-V17)</option>
              <option value="font">Font Scale (4-9A)</option>
              <option value="gym-color">Gym Colors</option>
              <option value="custom">Custom</option>
            </select>
            <button type="submit" class="btn-primary">Create Gym</button>
          </form>
        {/if}

        {#if gyms.length === 0}
          <p class="empty-state">
            No gyms yet. Add your first gym to get started!
          </p>
        {:else}
          <div class="gym-list">
            {#each gyms as gym (gym.id)}
              <GymCard {gym} onclick={() => selectGym(gym)} />
            {/each}
          </div>
        {/if}
      </section>
    {:else if currentView === "gym-detail" && selectedGym}
      <!-- Gym Detail View -->
      <section class="view">
        <button class="back-btn" onclick={goBack}>← Back to Gyms</button>

        <div class="view-header">
          <div>
            <h2>{selectedGym.name}</h2>
            {#if selectedGym.location}
              <p class="subtitle">{selectedGym.location}</p>
            {/if}
          </div>
          <div class="header-actions">
            <button
              class="btn-secondary"
              onclick={() => (showEditGymModal = true)}
            >
              Edit
            </button>
            <button
              class="btn-primary"
              onclick={() => (showAddRouteForm = !showAddRouteForm)}
            >
              {showAddRouteForm ? "Cancel" : "+ Add Route"}
            </button>
          </div>
        </div>

        <p class="gym-meta">
          <span class="badge">{selectedGym.grading_system}</span>
          <span>{selectedGym.route_count} routes</span>
          <button class="delete-link" onclick={handleDeleteGym}
            >Delete gym</button
          >
        </p>

        {#if showAddRouteForm}
          <form class="add-form" onsubmit={handleAddRoute}>
            <input
              type="text"
              placeholder="Route name"
              bind:value={newRouteName}
              required
            />
            <input
              type="text"
              placeholder="Difficulty (e.g., V4, 6A+)"
              bind:value={newRouteDifficulty}
              required
            />
            <textarea
              placeholder="Notes (optional)"
              bind:value={newRouteNotes}
              rows="2"
            ></textarea>
            <button type="submit" class="btn-primary">Create Route</button>
          </form>
        {/if}

        {#if gymRoutes.length === 0}
          <p class="empty-state">No routes yet. Add your first route!</p>
        {:else}
          <div class="route-list">
            {#each gymRoutes as route (route.id)}
              <RouteCard {route} onclick={() => selectRoute(route)} />
            {/each}
          </div>
        {/if}
      </section>
    {:else if currentView === "route-detail" && selectedRoute}
      <!-- Route Detail View -->
      <section class="view">
        <button class="back-btn" onclick={goBack}>← Back to Routes</button>

        <div class="route-detail">
          <div class="route-header-detail">
            <h2>{selectedRoute.name}</h2>
            <span class="difficulty-badge">{selectedRoute.difficulty}</span>
          </div>

          <div class="route-actions">
            <button
              class="btn-secondary"
              onclick={() => (showEditRouteModal = true)}
            >
              Edit Route
            </button>
            <button class="btn-danger-outline" onclick={handleDeleteRoute}>
              Delete
            </button>
          </div>

          <div class="route-status">
            {#if selectedRoute.is_flashed}
              <span class="status-badge flashed">⚡ Flashed</span>
            {:else if selectedRoute.is_topped}
              <span class="status-badge topped">✓ Topped</span>
            {:else}
              <span class="status-badge pending">Not completed yet</span>
            {/if}
            <span class="climb-count">
              {selectedRoute.climb_count} attempt{selectedRoute.climb_count !==
              1
                ? "s"
                : ""}
            </span>
          </div>

          {#if selectedRoute.notes}
            <p class="route-notes">{selectedRoute.notes}</p>
          {/if}

          {#if selectedRoute.photo_url}
            <div class="route-photo">
              <img src={selectedRoute.photo_url} alt={selectedRoute.name} />
            </div>
          {/if}

          <button
            class="btn-primary btn-large"
            onclick={() => (showLogClimbModal = true)}
          >
            Log Climb
          </button>
        </div>
      </section>
    {:else if currentView === "climbs"}
      <!-- Climbs History View -->
      <section class="view">
        <div class="view-header">
          <h2>My Climbs</h2>
        </div>

        {#if recentClimbs.length === 0}
          <p class="empty-state">No climbs logged yet. Start climbing!</p>
        {:else}
          <div class="climb-list">
            {#each recentClimbs as climb (climb.id)}
              <ClimbCard
                {climb}
                onEdit={handleEditClimb}
                onDelete={handleDeleteClimb}
              />
            {/each}
          </div>
        {/if}
      </section>
    {/if}
  </div>

  <!-- Modals -->
  {#if showLogClimbModal && selectedRoute}
    <LogClimbModal
      route={selectedRoute}
      onClose={() => (showLogClimbModal = false)}
      onSuccess={handleClimbLogged}
    />
  {/if}

  {#if showEditGymModal && selectedGym}
    <EditGymModal
      gym={selectedGym}
      onClose={() => (showEditGymModal = false)}
      onSuccess={handleEditGymSuccess}
    />
  {/if}

  {#if showEditRouteModal && selectedRoute}
    <EditRouteModal
      route={selectedRoute}
      onClose={() => (showEditRouteModal = false)}
      onSuccess={handleEditRouteSuccess}
    />
  {/if}

  {#if showEditClimbModal && climbToEdit}
    <EditClimbModal
      climb={climbToEdit}
      onClose={() => {
        showEditClimbModal = false;
        climbToEdit = null;
      }}
      onSuccess={handleEditClimbSuccess}
    />
  {/if}
</main>

<style>
  :global(body) {
    margin: 0;
    font-family:
      -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Oxygen, Ubuntu,
      Cantarell, sans-serif;
    background: #121212;
    color: #fff;
  }

  main {
    max-width: 600px;
    margin: 0 auto;
    min-height: 100vh;
  }

  .app-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1rem;
    background: #1a1a1a;
    border-bottom: 1px solid #333;
    position: sticky;
    top: 0;
    z-index: 100;
  }

  .logo-btn {
    background: none;
    border: none;
    padding: 0;
    cursor: pointer;
  }

  .logo {
    margin: 0;
    font-size: 1.5rem;
    color: #fff;
  }

  nav {
    display: flex;
    gap: 0.5rem;
  }

  .nav-btn {
    padding: 0.5rem 1rem;
    background: transparent;
    border: none;
    color: #888;
    font-size: 0.95rem;
    cursor: pointer;
    border-radius: 6px;
    transition: all 0.2s;
  }

  .nav-btn:hover,
  .nav-btn.active {
    color: #fff;
    background: #333;
  }

  .content {
    padding: 1rem;
  }

  .view {
    animation: fadeIn 0.2s ease;
  }

  @keyframes fadeIn {
    from {
      opacity: 0;
      transform: translateY(10px);
    }
    to {
      opacity: 1;
      transform: translateY(0);
    }
  }

  .view-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 1rem;
  }

  .view-header h2 {
    margin: 0;
  }

  .header-actions {
    display: flex;
    gap: 0.5rem;
  }

  .subtitle {
    color: #888;
    margin: 0.25rem 0 0 0;
    font-size: 0.9rem;
  }

  .back-btn {
    background: none;
    border: none;
    color: #646cff;
    cursor: pointer;
    padding: 0;
    font-size: 0.95rem;
    margin-bottom: 1rem;
  }

  .back-btn:hover {
    text-decoration: underline;
  }

  .btn-primary {
    padding: 0.5rem 1rem;
    background: #646cff;
    border: none;
    color: white;
    font-size: 0.95rem;
    border-radius: 6px;
    cursor: pointer;
    transition: background 0.2s;
  }

  .btn-primary:hover {
    background: #535bf2;
  }

  .btn-secondary {
    padding: 0.5rem 1rem;
    background: #333;
    border: 1px solid #444;
    color: #fff;
    font-size: 0.95rem;
    border-radius: 6px;
    cursor: pointer;
    transition: all 0.2s;
  }

  .btn-secondary:hover {
    background: #444;
  }

  .btn-danger-outline {
    padding: 0.5rem 1rem;
    background: transparent;
    border: 1px solid #ff6b6b;
    color: #ff6b6b;
    font-size: 0.95rem;
    border-radius: 6px;
    cursor: pointer;
    transition: all 0.2s;
  }

  .btn-danger-outline:hover {
    background: #ff6b6b;
    color: #fff;
  }

  .btn-large {
    width: 100%;
    padding: 1rem;
    font-size: 1.1rem;
    margin-top: 1.5rem;
  }

  .add-form {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    padding: 1rem;
    background: #1a1a1a;
    border-radius: 8px;
    margin-bottom: 1rem;
  }

  .add-form input,
  .add-form select,
  .add-form textarea {
    padding: 0.75rem;
    background: #242424;
    border: 1px solid #333;
    border-radius: 6px;
    color: #fff;
    font-size: 0.95rem;
  }

  .add-form input:focus,
  .add-form select:focus,
  .add-form textarea:focus {
    outline: none;
    border-color: #646cff;
  }

  .gym-list,
  .route-list,
  .climb-list {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
  }

  .gym-meta {
    display: flex;
    gap: 1rem;
    align-items: center;
    color: #888;
    font-size: 0.9rem;
    margin-bottom: 1rem;
  }

  .badge {
    background: #333;
    padding: 0.25rem 0.5rem;
    border-radius: 4px;
    font-size: 0.85rem;
  }

  .delete-link {
    background: none;
    border: none;
    color: #ff6b6b;
    cursor: pointer;
    font-size: 0.85rem;
    padding: 0;
    margin-left: auto;
  }

  .delete-link:hover {
    text-decoration: underline;
  }

  .route-detail {
    padding: 1rem 0;
  }

  .route-header-detail {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1rem;
  }

  .route-header-detail h2 {
    margin: 0;
  }

  .route-actions {
    display: flex;
    gap: 0.5rem;
    margin-bottom: 1rem;
  }

  .difficulty-badge {
    background: #646cff;
    color: white;
    padding: 0.375rem 0.75rem;
    border-radius: 6px;
    font-weight: 600;
  }

  .route-status {
    display: flex;
    gap: 1rem;
    align-items: center;
    margin-bottom: 1rem;
  }

  .status-badge {
    padding: 0.375rem 0.75rem;
    border-radius: 6px;
    font-size: 0.9rem;
    font-weight: 500;
  }

  .status-badge.flashed {
    background: #ffd700;
    color: #000;
  }

  .status-badge.topped {
    background: #51cf66;
    color: #000;
  }

  .status-badge.pending {
    background: #444;
    color: #aaa;
  }

  .climb-count {
    color: #888;
    font-size: 0.9rem;
  }

  .route-notes {
    color: #aaa;
    font-style: italic;
    margin: 1rem 0;
  }

  .route-photo {
    border-radius: 8px;
    overflow: hidden;
    margin: 1rem 0;
  }

  .route-photo img {
    width: 100%;
    max-height: 300px;
    object-fit: cover;
  }

  .empty-state {
    color: #888;
    text-align: center;
    padding: 2rem;
  }

  .loading {
    text-align: center;
    padding: 2rem;
    color: #888;
  }

  .error-banner {
    background: #3d1515;
    border: 1px solid #ff6b6b;
    padding: 0.75rem 1rem;
    margin: 0.5rem 1rem;
    border-radius: 6px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }

  .error-banner p {
    margin: 0;
    color: #ff6b6b;
  }

  .error-banner button {
    background: none;
    border: none;
    color: #ff6b6b;
    cursor: pointer;
  }
</style>

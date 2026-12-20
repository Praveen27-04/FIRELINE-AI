
const connectionStatus = document.getElementById("connection-status");
const backendStatus = document.getElementById("backend-status");
const databaseStatus = document.getElementById("database-status");
const refreshButton = document.getElementById("refresh-button");

async function checkBackend() {
    connectionStatus.textContent = "Checking...";
    backendStatus.textContent = "Checking...";
    databaseStatus.textContent = "Checking...";

    try {
        const response = await fetch("/api/health");

        if (!response.ok) {
            throw new Error("Backend request failed");
        }

        const data = await response.json();

        if (!data.success) {
            throw new Error("Database connection failed");
        }

        connectionStatus.textContent = "System Online";
        backendStatus.textContent = "Online";
        databaseStatus.textContent = "Connected";

    } catch (error) {
        connectionStatus.textContent = "Connection Error";
        backendStatus.textContent = "Unavailable";
        databaseStatus.textContent = "Check backend";

        console.error("FireGuard connection error:", error);
    }
}

async function loadProjectInfo() {
    try {
        const response = await fetch("/api/project-info");

        if (!response.ok) {
            throw new Error("Could not load project information");
        }

        const data = await response.json();

        document.getElementById("grid-size").textContent =
            data.grid_size.replace("x", " × ");

        document.getElementById("total-cells").textContent =
            data.total_cells.toLocaleString("en-IN");

        document.getElementById("simulation-status").textContent =
            data.simulation_status;

    } catch (error) {
        console.error("Project information error:", error);
    }
}

refreshButton.addEventListener("click", checkBackend);

checkBackend();
loadProjectInfo();

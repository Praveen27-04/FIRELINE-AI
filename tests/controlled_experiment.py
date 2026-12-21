"""Controlled comparison: response allocation on/off under identical events."""

from backend.ps1_simulation_manager import SimulationManager


def run_controlled_experiment(total_steps=15):
    with_response = SimulationManager()
    without_response = SimulationManager()
    without_response.reallocate_resources = lambda: []

    response_results = with_response.run_simulation(total_steps=total_steps)
    control_results = without_response.run_simulation(total_steps=total_steps)

    response_fire = [row["fire"] for row in response_results]
    control_fire = [row["fire"] for row in control_results]
    identical = response_fire == control_fire

    report = {
        "steps": total_steps,
        "events_with_response": len(with_response.event_history),
        "events_without_response": len(without_response.event_history),
        "response_allocations": with_response.allocations,
        "control_allocations": without_response.allocations,
        "fire_outcomes_identical": identical,
        "interpretation": (
            "Resource allocation is currently a reporting/deployment layer; "
            "it does not feed back into simulated fire propagation."
        ),
    }

    if not identical:
        raise AssertionError("Fire outcomes changed unexpectedly between controlled runs")
    return report


if __name__ == "__main__":
    print(run_controlled_experiment())

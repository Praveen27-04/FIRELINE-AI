
"""
FIRELINE - Results Manager
Member 2: Backend & Data

Calculates analytics from actual forest, simulation and agent data.
Does not generate artificial analytics values.
"""

import numpy as np


GRID_SIZE = 64
CELL_AREA_KM2 = 0.01  # Each cell represents 100m x 100m.


class ResultsManager:
    """Calculate and manage wildfire simulation analytics."""

    def get_analytics(
        self,
        forest_data,
        simulation_step=0,
        simulation_time=0,
        firefighting_units=None,
        fire_spread_history=None
    ):
        """
        Calculate analytics from actual simulation data.

        Args:
            forest_data (dict): Forest data containing cell_status
                                and fire_risk arrays.
            simulation_step (int): Current simulation step.
            simulation_time (float): Simulation time in minutes.
            firefighting_units (list): Actual firefighting unit records.
            fire_spread_history (list): Actual simulation history.

        Returns:
            dict: Calculated analytics.
        """

        if not isinstance(forest_data, dict):
            raise ValueError("Forest data must be a dictionary.")

        if "cell_status" not in forest_data:
            raise ValueError("Forest data must contain cell_status.")

        if "fire_risk" not in forest_data:
            raise ValueError("Forest data must contain fire_risk.")

        cell_status = np.asarray(forest_data["cell_status"])
        fire_risk = np.asarray(forest_data["fire_risk"], dtype=float)

        if cell_status.shape != (GRID_SIZE, GRID_SIZE):
            raise ValueError("Cell status must have shape (64, 64).")

        if fire_risk.shape != (GRID_SIZE, GRID_SIZE):
            raise ValueError("Fire risk must have shape (64, 64).")

        if not np.isfinite(fire_risk).all():
            raise ValueError("Fire risk contains invalid numeric values.")

        if np.any((fire_risk < 0) | (fire_risk > 100)):
            raise ValueError("Fire risk values must be between 0 and 100.")

        if not isinstance(simulation_step, int) or isinstance(simulation_step, bool):
            raise ValueError("Simulation step must be an integer.")

        if simulation_step < 0:
            raise ValueError("Simulation step cannot be negative.")

        if not isinstance(simulation_time, (int, float)) or isinstance(simulation_time, bool):
            raise ValueError("Simulation time must be numeric.")

        if not np.isfinite(simulation_time) or simulation_time < 0:
            raise ValueError("Simulation time must be non-negative.")

        statuses = np.char.strip(
            cell_status.astype(str)
        )

        total_cells = int(statuses.size)

        healthy = int(np.count_nonzero(statuses == "Healthy"))
        high_risk = int(np.count_nonzero(statuses == "High Risk"))
        burning = int(np.count_nonzero(statuses == "Burning"))
        burned = int(np.count_nonzero(statuses == "Burned"))
        contained = int(np.count_nonzero(statuses == "Contained"))

        # Percentage of cells whose risk score is at least 65.
        high_risk_cells = int(np.count_nonzero(fire_risk >= 65))
        fire_risk_percentage = (
            high_risk_cells / total_cells
        ) * 100

        # Affected area includes currently burning, burned and contained cells.
        affected_cells = burning + burned + contained
        affected_area_km2 = affected_cells * CELL_AREA_KM2

        # Containment progress: contained cells among affected cells.
        containment_progress = (
            (contained / affected_cells) * 100
            if affected_cells > 0
            else 0.0
        )

        # Count actual active firefighting units.
        units = firefighting_units if firefighting_units is not None else []

        active_units = sum(
            1 for unit in units
            if str(unit.get("status", "")).strip().lower()
            in ("active", "moving", "working", "responding")
        )

        history = (
            fire_spread_history
            if fire_spread_history is not None
            else []
        )

        analytics = {
            "total_forest_cells": total_cells,
            "healthy_cells": healthy,
            "high_risk_cells": high_risk,
            "burning_cells": burning,
            "burned_cells": burned,
            "contained_cells": contained,
            "fire_risk_percentage": round(
                float(fire_risk_percentage), 2
            ),
            "affected_forest_area_km2": round(
                float(affected_area_km2), 2
            ),
            "active_firefighting_units": active_units,
            "simulation_step": simulation_step,
            "simulation_time_minutes": float(simulation_time),
            "containment_progress": round(
                float(containment_progress), 2
            ),
            "fire_spread_history": history.copy()
        }

        return analytics

    def compare_runs(self, baseline_results, optimized_results):
        """
        Compare two actual simulation analytics results.

        Both arguments must come from completed simulation runs.
        Positive reductions mean the optimized run improved that metric.
        """

        if not isinstance(baseline_results, dict):
            raise ValueError("Baseline results must be a dictionary.")

        if not isinstance(optimized_results, dict):
            raise ValueError("Optimized results must be a dictionary.")

        required_fields = [
            "burned_cells",
            "affected_forest_area_km2",
            "simulation_time_minutes"
        ]

        for field in required_fields:
            if field not in baseline_results or field not in optimized_results:
                raise ValueError(
                    f"Both runs must contain the field: {field}"
                )

        comparison = {}

        for field in required_fields:
            baseline_value = float(baseline_results[field])
            optimized_value = float(optimized_results[field])

            if baseline_value < 0 or optimized_value < 0:
                raise ValueError("Comparison values cannot be negative.")

            reduction = baseline_value - optimized_value

            percentage_reduction = (
                (reduction / baseline_value) * 100
                if baseline_value > 0
                else None
            )

            comparison[field] = {
                "baseline": baseline_value,
                "optimized": optimized_value,
                "reduction": reduction,
                "percentage_reduction": (
                    round(percentage_reduction, 2)
                    if percentage_reduction is not None
                    else None
                )
            }

        return comparison


# Shared results manager instance.
results_manager = ResultsManager()


def get_analytics(
    forest_data,
    simulation_step=0,
    simulation_time=0,
    firefighting_units=None,
    fire_spread_history=None
):
    """Convenience function for backend integration."""

    return results_manager.get_analytics(
        forest_data=forest_data,
        simulation_step=simulation_step,
        simulation_time=simulation_time,
        firefighting_units=firefighting_units,
        fire_spread_history=fire_spread_history
    )


def compare_runs(baseline_results, optimized_results):
    """Compare actual baseline and optimized run results."""

    return results_manager.compare_runs(
        baseline_results,
        optimized_results
    )

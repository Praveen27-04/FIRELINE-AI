"""Compatibility API for the synthetic 64x64 FIRELINE simulator.

This module uses the project's abstract grid simulator. Forest arrays are
validated as inputs; they are not used as a real-world fire behaviour model.
"""

import numpy as np

from ai_engine.fire_spread import FireSpreadSimulator
from ai_engine.model_utils import validate_forest_data
from ai_engine.risk_prediction import RiskPredictor


def run_simulation(
    forest_data,
    ignition_point=(32, 32),
    steps=5,
    seed=42,
    temperature=32,
    humidity=45,
    wind_speed=15,
    wind_direction="North",
):
    """Run a reproducible abstract grid simulation and return its history."""
    validate_forest_data(forest_data)

    if not isinstance(steps, int) or isinstance(steps, bool) or steps < 0:
        raise ValueError("steps must be a non-negative integer")

    simulator = FireSpreadSimulator(grid_size=64, seed=seed)
    simulator.update_environment(
        temperature=temperature,
        humidity=humidity,
        wind_speed=wind_speed,
        wind_direction=wind_direction,
    )
    simulator.add_ignition(ignition_point)

    predictor = RiskPredictor(grid_size=64)
    history = [np.asarray(simulator.grid, dtype=np.int8).copy()]

    for _ in range(steps):
        simulator.step()
        history.append(np.asarray(simulator.grid, dtype=np.int8).copy())

    fire_grid = np.asarray(simulator.grid, dtype=np.int8)
    risk_map = np.asarray(
        predictor.generate_risk_grid(
            simulator.grid, temperature, humidity, simulator.wind_speed
        ),
        dtype=float,
    )
    stats = simulator.get_stats()

    return {
        "fire_grid": fire_grid,
        "risk_map": risk_map,
        "history": history,
        "burned_cells": stats["burned_cells"],
        "burning_cells": stats["burning_cells"],
        "total_affected": stats["total_affected"],
        "steps": stats["step"],
    }


if __name__ == "__main__":
    sample = {
        "elevation": np.ones((64, 64)),
        "slope": np.ones((64, 64)) * 0.5,
        "vegetation": np.ones((64, 64)) * 0.8,
        "moisture": np.ones((64, 64)) * 0.2,
    }
    output = run_simulation(sample, ignition_point=(32, 32), steps=5)
    print("FIRELINE compatibility simulation passed:", output["total_affected"])

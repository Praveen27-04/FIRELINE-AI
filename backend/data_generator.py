
"""
FIRELINE - Forest Data Generator
Member 2: Backend & Data

Generates reproducible synthetic forest data.
Grid size: 64 x 64 = 4096 cells.
"""

import numpy as np

GRID_SIZE = 64


def generate_forest(seed=42):
    """Generate a synthetic 64x64 forest dataset."""

    rng = np.random.default_rng(seed)

    size = GRID_SIZE

    # Grid coordinates
    row, col = np.indices((size, size))

    # Elevation in metres
    elevation = rng.uniform(500, 1500, (size, size))

    # Slope in degrees
    slope = rng.uniform(0, 45, (size, size))

    # Vegetation density: 0 to 1
    vegetation_density = rng.uniform(0, 1, (size, size))

    # Vegetation types based on density
    vegetation_type = np.full(
        (size, size),
        "Grassland",
        dtype=object
    )

    vegetation_type[vegetation_density >= 0.35] = "Sparse Vegetation"
    vegetation_type[vegetation_density >= 0.55] = "Deciduous Forest"
    vegetation_type[vegetation_density >= 0.75] = "Dense Forest"

    # Moisture level: 0 to 1
    moisture = rng.uniform(0, 1, (size, size))

    # Initial baseline fire risk score: 0 to 100
    fire_risk = (
        0.35 * vegetation_density
        + 0.35 * (1 - moisture)
        + 0.20 * (slope / 45)
        + 0.10 * (elevation / 1500)
    ) * 100

    fire_risk = np.clip(fire_risk, 0, 100)

    # Initial cell status
    cell_status = np.where(
        fire_risk >= 65,
        "High Risk",
        "Healthy"
    )

    forest_data = {
        "row": row,
        "col": col,
        "elevation": elevation,
        "slope": slope,
        "vegetation_density": vegetation_density,
        "vegetation_type": vegetation_type,
        "moisture": moisture,
        "fire_risk": fire_risk,
        "cell_status": cell_status
    }

    return forest_data


def reset_forest(seed=42):
    """Regenerate the initial forest using the same seed."""
    return generate_forest(seed)

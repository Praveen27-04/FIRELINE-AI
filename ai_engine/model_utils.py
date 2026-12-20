
import numpy as np

GRID_SIZE = 64

def validate_forest_data(data):

    if not isinstance(data, dict):
        raise TypeError("Forest data must be a dictionary")

    required_keys = [
        "elevation",
        "slope",
        "vegetation",
        "moisture"
    ]

    validated_data = {}

    for key in required_keys:

        if key not in data:
            raise ValueError(f"Missing forest data: {key}")

        try:
            array = np.asarray(data[key], dtype=float)
        except (TypeError, ValueError):
            raise ValueError(f"{key} must contain numeric values")

        if array.shape != (GRID_SIZE, GRID_SIZE):
            raise ValueError(f"{key} must have a 64x64 grid")

        if not np.isfinite(array).all():
            raise ValueError(f"{key} contains invalid values")

        validated_data[key] = array

    return validated_data

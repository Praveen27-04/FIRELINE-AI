
import numpy as np

from ai_engine.model_utils import validate_forest_data


def predict_fire_risk(forest_data):

    validate_forest_data(forest_data)

    vegetation = np.clip(
        np.asarray(forest_data["vegetation"], dtype=float),
        0, 1
    )

    moisture = np.clip(
        np.asarray(forest_data["moisture"], dtype=float),
        0, 1
    )

    slope = np.clip(
        np.asarray(forest_data["slope"], dtype=float),
        0, 1
    )

    elevation = np.asarray(
        forest_data["elevation"], dtype=float
    )

    elevation_range = np.ptp(elevation)

    if elevation_range > 0:
        elevation = (
            elevation - elevation.min()
        ) / elevation_range
    else:
        elevation = np.zeros_like(elevation)

    risk = (
        vegetation * 45 +
        (1 - moisture) * 35 +
        slope * 15 +
        elevation * 5
    )

    risk = np.clip(risk, 0, 100)

    return risk

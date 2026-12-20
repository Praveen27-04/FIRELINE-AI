
from math import sqrt


def calculate_distance(unit_location, fire_location):
    x1, y1 = unit_location
    x2, y2 = fire_location

    distance = sqrt(
        (x2 - x1) ** 2 +
        (y2 - y1) ** 2
    )

    return round(distance, 2)


def find_nearest_unit(units, fire_location):
    available_units = [
        unit for unit in units
        if unit.status == "Available"
    ]

    if not available_units:
        return None

    nearest_unit = min(
        available_units,
        key=lambda unit: calculate_distance(
            unit.location,
            fire_location
        )
    )

    return nearest_unit

"""
FIRELINE - Dynamic Event Generator
PS1: THE WIND SHIFT

Synthetic educational simulation events only.
"""

OPPOSITE_DIRECTIONS = {
    "North": "South",
    "South": "North",
    "East": "West",
    "West": "East",
    "Northeast": "Southwest",
    "Southwest": "Northeast",
    "Northwest": "Southeast",
    "Southeast": "Northwest"
}


def generate_wind_shift(
    current_direction="North",
    current_speed=15,
    new_speed=35
):
    if current_direction not in OPPOSITE_DIRECTIONS:
        raise ValueError("Invalid wind direction")

    if current_speed < 0 or new_speed < 0:
        raise ValueError("Wind speed cannot be negative")

    return {
        "event_type": "WIND_SHIFT",
        "old_direction": current_direction,
        "new_direction": OPPOSITE_DIRECTIONS[current_direction],
        "old_speed": current_speed,
        "new_speed": new_speed,
        "status": "PENDING"
    }


def generate_unit_failure(unit_id="F002"):
    return {
        "event_type": "UNIT_FAILURE",
        "unit_id": unit_id,
        "status": "PENDING"
    }


def generate_secondary_ignition(location=(48, 45)):
    x, y = location

    if not (0 <= x < 64 and 0 <= y < 64):
        raise ValueError("Location must be inside the 64x64 grid")

    return {
        "event_type": "SECONDARY_IGNITION",
        "location": location,
        "status": "PENDING"
    }


def generate_wind_shift_scenario(
    current_direction="North",
    current_speed=15
):
    return [
        {
            "step": 5,
            "event": generate_wind_shift(
                current_direction=current_direction,
                current_speed=current_speed
            )
        },
        {
            "step": 8,
            "event": generate_unit_failure()
        },
        {
            "step": 11,
            "event": generate_secondary_ignition()
        }
    ]


if __name__ == "__main__":
    print("FIRELINE - PS1 WIND SHIFT SCENARIO")

    for item in generate_wind_shift_scenario():
        print(f"\nStep {item['step']}")
        print(item["event"])

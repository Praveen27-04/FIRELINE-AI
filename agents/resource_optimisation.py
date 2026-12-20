"""
FIRELINE - Autonomous Resource Optimisation
PS1: THE WIND SHIFT

Synthetic simulation resource allocation.
"""

from agents.unit_movement import calculate_distance


def prioritise_fire_zones(fire_zones):

    priority = {
        "Critical": 0,
        "High": 1,
        "Moderate": 2,
        "Medium": 2,
        "Low": 3
    }

    return sorted(
        fire_zones,
        key=lambda zone: priority.get(
            zone.get("risk", "Low"), 4
        )
    )


def allocate_resources(units, fire_zones):

    sorted_zones = prioritise_fire_zones(fire_zones)

    allocations = []
    unassigned_zones = []

    for zone in sorted_zones:

        available_units = [
            unit for unit in units
            if unit.status == "Available"
        ]

        if not available_units:
            unassigned_zones.append(zone["name"])
            continue

        fire_location = zone.get("location")

        if fire_location is not None:

            selected_unit = min(
                available_units,
                key=lambda unit: calculate_distance(
                    unit.location,
                    fire_location
                )
            )

            distance = calculate_distance(
                selected_unit.location,
                fire_location
            )

        else:
            selected_unit = available_units[0]
            distance = None

        if selected_unit.assign_unit(
            zone_name=zone["name"],
            distance=distance if distance is not None else 0.0
        ):

            allocations.append({
                "unit": selected_unit.unit_id,
                "fire_zone": zone["name"],
                "risk": zone["risk"],
                "water_capacity": selected_unit.water_capacity,
                "distance": distance
            })

    return {
        "allocations": allocations,
        "unassigned_zones": unassigned_zones,
        "available_units_remaining": [
            unit.unit_id
            for unit in units
            if unit.status == "Available"
        ],
        "failed_units": [
            unit.unit_id
            for unit in units
            if unit.status == "Failed"
        ]
    }


if __name__ == "__main__":

    from agents.firefighting_units import FirefightingUnit
    from agents.unit_failure_manager import mark_unit_failed

    units = [
        FirefightingUnit("F001", (2, 3), 1000),
        FirefightingUnit("F002", (5, 6), 1500),
        FirefightingUnit("F003", (8, 2), 800)
    ]

    fire_zones = [
        {
            "name": "Zone A",
            "risk": "High",
            "location": (10, 10)
        },
        {
            "name": "Zone B",
            "risk": "Critical",
            "location": (40, 40)
        },
        {
            "name": "Zone C",
            "risk": "Moderate",
            "location": (15, 5)
        }
    ]

    print("\nFIRELINE - RESOURCE REALLOCATION TEST")
    print("=" * 45)

    mark_unit_failed(units, "F002")

    result = allocate_resources(units, fire_zones)

    print("\nALLOCATION RESULTS")

    for allocation in result["allocations"]:
        print(allocation)

    print("\nUNIT DETAILS")

    for unit in units:
        print(unit.get_details())

    print("\nUNASSIGNED ZONES:")
    print(result["unassigned_zones"])

    print("\nFAILED UNITS:")
    print(result["failed_units"])

    print("\nREMAINING AVAILABLE UNITS:")
    print(result["available_units_remaining"])

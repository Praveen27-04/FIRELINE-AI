
def prioritise_fire_zones(fire_zones):
    priority = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    return sorted(
        fire_zones,
        key=lambda zone: priority.get(
            zone["risk"], 4
        )
    )


def allocate_resources(units, fire_zones):
    sorted_zones = prioritise_fire_zones(fire_zones)
    allocations = []

    for zone in sorted_zones:
        for unit in units:
            if unit.status == "Available":
                unit.assign_unit()

                allocations.append({
                    "unit": unit.unit_id,
                    "fire_zone": zone["name"],
                    "risk": zone["risk"],
                    "water_capacity": unit.water_capacity
                })

                break

    return allocations

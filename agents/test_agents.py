
from agents.firefighting_units import units
from agents.unit_movement import find_nearest_unit
from agents.resource_optimisation import allocate_resources


def main():
    print("=" * 40)
    print("       FIRELINE AGENT SYSTEM")
    print("=" * 40)

    fire_location = (4, 4)

    fire_zones = [
        {"name": "Zone A", "risk": "High"},
        {"name": "Zone B", "risk": "Medium"},
        {"name": "Zone C", "risk": "Low"}
    ]

    nearest = find_nearest_unit(units, fire_location)

    print("\nNearest Available Unit:")

    if nearest:
        distance = nearest.location
        print("Unit ID:", nearest.unit_id)
        print("Location:", distance)
        print("Water Capacity:", nearest.water_capacity)
    else:
        print("No available units.")

    allocation_result = allocate_resources(units, fire_zones)

    print("\nResource Allocation:")

    for allocation in allocation_result["allocations"]:
        print(allocation)

    if allocation_result["unassigned_zones"]:
        print("Unassigned zones:", allocation_result["unassigned_zones"])

    print("\nFinal Unit Status:")

    for unit in units:
        print(unit.get_details())


if __name__ == "__main__":
    main()

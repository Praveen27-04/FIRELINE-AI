"""
FIRELINE - Resource Deployment Metrics
PS1: THE WIND SHIFT

Calculates metrics from synthetic resource allocation.
Does not predict real-world firefighting effectiveness.
"""


class ResponseEffectModel:

    def evaluate(self, units, allocation_result):

        allocations = allocation_result.get(
            "allocations", []
        )

        unassigned = allocation_result.get(
            "unassigned_zones", []
        )

        assigned_count = len(allocations)

        failed_units = [
            unit.unit_id
            for unit in units
            if unit.status == "Failed"
        ]

        total_units = len(units)

        assigned_capacity = sum(
            allocation["water_capacity"]
            for allocation in allocations
        )

        distances = [
            allocation["distance"]
            for allocation in allocations
            if allocation["distance"] is not None
        ]

        average_distance = (
            round(sum(distances) / len(distances), 2)
            if distances else 0
        )

        total_zones = assigned_count + len(unassigned)

        coverage = (
            round(assigned_count / total_zones * 100, 2)
            if total_zones else 0
        )

        return {
            "total_units": total_units,
            "assigned_units": assigned_count,
            "failed_units": failed_units,
            "assigned_water_capacity": assigned_capacity,
            "average_grid_distance": average_distance,
            "unassigned_zones": unassigned,
            "allocation_coverage_percent": coverage,
            "note": (
                "Synthetic resource deployment metrics. "
                "Not a real-world containment prediction."
            )
        }


if __name__ == "__main__":

    from agents.firefighting_units import FirefightingUnit
    from agents.unit_failure_manager import mark_unit_failed
    from agents.resource_optimisation import allocate_resources

    units = [
        FirefightingUnit("F001", (2, 3), 1000),
        FirefightingUnit("F002", (5, 6), 1500),
        FirefightingUnit("F003", (8, 2), 800)
    ]

    mark_unit_failed(units, "F002")

    zones = [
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

    allocation_result = allocate_resources(
        units,
        zones
    )

    model = ResponseEffectModel()

    result = model.evaluate(
        units,
        allocation_result
    )

    print("\nFIRELINE - RESOURCE DEPLOYMENT REPORT")
    print("=" * 50)

    for key, value in result.items():
        print(f"{key}: {value}")

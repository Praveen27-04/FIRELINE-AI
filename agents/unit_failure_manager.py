"""
FIRELINE - Unit Failure Management
PS1: THE WIND SHIFT

Manages simulated firefighting unit failures.
"""


def mark_unit_failed(units, unit_id):

    for unit in units:

        if unit.unit_id == unit_id:

            if unit.status == "Failed":
                return {
                    "success": False,
                    "message": f"{unit_id} is already failed"
                }

            unit.status = "Failed"

            return {
                "success": True,
                "unit_id": unit_id,
                "previous_status": "Available",
                "new_status": "Failed",
                "message": f"Unit {unit_id} marked as failed"
            }

    return {
        "success": False,
        "message": f"Unit {unit_id} not found"
    }


def get_available_units(units):

    return [
        unit for unit in units
        if unit.status == "Available"
    ]


def get_failed_units(units):

    return [
        unit for unit in units
        if unit.status == "Failed"
    ]


if __name__ == "__main__":

    from agents.firefighting_units import FirefightingUnit

    units = [
        FirefightingUnit("F001", (2, 3), 1000),
        FirefightingUnit("F002", (5, 6), 1500),
        FirefightingUnit("F003", (8, 2), 800)
    ]

    print("BEFORE FAILURE")

    for unit in units:
        print(unit.get_details())

    result = mark_unit_failed(units, "F002")

    print("\nFAILURE EVENT")
    print(result)

    print("\nAFTER FAILURE")

    for unit in units:
        print(unit.get_details())

    print("\nAVAILABLE UNITS:",
          [unit.unit_id for unit in get_available_units(units)])

    print("FAILED UNITS:",
          [unit.unit_id for unit in get_failed_units(units)])

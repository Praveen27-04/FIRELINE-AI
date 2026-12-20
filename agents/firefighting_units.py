
class FirefightingUnit:

    def __init__(self, unit_id, location, water_capacity):
        self.unit_id = unit_id
        self.location = location
        self.water_capacity = water_capacity
        self.status = "Available"

    def assign_unit(self):
        if self.status == "Available":
            self.status = "Assigned"
            return True
        return False

    def release_unit(self):
        self.status = "Available"

    def get_details(self):
        return {
            "Unit ID": self.unit_id,
            "Location": self.location,
            "Water Capacity": self.water_capacity,
            "Status": self.status
        }


units = [
    FirefightingUnit("F001", (2, 3), 1000),
    FirefightingUnit("F002", (5, 6), 1500),
    FirefightingUnit("F003", (8, 2), 800)
]


if __name__ == "__main__":
    print("FIRELINE - FIREFIGHTING UNITS")
    for unit in units:
        print(unit.get_details())

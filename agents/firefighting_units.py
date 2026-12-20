class FirefightingUnit:

    def __init__(self, unit_id, location, water_capacity):
        self.unit_id = unit_id
        self.location = location
        self.water_capacity = water_capacity
        self.status = "Available"

        # Response tracking
        self.assigned_zone = None
        self.travel_distance = 0.0

    def assign_unit(self, zone_name=None, distance=0.0):

        if self.status != "Available":
            return False

        self.status = "Assigned"
        self.assigned_zone = zone_name
        self.travel_distance = distance

        return True

    def release_unit(self):

        if self.status == "Assigned":
            self.status = "Available"
            self.assigned_zone = None
            self.travel_distance = 0.0

    def get_details(self):

        return {
            "Unit ID": self.unit_id,
            "Location": self.location,
            "Water Capacity": self.water_capacity,
            "Status": self.status,
            "Assigned Zone": self.assigned_zone,
            "Travel Distance": self.travel_distance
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

class GardenError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(message)


class GardenManager:
    def __init__(self):
        self.plants = []
        self.water_tank: int = 2

    def add_plant(self, plant_name):
        if plant_name == "":
            raise ValueError("Plant name cannot be empty!")
        self.plants.append(plant_name)
        print("Added " + plant_name + " successfully")

    def water_plants(self):
        if self.water_tank <= 0:
            raise GardenError("Not enough water in tank")
        try:
            print("Opening watering system")
            for plant in self.plants:
                print("Watering " + plant + " - success")
                self.water_tank -= 1
        finally:
            print("Closing watering system (cleanup)")

    @staticmethod
    def check_plant_health(
            plant_name: str,
            water_level: int,
            sunlight_hours: int) -> str:
        if plant_name == "":
            raise ValueError("Plant name cannot be empty!\n")
        if water_level < 1:
            raise ValueError(
                "Water level "
                + str(water_level)
                + " is too low (min 1)\n"
            )
        if water_level > 10:
            raise ValueError(
                "Water level "
                + str(water_level)
                + " is too high (max 10)\n"
            )
        if sunlight_hours < 2:
            raise ValueError(
                "Sunlight hours "
                + str(sunlight_hours)
                + " is too low (min 2)\n"
            )
        if sunlight_hours > 12:
            raise ValueError(
                "Sunlight hours "
                + str(sunlight_hours)
                + " is too high (max 12)\n"
            )
        return (
            plant_name
            + ": healthy (water: "
            + str(water_level)
            + ", sun: "
            + str(sunlight_hours)
            + ")")


def test_garden_management():
    print("=== Garden Management System ===")
    print()
    garden = GardenManager()
    print("Adding plants to garden...")
    try:
        garden.add_plant("tomato")
        garden.add_plant("lettuce")
        garden.add_plant("")
    except ValueError as e:
        print("Error adding plant:", e)
    print()
    print("Watering plants...")
    try:
        garden.water_plants()
    except GardenError as e:
        print("Caught GardenError:", e)
    print()
    print("Checking plant health...")
    try:
        print(garden.check_plant_health(garden.plants[0], 5, 8))
        print(garden.check_plant_health(garden.plants[1], 15, 8))
    except ValueError as e:
        print("Error checking lettuce:", e)
    print()
    print("Testing error recovery...")
    try:
        garden.water_plants()
    except GardenError as e:
        print("Caught GardenError:", e)
    print("System recovered and continuing...")
    print()
    print("Garden management system test complete!")


if __name__ == "__main__":
    test_garden_management()

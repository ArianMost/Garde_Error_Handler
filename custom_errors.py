class GardenError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message):
        super().__init__(message)


def plant_error() -> None:
    print("Testing PlantError...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except PlantError as e:
        print("Caught PlantError:", e)
        print()


def water_error() -> None:
    print("Testing WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as e:
        print("Caught WaterError:", e)
        print()


def all_garden_error() -> None:
    print("Testing catching all garden errors...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except GardenError as e:
        print("Caught a garden error:", e)

    try:
        raise WaterError("Not enough water in the tank!")
    except GardenError as e:
        print("Caught a garden error:", e)
        print()


def custom_error_types() -> None:
    plant_error()
    water_error()
    all_garden_error()


def test_custom_errors():
    print("=== Custom Garden Errors Demo ===\n")
    custom_error_types()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()

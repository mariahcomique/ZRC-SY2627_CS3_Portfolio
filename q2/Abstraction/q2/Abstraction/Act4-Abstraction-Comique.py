from abc import ABC, abstractmethod


class Sensor(ABC):
    @abstractmethod
    def get_reading(self) -> None:
        pass


class PHSensor(Sensor):
    def __init__(self, ph_value: float = 7.2):
        self.ph_value = ph_value

    def get_reading(self) -> None:
        if self.ph_value < 7.0:
            status = "Acidic"
        elif self.ph_value > 7.0:
            status = "Alkaline"
        else:
            status = "Neutral"
        print(f"[pH Sensor] Reading: {self.ph_value:.1f} pH ({status})")


class TempSensor(Sensor):
    def __init__(self, temp_c: float = 24.5):
        self.temp_c = temp_c

    def get_reading(self) -> None:
        print(f"[Temperature Sensor] Reading: {self.temp_c:.1f}°C")


def run_success_demo() -> None:
    print("--- Lab Inventory System ---")
    sensors = [
        PHSensor(7.2),
        TempSensor(24.5),
    ]
    for sensor in sensors:
        sensor.get_reading()
    print("----------------------------")


def test_break_it() -> None:
    try:
        my_sensor = Sensor()
    except TypeError as e:
        print(f"TypeError: {e}")


if __name__ == "__main__":
    run_success_demo()

test_break_it()
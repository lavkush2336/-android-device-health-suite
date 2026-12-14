
from src.adb_utils import get_battery_level


def test_battery_level_is_valid():
    level = get_battery_level()

    print(f"Battery level: {level}%")

    assert 0 <= level <= 100


def test_battery_is_not_empty():
    level = get_battery_level()

    assert level > 0, "Battery is empty"

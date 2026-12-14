
from src.adb_utils import (
    get_settings_launch_metrics,
    get_settings_memory_pss_kb,
    launch_settings_app
)


def test_settings_launch_time():
    metrics = get_settings_launch_metrics()

    print("Total launch time:", metrics["total_time_ms"], "ms")
    print("Activity wait time:", metrics["wait_time_ms"], "ms")

    assert metrics["wait_time_ms"] >= 0


def test_settings_memory_usage():
    # Ensure Settings is running before collecting memory
    launch_settings_app()

    memory = get_settings_memory_pss_kb()

    print("Settings memory usage:", memory, "KB")

    assert memory > 0


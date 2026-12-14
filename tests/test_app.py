
from src.adb_utils import (
    run_adb,
    launch_settings_app,
    detect_app_crash
)


def test_settings_app_is_installed():
    result = run_adb(
        "shell",
        "pm",
        "path",
        "com.android.settings"
    )

    assert "package:" in result


def test_settings_app_launches():
    result = launch_settings_app()

    print("Launch result:", result)

    assert "Status: ok" in result


def test_settings_app_does_not_crash():

    # Clear previous crash logs to isolate this test
    run_adb("logcat", "-c", "-b", "crash")

    # Launch Settings
    launch_settings_app()

    # Check whether the launch generated a crash
    crash_detected = detect_app_crash()

    print("Crash detected:", crash_detected)

    assert crash_detected is False, "Settings app crashed!"

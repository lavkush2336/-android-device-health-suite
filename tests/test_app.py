
from src.adb_utils import run_adb, launch_settings_app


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

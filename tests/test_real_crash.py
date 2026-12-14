
import time

from src.adb_utils import (
    SAMPLE_APP_PACKAGE,
    run_adb,
    install_sample_app,
    is_sample_app_installed,
    launch_sample_app,
    get_crash_logs,
    uninstall_sample_app
)


def test_adb_induced_crash_is_recorded():

    try:
        if not is_sample_app_installed():
            install_sample_app()

        run_adb("logcat", "-c", "-b", "crash")

        launch_sample_app()

        run_adb("shell", "am", "crash", SAMPLE_APP_PACKAGE)

        time.sleep(2)

        logs = get_crash_logs()

        print("Captured Android crash logs:", logs)

        assert "FATAL EXCEPTION" in logs
        assert "CrashedByAdbException: shell-induced crash" in logs

    finally:
        if is_sample_app_installed():
            uninstall_sample_app()

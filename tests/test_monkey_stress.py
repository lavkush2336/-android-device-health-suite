
from src.adb_utils import (
    SAMPLE_APP_PACKAGE,
    run_adb,
    is_sample_app_installed,
    install_sample_app,
    run_monkey_stress_test,
    detect_app_crash,
    get_crash_logs
)


def test_sample_app_survives_monkey_stress():

    # Ensure the sample app is installed
    if not is_sample_app_installed():
        install_sample_app()

    # Clear previous crash records
    run_adb("logcat", "-c", "-b", "crash")

    # Execute 50 controlled UI events
    output = run_monkey_stress_test(
        event_count=50,
        seed=12345,
        throttle_ms=200
    )

    print("Monkey execution completed:")
    print(output)

    # Verify all requested events were injected
    assert "Events injected: 50" in output

    # Retrieve crash logs
    logs = get_crash_logs()

    print("Crash logs:", logs)

    # Verify the application did not crash
    assert not detect_app_crash(), (
        f"Crash detected during stress testing: {logs}"
    )

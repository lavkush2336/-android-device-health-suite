
from src import adb_utils


def test_detects_fatal_exception(monkeypatch):

    # Simulate an Android crash log
    fake_logs = "E AndroidRuntime: FATAL EXCEPTION: main"

    # Replace actual ADB log retrieval with our sample
    monkeypatch.setattr(
        adb_utils,
        "get_crash_logs",
        lambda: fake_logs
    )

    assert adb_utils.detect_app_crash() is True


def test_no_crash_in_clean_logs(monkeypatch):

    # Simulate normal Android logs
    fake_logs = "I ActivityManager: Application started"

    monkeypatch.setattr(
        adb_utils,
        "get_crash_logs",
        lambda: fake_logs
    )

    assert adb_utils.detect_app_crash() is False

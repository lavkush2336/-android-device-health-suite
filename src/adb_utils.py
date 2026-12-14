from pathlib import Path
import subprocess
import re


def run_adb(*args, timeout=20):
    """Execute an ADB command and return its output."""

    result = subprocess.run(
        ["adb", *args],
        capture_output=True,
        text=True,
        timeout=timeout
    )

    if result.returncode != 0:
        raise RuntimeError(
            result.stderr.strip() or "ADB command failed"
        )

    return result.stdout



def get_connected_devices():
    """Return a list of connected Android device IDs."""

    output = run_adb("devices")

    devices = []

    for line in output.strip().splitlines()[1:]:
        parts = line.split()

        if len(parts) >= 2 and parts[1] == "device":
            devices.append(parts[0])

    return devices


def get_battery_level():
    """Read battery percentage from the Android device."""

    output = run_adb("shell", "dumpsys", "battery")

    match = re.search(r"level:\s*(\d+)", output)

    if not match:
        raise ValueError("Battery level not found")

    return int(match.group(1))


def launch_settings_app():
    """Launch Android Settings and wait for launch completion."""

    return run_adb(
        "shell",
        "am",
        "start",
        "-W",
        "-a",
        "android.settings.SETTINGS"
    )


def get_crash_logs():
    """Retrieve Android crash logs from the crash buffer."""

    return run_adb(
        "logcat",
        "-d",
        "-b",
        "crash",
        "-v",
        "time"
    )


def detect_app_crash():
    """Check whether Android has recorded an application crash."""

    logs = get_crash_logs()

    crash_patterns = [
        r"FATAL EXCEPTION",
        r"Fatal signal",
        r"am_crash",
        r"CRASH:"
    ]

    for pattern in crash_patterns:
        if re.search(pattern, logs, re.IGNORECASE):
            return True

    return False

def get_settings_launch_metrics():
    """Measure Android Settings launch timing using ADB."""

    # Stop Settings first to avoid measuring an already-running app
    run_adb("shell", "am", "force-stop", "com.android.settings")

    output = run_adb(
        "shell",
        "am",
        "start",
        "-W",
        "-a",
        "android.settings.SETTINGS"
    )

    if "Status: ok" not in output:
        raise RuntimeError("Settings application failed to launch")

    total_match = re.search(r"TotalTime:\s*(\d+)", output)
    wait_match = re.search(r"WaitTime:\s*(\d+)", output)

    if not wait_match:
        raise ValueError("Launch timing information not found")

    return {
        "total_time_ms": int(total_match.group(1)) if total_match else None,
        "wait_time_ms": int(wait_match.group(1))
    }


def get_settings_memory_pss_kb():
    """Retrieve Settings application memory usage in KB."""

    output = run_adb(
        "shell",
        "dumpsys",
        "meminfo",
        "com.android.settings"
    )

    match = re.search(r"TOTAL PSS:\s*([\d,]+)", output)

    if not match:
        raise ValueError("PSS memory information not found")

    return int(match.group(1).replace(",", ""))


SAMPLE_APP_PACKAGE = "com.swaglabsmobileapp"


def install_sample_app():
    """Install the sample APK on the connected Android device."""

    apk_path = (
        Path(__file__).resolve().parent.parent
        / "sample-apps"
        / "sample-app.apk"
    )

    if not apk_path.is_file():
        raise FileNotFoundError(f"APK not found: {apk_path}")

    output = run_adb(
    "install",
    "-r",
    str(apk_path),
    timeout=90
)

    if "Success" not in output:
        raise RuntimeError("Sample app installation failed")

    return output



def is_sample_app_installed():
    """Verify whether the sample application is installed."""

    output = run_adb(
        "shell",
        "pm",
        "list",
        "packages",
        SAMPLE_APP_PACKAGE
    )

    expected_package = f"package:{SAMPLE_APP_PACKAGE}"

    return expected_package in output.splitlines()


def launch_sample_app():
    """Launch the sample application using Android Monkey."""

    output = run_adb(
        "shell", "monkey",
        "-p", SAMPLE_APP_PACKAGE,
        "1"
    )

    if "Events injected: 1" not in output:
        raise RuntimeError("Sample application launch failed")

    activity_output = run_adb(
        "shell", "dumpsys", "activity", "activities"
    )

    if SAMPLE_APP_PACKAGE not in activity_output:
        raise RuntimeError("Sample app is not visible as the active app")

    return output


def uninstall_sample_app():
    """Uninstall the sample application."""

    return run_adb("uninstall", SAMPLE_APP_PACKAGE)



def run_monkey_stress_test(
    event_count=50,
    seed=12345,
    throttle_ms=200
):
    """Run a controlled Monkey test on the sample application."""

    if event_count <= 0:
        raise ValueError("Event count must be positive")

    if throttle_ms < 0:
        raise ValueError("Throttle cannot be negative")

    if not is_sample_app_installed():
        raise RuntimeError("Sample application is not installed")

    return run_adb(
        "shell",
        "monkey",
        "-p", SAMPLE_APP_PACKAGE,
        "-s", str(seed),
        "--throttle", str(throttle_ms),
        "-v",
        str(event_count)
    )


import subprocess
import re


def run_adb(*args):
    """Execute an ADB command and return its output."""

    result = subprocess.run(
        ["adb", *args],
        capture_output=True,
        text=True,
        timeout=20
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "ADB command failed")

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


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

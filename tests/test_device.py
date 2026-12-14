
from src.adb_utils import get_connected_devices


def test_android_device_is_connected():
    devices = get_connected_devices()

    assert len(devices) > 0, "No Android device connected"

    print("Connected devices:", devices)

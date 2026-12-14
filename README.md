# Android Device Health Test Suite

![CI](https://github.com/lavkush2336/-android-device-health-suite/actions/workflows/ci.yml/badge.svg)

A Python-based Android automation and device health monitoring project built using Android Debug Bridge (ADB) and pytest. It automates device checks, APK lifecycle testing, crash detection, application performance monitoring, and controlled UI stress testing on a physical Android device.

## Tech Stack

- Python 3.13
- Android Debug Bridge (ADB)
- Pytest
- pytest-html
- GitHub Actions
- Python subprocess and regular expressions

## Features

- **Device Connectivity:** Verify physical Android device connectivity through ADB.
- **Battery Monitoring:** Retrieve and validate battery percentage using Android dumpsys.
- **Application Testing:** Verify Android Settings package availability and launch behaviour.
- **APK Lifecycle Automation:** Automatically install, verify, launch and uninstall a sample APK.
- **Crash Detection:** Inspect Android Logcat crash records for common crash signatures.
- **Mock Testing:** Validate crash detection using simulated fatal-exception and clean-log inputs.
- **Real Crash Testing:** Generate a controlled ADB-induced crash in the sample application and validate the resulting Logcat evidence.
- **Performance Monitoring:** Measure Android application launch timing.
- **Memory Monitoring:** Retrieve application memory consumption using Proportional Set Size (PSS).
- **Monkey Stress Testing:** Execute 50 controlled random UI events against the sample application and check for recorded crashes.
- **HTML Reporting:** Generate browser-readable pytest reports.
- **Continuous Integration:** Execute mocked crash-detection unit tests using GitHub Actions.

## Project Structure

```text
android-device-health-suite/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── src/
│   └── adb_utils.py
│
├── tests/
│   ├── test_device.py
│   ├── test_battery.py
│   ├── test_app.py
│   ├── test_crash_detection.py
│   ├── test_performance.py
│   ├── test_apk_lifecycle.py
│   ├── test_real_crash.py
│   └── test_monkey_stress.py
│
├── sample-apps/        # Local APK and crash evidence (not committed)
├── screenshots/
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

## Prerequisites

- Windows 10/11
- Python 3.13
- Android SDK Platform-Tools
- Physical Android device
- USB Debugging enabled
- USB data cable

## Setup

Clone the repository:

```bash
git clone https://github.com/lavkush2336/-android-device-health-suite.git
cd .\-android-device-health-suite
```

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Ensure Android Platform-Tools is available in PATH.

Verify the connected device:

```powershell
adb devices
```

## Sample APK Setup

This project uses the Sauce Labs Mobile Sample App as its Android testing target.

Create a local folder:

```powershell
mkdir sample-apps
```

Download the sample APK:

```powershell
curl.exe -L --fail -o sample-apps\sample-app.apk "https://github.com/saucelabs/sample-app-mobile/releases/download/2.7.1/Android.SauceLabs.Mobile.Sample.app.2.7.1.apk"
```

Verify the APK is available:

```powershell
Get-Item .\sample-apps\sample-app.apk
```

The APK is excluded from Git commits. Download it locally before running the APK lifecycle, real crash and Monkey stress tests.

## Running Tests

Run the complete physical-device test suite:

```powershell
python -m pytest -v -s
```

Run individual test modules:

```powershell
python -m pytest tests/test_device.py -v
python -m pytest tests/test_battery.py -v
python -m pytest tests/test_app.py -v
python -m pytest tests/test_crash_detection.py -v
python -m pytest tests/test_performance.py -v
python -m pytest tests/test_apk_lifecycle.py -v
python -m pytest tests/test_real_crash.py -v
python -m pytest tests/test_monkey_stress.py -v
```

Generate an HTML test report:

```powershell
python -m pytest -v --html=report.html --self-contained-html
```

Open the report:

```powershell
start report.html
```

## Test Coverage

| Test Module | Number of Tests | Purpose |
|---|---:|---|
| test_device.py | 1 | Device connectivity |
| test_battery.py | 2 | Battery validation |
| test_app.py | 3 | Settings package and launch validation |
| test_crash_detection.py | 2 | Mocked crash detection |
| test_performance.py | 2 | Launch timing and memory monitoring |
| test_apk_lifecycle.py | 1 | APK installation, launch and uninstall |
| test_real_crash.py | 1 | Controlled ADB-induced crash verification |
| test_monkey_stress.py | 1 | 50-event Monkey stress testing |
| **Total** | **13** | **Physical-device automation suite** |

## Continuous Integration

GitHub Actions automatically runs the mocked crash-detection unit tests when code is pushed to the main branch or a pull request targets main.

The hosted CI runner does not have access to the physical Android device. Therefore, the device-dependent tests are executed locally.

## Test Results

The project successfully completed:

- 13 out of 13 local pytest tests.
- Automated APK installation, package verification, launch and cleanup.
- Mocked crash-detection scenarios.
- Controlled ADB-induced crash detection with actual Android Logcat evidence.
- A 50-event Monkey run without recorded crash entries.
- Android application launch-time and PSS memory measurements.
- Successful GitHub Actions execution of the two mocked crash-detection unit tests.

## Project Screenshots

### Automated Test Execution

![Pytest Results](screenshots/pytest-results.png.png)

### GitHub Actions CI Pipeline

![GitHub Actions Success](screenshots/github-actions.png.png)

### Performance Monitoring

![Performance Test Results](screenshots/performance-results.png.png)

## Future Improvements

- UI-level automation using Appium.
- Screenshot capture on test failure.
- Extended ANR detection and monitoring.
- Automated performance trend analysis.
- Expanded application interaction and regression testing.

## Author

Developed as a hands-on project exploring Android automation, Python scripting, software testing, mobile diagnostics and continuous integration.
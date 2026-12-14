
# Android Device Health Test Suite

![CI](https://github.com/lavkush2336/-android-device-health-suite/actions/workflows/ci.yml/badge.svg)

A Python-based Android automation and device health monitoring project using Android Debug Bridge (ADB) and pytest. The project performs device connectivity checks, battery validation, application launch testing, crash detection, and basic performance monitoring on a physical Android device.

## Tech Stack

- Python 3.13
- Android Debug Bridge (ADB)
- Pytest
- pytest-html
- GitHub Actions
- Python subprocess and regular expressions

## Features

- **Device Connectivity:** Verify Android device connection using ADB.
- **Battery Monitoring:** Retrieve and validate battery percentage.
- **Application Testing:** Verify Android Settings installation and launch.
- **Crash Detection:** Inspect Android crash logs for common crash signatures.
- **Mock Testing:** Validate crash detection using simulated crash and normal log data.
- **Performance Monitoring:** Measure Settings launch timing using ADB.
- **Memory Monitoring:** Retrieve application memory consumption using PSS.
- **HTML Reporting:** Generate browser-readable pytest reports.
- **Continuous Integration:** Run automated unit tests through GitHub Actions.

## Project Structure

```text
android-device-health-suite/
├── .github/
│   └── workflows/
│       └── ci.yml
├── src/
│   └── adb_utils.py
├── tests/
│   ├── test_device.py
│   ├── test_battery.py
│   ├── test_app.py
│   ├── test_crash_detection.py
│   └── test_performance.py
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
cd -android-device-health-suite
```

Create a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Ensure the Android Platform-Tools directory is available in PATH.

Verify the connected Android device:

```bash
adb devices
```

## Running Tests

Run the complete device-connected test suite:

```bash
python -m pytest -v -s
```

This runs all 10 tests and requires a connected Android device with ADB access.

Run crash detection unit tests independently:

```bash
python -m pytest tests/test_crash_detection.py -v
```

Generate an HTML report:

```bash
python -m pytest -v --html=report.html --self-contained-html
```

Open the report:

```bash
start report.html
```

## Test Coverage

| Test Module | Purpose |
|---|---|
| test_device.py | Device connectivity |
| test_battery.py | Battery validation |
| test_app.py | Settings installation, launch and crash check |
| test_crash_detection.py | Mocked crash and clean-log validation |
| test_performance.py | Launch timing and memory measurement |

## Continuous Integration

GitHub Actions automatically runs the mocked crash-detection unit tests on pushes and pull requests targeting the main branch.

Physical-device tests are executed locally because the GitHub-hosted runner does not have access to the connected Android phone.

## Current Validation

- 10 local pytest tests implemented.
- 2 crash-detection unit tests executed in GitHub Actions.
- Performance measurements collected from a physical Android device.
- Successful GitHub Actions workflow execution.

## Future Improvements

- Automated APK installation and testing.
- Screenshot capture on test failure.
- Broader crash and ANR monitoring.
- Automated performance trend analysis.

## Author

Developed as a hands-on project in Android automation, Python scripting, software testing and continuous integration.


## Project Screenshots

### Automated Test Execution

![Pytest Results](screenshots/pytest-results.png.png)

### GitHub Actions CI Pipeline

![GitHub Actions Success](screenshots/github-actions.png.png)

### Performance Monitoring

![Performance Test Results](screenshots/performance-results.png.png)

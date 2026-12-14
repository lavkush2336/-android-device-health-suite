\# Android Device Health Test Suite



A Python-based Android automation project using Android Debug Bridge (ADB) and pytest to perform basic device health checks and application launch validation on a physical Android device.



\## Project Overview



This project automates basic Android testing through ADB commands executed using Python.



It connects to an Android device over USB, collects device information, checks battery status, verifies application installation, and tests application launching.



\## Tech Stack



\- Python 3.13

\- Android Debug Bridge (ADB)

\- Pytest

\- Subprocess

\- Regular Expressions

\- pytest-html



\## Features



\- Android device connectivity verification

\- Battery percentage extraction and validation

\- Battery status checks

\- Android system application installation verification

\- Automated Android Settings launch test

\- HTML test report generation



\## Project Structure



```text

android-device-health-suite/

├── src/

│   └── adb\_utils.py

├── tests/

│   ├── test\_device.py

│   ├── test\_battery.py

│   └── test\_app.py

├── requirements.txt

├── pytest.ini

├── .gitignore

└── README.md

```



\## Prerequisites



\- Windows 10/11

\- Python 3.10+

\- Android SDK Platform-Tools

\- Android phone with USB Debugging enabled

\- USB data cable



\## Installation



Clone the repository:



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd android-device-health-suite

```



Create and activate a virtual environment:



```bash

python -m venv venv

venv\\Scripts\\activate

```



Install dependencies:



```bash

pip install -r requirements.txt

```



Make sure ADB is available in your PATH.



Verify the Android connection:



```bash

adb devices

```



\## Running Tests



Execute all automated tests:



```bash

python -m pytest -v -s

```



Generate an HTML report:



```bash

python -m pytest -v --html=report.html --self-contained-html

```



Open the report:



```bash

start report.html

```



\## Test Coverage



| Test Module | Validation |

|---|---|

| test\_device.py | Android device connectivity |

| test\_battery.py | Battery percentage and validity |

| test\_app.py | Settings installation and launch |



\## Future Improvements



\- APK installation automation

\- Android Logcat crash detection

\- Application launch time measurement

\- Memory and battery monitoring

\- Screenshot capture on test failure

\- GitHub Actions integration



\## Author



Developed as a hands-on project to explore Android automation, Python scripting, ADB and software testing.




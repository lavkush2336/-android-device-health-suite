
from src.adb_utils import (
    install_sample_app,
    is_sample_app_installed,
    launch_sample_app,
    uninstall_sample_app
)


def test_sample_app_install_launch_uninstall():

    try:
        # Step 1: Install APK
        result = install_sample_app()
        assert "Success" in result

        # Step 2: Verify installation
        assert is_sample_app_installed()

        print("Sample application installed successfully")

        # Step 3: Launch application
        launch_result = launch_sample_app()

        assert "Events injected: 1" in launch_result

        print("Sample application launched successfully")

    finally:
        # Step 4: Always attempt cleanup
        if is_sample_app_installed():
            uninstall_result = uninstall_sample_app()
            assert "Success" in uninstall_result

    # Confirm successful uninstallation
    assert not is_sample_app_installed()

    print("Sample application uninstalled successfully")

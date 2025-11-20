"""Project-level test configuration and shared fixtures.

Registers pytest plugins:
- `pytest_env`: loads .env files early.
- `pytest_appium`: provides Appium server and driver fixtures.
- `pytest_repeat`: provides test repeat functionality.

This file also defines shared test fixtures like emulator setup.
"""
import os
import allure
import pytest

from src.helpers.android_emulator import AndroidEmulator

# Register pytest plugins (order matters: env loads first, then appium, then repeat)
pytest_plugins = [
    "src.pytest_plugins.pytest_env",
    "src.pytest_plugins.pytest_appium",
    "src.pytest_plugins.pytest_repeat",
]


@pytest.fixture(scope="session", autouse=True)
def setup_emulator():
    """Setup and teardown Android emulator for the test session.
    
    This fixture runs automatically (autouse=True) at session scope,
    ensuring the emulator is available for all tests that need it.
    """
    try:
        emulator_name = os.environ.get("EMULATOR_NAME", "Medium_Phone_API_35")
        AndroidEmulator.start_emulator(emulator_name)
        yield
    except Exception:
        print("Warning: Emulator setup failed")
        raise
    finally:
        AndroidEmulator.stop_emulator()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Called after each test phase (setup, call, teardown).
    We'll attach a screenshot to Allure if the test fails.
    """
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver", None)
        if driver is not None:
            try:
                screenshot_png = driver.get_screenshot_as_png()
                allure.attach(
                    screenshot_png,
                    name=f"Screenshot_{item.name}",
                    attachment_type=allure.attachment_type.PNG
                )
                print(f"📸 Attached screenshot for failed test: {item.name}")
            except Exception as e:
                print(f"⚠️ Could not attach screenshot for {item.name}: {e}")


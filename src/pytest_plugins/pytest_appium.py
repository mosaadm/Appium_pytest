"""Pytest plugin to provide Appium-specific fixtures and options.

This plugin focuses on Appium server and driver management.
Test-level fixtures (like emulator setup) are in `tests/conftest.py`.

This plugin exposes:
- `--appium-server` pytest CLI option (default from APPIUM_SERVER_URL env var)
- `driver` session fixture (depends on setup_emulator; skips when no server configured)
"""
from __future__ import annotations
import os
import pytest
from src.appium.driver import create_appium_driver
from src.helpers.appium_server_manager import AppiumServerManager


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--appium-server",
        default= "",
        help="Appium server URL",
    )


@pytest.fixture(scope="session")
def appium_server(request: pytest.FixtureRequest) -> str:
    """Return the configured Appium server URL (CLI option or env var)."""
    return request.config.getoption("--appium-server")


@pytest.fixture(scope="session")
def driver(request: pytest.FixtureRequest, setup_emulator) -> object:
    """Session-scoped Appium driver fixture.
    
    Depends on setup_emulator to ensure the Android emulator is ready before
    the driver is created. Skips tests when no Appium server is configured.
    
    Args:
        request: pytest FixtureRequest to get config options.
        setup_emulator: ensures Android emulator is set up first (autouse fixture).
    """
    appium_server_url = request.config.getoption("--appium-server") or os.environ.get("APPIUM_SERVER_URL", "")
    
    if not appium_server_url:
        pytest.skip("APPIUM_SERVER_URL not set; skipping Appium tests")
    
    AppiumServerManager.start_server()
    desired_caps = {}
    driver = create_appium_driver(appium_server_url, desired_caps)
    yield driver

    try:
        driver.quit()
        AppiumServerManager.stop_server()
    except Exception:
        print("Warning: driver teardown failed")
        raise
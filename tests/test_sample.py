import pytest

from src.components.settings import Settings
from appium.webdriver.webdriver import WebDriver


@pytest.fixture
def settings_setup(driver: WebDriver):
    """Fixture to provide the Settings component."""
    settings = Settings(driver)
    settings.open()
    yield driver, settings
    settings.close()

@pytest.mark.appium
def test_appium_smoke( settings_setup: tuple[WebDriver, Settings]) -> None:
    """A tiny Appium test that will be skipped when APPIUM_SERVER_URL is not set."""
    driver, settings = settings_setup
    # Use a trivial check that a session was established
    assert getattr(driver, "session_id", None) is not None
    settings.open_bluetooth_pairing()
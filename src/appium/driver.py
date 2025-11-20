from __future__ import annotations

import os
from typing import Dict, Optional
from appium.webdriver.webdriver import WebDriver


def create_appium_driver(appium_server: str, desired_caps: Optional[Dict] = None) -> WebDriver:
    """
    Create and return an Appium webdriver.Remote instance.

    This function imports the `appium` package lazily so tests that don't need Appium
    don't require it to be installed. It merges optional `desired_caps` with env-provided
    defaults (e.g., PLATFORM_NAME and DEVICE_NAME).
    """
    # Import inside function to avoid import-time requirement for appium package.
    from appium import webdriver
    from appium.options.android import UiAutomator2Options

    caps = desired_caps.copy() if desired_caps else {}
    platform = os.environ.get("PLATFORM_NAME")
    if platform:
        caps.setdefault("platformName", platform)
    device = os.environ.get("DEVICE_NAME")
    if device:
        caps.setdefault("deviceName", device)

    return webdriver.Remote(appium_server, options=UiAutomator2Options().load_capabilities(caps))

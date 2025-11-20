import allure
from src.components.base_component import BaseComponent
from appium.webdriver.common.appiumby import AppiumBy

class Settings(BaseComponent):
    """Example Page Object. Keep page objects small and deterministic."""

    def __init__(self, driver):
        super().__init__(driver)
        self.app_package = "com.android.settings"
        self.avatar = (AppiumBy.ID, "com.android.settings:id/account_avatar")
        self.connected_devices_button = (AppiumBy.XPATH, '//android.widget.TextView[@resource-id="android:id/title" and @text="Connected devices"]')
        self.pair_new_device_button = (AppiumBy.XPATH, '//android.widget.TextView[@resource-id="android:id/title" and @text="Pair new device"]')

    def open(self):
        """Open Settings app."""
        super().open()
        self.wait_for_element(*self.avatar)

    def open_bluetooth_pairing(self):
        """Open Bluetooth settings."""
        with allure.step("Open Bluetooth settings"):
            self.click_element(*self.connected_devices_button)
            self.click_element(*self.pair_new_device_button)

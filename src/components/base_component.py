import allure
from appium.webdriver.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BaseComponent:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.app_package = ""

    def open(self):
        with allure.step(f"Open app package: {self.app_package}"):
            self.driver.activate_app(self.app_package)
    
    def close(self):
        with allure.step(f"Close app package: {self.app_package}"):
            self.driver.terminate_app(self.app_package)

    def wait_for_element(self, by: str, value: str, timeout: int = 10):
        """Wait for an element to be present."""
        with allure.step(f"Wait for element by {by}='{value}'"):
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(EC.presence_of_element_located((by, value)))
    
    def click_element(self, by: str, value: str, timeout: int = 10):
        """Wait for an element and click it."""
        with allure.step(f"Click element by {by}='{value}'"):
            element = self.wait_for_element(by, value, timeout)
            element.click()
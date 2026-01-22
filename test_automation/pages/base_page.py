from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator: tuple):
        """Find a single element with explicit wait"""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_elements(self, locator: tuple):
        """Find multiple elements with explicit wait"""
        return self.wait.until(EC.visibility_of_any_elements_located(locator))

    def get_current_url(self) -> str:
        """Get the current URL of the browser"""
        return self.driver.current_url

    def is_element_present(self, locator: tuple) -> bool:
        """Check if element is present on the page"""
        try:
            self.find_element(locator)
            return True
        except:
            return False

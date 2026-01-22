from selenium.webdriver.common.by import By
from .base_page import BasePage


class LoginPage(BasePage):
    # Locators
    USERNAME_INPUT = (By.ID, 'user-name')
    PASSWORD_INPUT = (By.ID, 'password')
    LOGIN_BUTTON = (By.ID, 'login-button')
    ERROR_MESSAGE = (By.CSS_SELECTOR, 'h3[data-test="error"]')
    LOGIN_CONTAINER = (By.ID, 'login_button_container')

    def __init__(self, driver):
        super().__init__(driver)
        self.url = 'https://www.saucedemo.com/'

    def open(self):
        """Open the login page"""
        self.driver.get(self.url)
        return self

    def login(self, username: str, password: str):
        """Login with provided credentials"""
        self.find_element(self.USERNAME_INPUT).send_keys(username)
        self.find_element(self.PASSWORD_INPUT).send_keys(password)
        self.find_element(self.LOGIN_BUTTON).click()

    def get_error_message(self) -> str:
        """Get error message text if present"""
        if self.is_element_present(self.ERROR_MESSAGE):
            return self.find_element(self.ERROR_MESSAGE).text
        return ""

    def is_login_page_displayed(self) -> bool:
        """Check if login page is displayed"""
        return self.is_element_present(self.LOGIN_CONTAINER)

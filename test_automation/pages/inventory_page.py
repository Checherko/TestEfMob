from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage


class InventoryPage(BasePage):
    # Locators
    INVENTORY_CONTAINER = (By.ID, 'inventory_container')
    TITLE = (By.CLASS_NAME, 'title')
    MENU_BUTTON = (By.ID, 'react-burger-menu-btn')
    LOGOUT_BUTTON = (By.ID, 'logout_sidebar_link')

    def __init__(self, driver):
        super().__init__(driver)
        self.url = 'https://www.saucedemo.com/inventory.html'

    def is_inventory_page_displayed(self) -> bool:
        """Check if inventory page is displayed"""
        return self.is_element_present(self.INVENTORY_CONTAINER)

    def get_page_title(self) -> str:
        """Get the page title"""
        return self.find_element(self.TITLE).text

    def logout(self):
        """Logout from the application"""
        self.find_element(self.MENU_BUTTON).click()
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT_BUTTON)).click()

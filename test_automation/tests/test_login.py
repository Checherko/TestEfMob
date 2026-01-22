import allure
import pytest
from selenium.webdriver.common.by import By

from pages.inventory_page import InventoryPage
from config import TestConfig


@allure.feature('Login Tests')
class TestLogin:
    @allure.story('Successful login')
    @allure.description('Test successful login with valid credentials')
    def test_successful_login(self, login_page):
        with allure.step('Open login page'):
            login_page.open()
            assert login_page.is_login_page_displayed(), "Login page is not displayed"

        with allure.step('Login with valid credentials'):
            login_page.login(TestConfig.VALID_USERNAME, TestConfig.PASSWORD)
            
        with allure.step('Verify inventory page is displayed'):
            inventory_page = InventoryPage(login_page.driver)
            assert inventory_page.is_inventory_page_displayed(), "Inventory page is not displayed after login"
            assert "inventory" in inventory_page.get_current_url().lower(), "Not on inventory page"

    @allure.story('Login with invalid password')
    @allure.description('Test login with invalid password')
    def test_invalid_password_login(self, login_page):
        with allure.step('Open login page'):
            login_page.open()

        with allure.step('Login with invalid password'):
            login_page.login(TestConfig.VALID_USERNAME, TestConfig.INVALID_PASSWORD)
            
        with allure.step('Verify error message is displayed'):
            error_message = login_page.get_error_message()
            assert error_message == TestConfig.ERROR_MESSAGES['invalid_credentials'], \
                f"Expected error message not displayed. Actual: {error_message}"
            assert login_page.is_login_page_displayed(), "User should still be on login page"

    @allure.story('Login with locked out user')
    @allure.description('Test login with locked out user credentials')
    def test_locked_out_user_login(self, login_page):
        with allure.step('Open login page'):
            login_page.open()

        with allure.step('Login with locked out user'):
            login_page.login(TestConfig.LOCKED_OUT_USER, TestConfig.PASSWORD)
            
        with allure.step('Verify error message is displayed'):
            error_message = login_page.get_error_message()
            assert error_message == TestConfig.ERROR_MESSAGES['locked_out'], \
                f"Expected error message not displayed. Actual: {error_message}"
            assert login_page.is_login_page_displayed(), "User should still be on login page"

    @allure.story('Login with empty fields')
    @allure.description('Test login with empty username and password')
    def test_empty_credentials_login(self, login_page):
        with allure.step('Open login page'):
            login_page.open()

        with allure.step('Click login button without entering credentials'):
            login_page.find_element(login_page.LOGIN_BUTTON).click()
            
        with allure.step('Verify error message for empty username is displayed'):
            error_message = login_page.get_error_message()
            assert error_message == TestConfig.ERROR_MESSAGES['empty_username'], \
                f"Expected error message not displayed. Actual: {error_message}"

        with allure.step('Enter only username and click login'):
            login_page.find_element(login_page.USERNAME_INPUT).send_keys(TestConfig.VALID_USERNAME)
            login_page.find_element(login_page.LOGIN_BUTTON).click()
            
        with allure.step('Verify error message for empty password is displayed'):
            error_message = login_page.get_error_message()
            assert error_message == TestConfig.ERROR_MESSAGES['empty_password'], \
                f"Expected error message not displayed. Actual: {error_message}"

    @allure.story('Performance glitch user login')
    @allure.description('Test login with performance glitch user')
    def test_performance_glitch_user_login(self, login_page):
        with allure.step('Open login page'):
            login_page.open()

        with allure.step('Login with performance glitch user'):
            login_page.login(TestConfig.PERFORMANCE_GLITCH_USER, TestConfig.PASSWORD)
            
        with allure.step('Verify inventory page is displayed despite potential delays'):
            inventory_page = InventoryPage(login_page.driver)
            assert inventory_page.is_inventory_page_displayed(), "Inventory page is not displayed after login"
            assert "inventory" in inventory_page.get_current_url().lower(), "Not on inventory page"

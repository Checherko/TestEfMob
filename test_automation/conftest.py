import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.core.utils import ChromeType

from pages.login_page import LoginPage
from config import TestConfig


@pytest.fixture(scope="function")
def driver():
    """Fixture to initialize and quit the WebDriver"""
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager(chrome_type=ChromeType.CHROMIUM).install()),
        options=options
    )
    driver.maximize_window()
    driver.implicitly_wait(TestConfig.ELEMENT_TIMEOUT)
    
    yield driver
    
    # Teardown
    driver.quit()


@pytest.fixture(scope="function")
def login_page(driver):
    """Fixture to initialize the LoginPage"""
    return LoginPage(driver)


@pytest.fixture(scope="function")
def login(login_page):
    """Fixture to perform login with valid credentials"""
    login_page.open()
    login_page.login(TestConfig.VALID_USERNAME, TestConfig.PASSWORD)
    return login_page
